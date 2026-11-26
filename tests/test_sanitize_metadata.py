"""Protect metadata-only sanitization from broad or lossy workbook rewrites."""

import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from sanitize_metadata import ABS_PATH_NS, MC_NS, sanitize, sanitized_xml


def workbook_xml(mc='mc', path='x15ac', extra=''):
    prefix = (
        f'<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
        f'xmlns:{mc}="{MC_NS}" xmlns:{path}="{ABS_PATH_NS}">'
        '<sheets><sheet name="Original" sheetId="1"/></sheets>'
    ).encode()
    wrapper = (
        f'<{mc}:AlternateContent>\n<{mc}:Choice Requires="{path}">'
        f'<{path}:absPath url="C:\\Users\\Example &amp; Co\\Project\\"/>'
        f'</{mc}:Choice>{extra}</{mc}:AlternateContent>'
    ).encode()
    suffix = b'<calcPr calcId="191029"/></workbook>'
    return prefix + wrapper + suffix, prefix + suffix


def package(xml):
    output = io.BytesIO()
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as archive:
        archive.comment = b'Preserve archive comment'
        for name, value in (
            ('xl/workbook.xml', xml),
            ('xl/worksheets/sheet1.xml', b'<worksheet><formula>original</formula></worksheet>'),
            ('docMetadata/LabelInfo.xml', b'<LabelInfo><Label id="keep-this-label"/></LabelInfo>'),
            ('_rels/.rels', b'<Relationships><Relationship Target="docMetadata/LabelInfo.xml"/></Relationships>'),
            ('docProps/core.xml', b'<properties><creator>Original author</creator></properties>'),
            ('xl/media/image1.png', b'opaque image bytes\x00\xff'),
        ):
            info = zipfile.ZipInfo(name, (2026, 11, 25, 12, 34, 56))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.comment = b'entry metadata'
            info.external_attr = 0o644 << 16
            archive.writestr(info, value)
    return output.getvalue()


class SanitizeMetadataTests(unittest.TestCase):
    def test_varied_namespace_prefixes_remove_only_the_path_wrapper(self):
        for mc, path in (('mc', 'x15ac'), ('compat', 'pathmeta')):
            with self.subTest(prefixes=(mc, path)):
                original, expected = workbook_xml(mc, path)
                actual, count = sanitized_xml(original)
                self.assertEqual(count, 1)
                self.assertEqual(actual, expected)

    def test_unknown_wrapper_refuses_without_touching_existing_output(self):
        original, _ = workbook_xml(extra='<mc:Fallback><preserved/></mc:Fallback>')
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source.xlsx'
            output = Path(directory) / 'output.xlsx'
            source.write_bytes(package(original))
            original_bytes = source.read_bytes()
            output.write_bytes(b'leave this existing output untouched')
            with self.assertRaisesRegex(ValueError, 'Unrecognized absPath structure'):
                sanitize(source, output)
            self.assertEqual(source.read_bytes(), original_bytes)
            self.assertEqual(output.read_bytes(), b'leave this existing output untouched')

    def test_labels_and_every_unrelated_zip_entry_remain_identical(self):
        original_xml, expected_xml = workbook_xml()
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source.xlsx'
            output = Path(directory) / 'output.xlsx'
            source.write_bytes(package(original_xml))
            original_bytes = source.read_bytes()
            self.assertEqual(sanitize(source, output), 1)
            self.assertEqual(source.read_bytes(), original_bytes)
            with zipfile.ZipFile(source) as before, zipfile.ZipFile(output) as after:
                self.assertEqual(before.namelist(), after.namelist())
                self.assertEqual(before.comment, after.comment)
                for item in before.infolist():
                    with self.subTest(part=item.filename):
                        expected = expected_xml if item.filename == 'xl/workbook.xml' else before.read(item.filename)
                        self.assertEqual(after.read(item.filename), expected)
                        other = after.getinfo(item.filename)
                        for attribute in ('date_time', 'comment', 'external_attr', 'compress_type'):
                            self.assertEqual(getattr(item, attribute), getattr(other, attribute))

    def test_no_path_is_a_byte_identical_copy(self):
        _, xml_without_path = workbook_xml()
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'source.xlsx'
            output = Path(directory) / 'output.xlsx'
            source.write_bytes(package(xml_without_path))
            self.assertEqual(sanitize(source, output), 0)
            self.assertEqual(source.read_bytes(), output.read_bytes())


if __name__ == '__main__':
    unittest.main()
