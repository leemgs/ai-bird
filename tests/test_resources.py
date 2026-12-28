"""Check that every image/sound path used in source/common.h is listed in
assets/Resource.qrc and that every file listed in the .qrc exists.

Run with: python3 -m unittest discover -s tests   (or: python3 -m pytest -q tests)
"""
import os
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QRC = os.path.join(ROOT, "assets", "Resource.qrc")
COMMON_H = os.path.join(ROOT, "source", "common.h")


def qrc_entries():
    entries = {}
    for qres in ET.parse(QRC).getroot().iter("qresource"):
        prefix = qres.get("prefix", "/").strip("/")
        for f in qres.iter("file"):
            alias = f.get("alias") or f.text
            entries[":/%s/%s" % (prefix, alias)] = f.text
    return entries


def common_h_paths():
    with open(COMMON_H, encoding="utf-8") as fp:
        text = fp.read()
    prefixes = dict(re.findall(r'#define (PREFIX_\w+) "([^"]+)"', text))
    paths = []
    for name, prefix, rest in re.findall(r'#define (\w+) (PREFIX_\w+) "([^"]+)"', text):
        if "%1" in rest:  # generic number templates, checked separately
            continue
        paths.append((name, prefixes[prefix] + rest))
    return paths


class ResourceTest(unittest.TestCase):
    def test_qrc_files_exist(self):
        for alias, path in qrc_entries().items():
            self.assertTrue(os.path.isfile(os.path.join(ROOT, "assets", path)),
                            "%s -> %s missing" % (alias, path))

    def test_common_h_resources_are_in_qrc(self):
        entries = qrc_entries()
        for name, path in common_h_paths():
            self.assertIn(path, entries, "%s (%s) is not in Resource.qrc" % (name, path))

    def test_number_images_are_in_qrc(self):
        entries = qrc_entries()
        for i in range(10):
            self.assertIn(":/graphics/%d.png" % i, entries)
            self.assertIn(":/graphics/2%d.png" % i, entries)


if __name__ == "__main__":
    unittest.main()
