"""Targeted regression checks for provenance and interpretation mistakes."""

import sys
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from export_workbook import DEFAULT_WORKBOOK, Workbook, column_label, column_number, excel_datetime, pair_coverage, parse_cell, resolve_part, stack_records


def cell(xml):
    return ET.fromstring('<c xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" ' + xml + '</c>')


class CellParsingTests(unittest.TestCase):
    def test_preserves_blank_zero_and_false(self):
        self.assertIsNone(parse_cell(cell('r="A1">'), []).value)
        self.assertEqual(parse_cell(cell('r="A1"><v>0</v>'), []).value, 0)
        self.assertIs(parse_cell(cell('r="A1" t="b"><v>0</v>'), []).value, False)

    def test_preserves_rich_text_without_phonetic_annotations(self):
        parsed = parse_cell(cell('r="A1" t="inlineStr"><is><r><t>First </t></r><r><t>part</t></r><rPh><t>omit</t></rPh></is>'), [])
        self.assertEqual(parsed.value, 'First part')

    def test_shared_formula_follower_is_a_formula(self):
        parsed = parse_cell(cell('r="A2"><f t="shared" si="0"/><v>0</v>'), [])
        self.assertEqual(parsed.formula, '')
        self.assertTrue(parsed.has_cache)
        self.assertEqual(parsed.value, 0)

    def test_missing_formula_cache_is_distinguishable(self):
        parsed = parse_cell(cell('r="A1"><f>SUM(B1:B2)</f>'), [])
        self.assertFalse(parsed.has_cache)
        self.assertIsNone(parsed.value)

    def test_column_provenance_round_trip(self):
        for number in (1, 26, 27, 39, 52, 702, 703, 16384):
            self.assertEqual(column_number(column_label(number)), number)

    def test_resolves_relative_and_absolute_parts(self):
        self.assertEqual(resolve_part('xl/worksheets/sheet1.xml', '../tables/table1.xml'), 'xl/tables/table1.xml')
        self.assertEqual(resolve_part('xl/workbook.xml', '/xl/worksheets/sheet1.xml'), 'xl/worksheets/sheet1.xml')
        with self.assertRaises(ValueError):
            resolve_part('xl/workbook.xml', '../../outside')

    def test_dates_preserve_time_and_excel_epoch(self):
        self.assertEqual(excel_datetime(46351.5), '2026-11-25T12:00:00')
        self.assertEqual(excel_datetime(1), '1900-01-01T00:00:00')
        self.assertEqual(excel_datetime(0, True), '1904-01-01T00:00:00')
        with self.assertRaises(ValueError):
            excel_datetime(60)


class CoverageTests(unittest.TestCase):
    def test_diagonal_is_counted_once_and_reverse_directions_share_a_cell(self):
        models = [{'id': 'L1'}, {'id': 'S2'}]
        patterns = [
            {'id': 'A', 'family_a': 'S2', 'family_b': 'S2', 'evidence': 'Demonstrated'},
            {'id': 'B', 'family_a': 'L1', 'family_b': 'S2', 'evidence': 'Extension'},
            {'id': 'C', 'family_a': 'S2', 'family_b': 'L1', 'evidence': 'Hypothesis'},
        ]
        pairs = pair_coverage(models, patterns)
        self.assertEqual([row['documented_idea_count'] for row in pairs], [0, 2, 1])
        self.assertEqual(pairs[1]['pattern_ids'], ['B', 'C'])
        self.assertEqual(pairs[1]['extension_count'], 1)
        self.assertEqual(pairs[1]['hypothesis_count'], 1)
        self.assertEqual(sum(row['documented_idea_count'] for row in pairs), len(patterns))

    def test_unknown_family_fails_instead_of_disappearing(self):
        with self.assertRaises(ValueError):
            pair_coverage([{'id': 'L1'}], [{'id': 'A', 'family_a': 'L1', 'family_b': 'UNKNOWN'}])


class StackExportTests(unittest.TestCase):
    def test_parallel_and_feedback_layouts_retain_every_role(self):
        records, _ = stack_records(Workbook(DEFAULT_WORKBOOK))
        stacks = {record['id']: record for record in records}
        for identifier, count, layout in (
            ('ST05', 5, 'PARALLEL BRANCHES'),
            ('ST09', 4, 'TRAINING LOOP'),
            ('ST10', 5, 'PARALLEL BRANCHES'),
        ):
            with self.subTest(identifier=identifier):
                self.assertEqual(len(stacks[identifier]['stages']), count)
                self.assertIn(layout, stacks[identifier]['stage_layout'])
                self.assertTrue(stacks[identifier]['flow_note'])
                self.assertTrue(all(stage['source_cell'] for stage in stacks[identifier]['stages']))


if __name__ == '__main__':
    unittest.main()
