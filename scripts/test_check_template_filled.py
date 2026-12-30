import os
import tempfile
import unittest

import check_template_filled as c


class CheckTemplateFilledTest(unittest.TestCase):
    def _write(self, root, rel, text):
        path = os.path.join(root, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def test_scan_text_reports_line_numbers(self):
        token = c.REQUIRED_TOKENS[0]
        self.assertEqual(c.scan_text("ok\nhello %s\n" % token), [(2, token)])

    def test_clean_tree_returns_0(self):
        with tempfile.TemporaryDirectory() as root:
            self._write(root, "README.md", "All filled in.\n")
            self.assertEqual(c.main([root]), 0)

    def test_leftover_returns_1_and_excluded_files_ignored(self):
        token = c.REQUIRED_TOKENS[1]
        with tempfile.TemporaryDirectory() as root:
            self._write(root, "docs/SUPPORT_LINKS.md", token)  # excluded
            self.assertEqual(c.main([root]), 0)
            self._write(root, "README.md", "x\n%s\n" % token)
            self.assertEqual(c.scan(root), [("README.md", 2, token)])
            self.assertEqual(c.main([root]), 1)

    def test_paypal_url_no_longer_a_placeholder(self):
        # tokens are built by concatenation so this file does not match itself
        self.assertNotIn("PAYPAL" + "_URL", c.ALL_TOKENS)
        for token in ("KOFI" + "_URL", "SPONSORS" + "_URL"):
            self.assertIn(token, c.ALL_TOKENS)

    def test_support_and_funding_docs_excluded(self):
        for rel in ("docs/SUPPORT_LINKS.md", "docs/FUNDING.yml.example"):
            self.assertIn(rel, c.EXCLUDED_FILES)
        with tempfile.TemporaryDirectory() as root:
            self._write(root, "docs/SUPPORT_LINKS.md", "KOFI" + "_URL SPONSORS" + "_URL")
            self._write(root, "docs/FUNDING.yml.example", "ko_fi: KOFI" + "_URL")
            self.assertEqual(c.main([root]), 0)


if __name__ == "__main__":
    unittest.main()
