"""Exercise the checker with small, self-contained wiki fixtures."""

import contextlib
import io
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest

CHECK = runpy.run_path(str(Path(__file__).resolve().parents[1] / "tools/check-wiki.py"))["main"]


class WikiCheckerTests(unittest.TestCase):
    def check(self, body, *, sidebar="[Home](Home)\n", footer="[Home](Home)\n"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in (
                ("Home.md", body), ("_Sidebar.md", sidebar), ("_Footer.md", footer),
            ):
                (root / name).write_text(content, encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                status = CHECK(root)
            return status, output.getvalue()

    def test_shell_syntax_in_fence_variants(self):
        for opening, closing, language in (
            ("~~~bash", "~~~", "bash"),
            ("  ```bash", "  ```", "bash"),
            ("```bash title=example", "```", "bash"),
            ("```sh", "```", "sh"),
            ("```shell", "```", "shell"),
        ):
            with self.subTest(opening=opening):
                status, output = self.check(f"# Home\n{opening}\nif then\n{closing}\n")
                self.assertEqual(status, 1)
                self.assertIn(f"Home.md:2: {language} syntax error", output)

    @unittest.skipUnless(shutil.which("zsh"), "zsh is needed to exercise its syntax checker")
    def test_zsh_fence(self):
        status, output = self.check("# Home\n~~~zsh title=example\nif then\n~~~\n")
        self.assertEqual(status, 1)
        self.assertIn("Home.md:2: zsh syntax error", output)

    def test_missing_wiki_link(self):
        status, output = self.check("# Home\n[[Missing-Page]]\n")
        self.assertEqual(status, 1)
        self.assertIn("Home.md:2: unresolved wiki link Missing-Page", output)

    def test_unsupported_links(self):
        for link in ("[label][ref]", "[ref]: Home", "[ref]", "[[label|Home]]",
                     '[label](Home "title")', "[label](<Home>)", "![alt](image.png)"):
            with self.subTest(link=link):
                status, output = self.check(f"# Home\n{link}\n")
                self.assertEqual(status, 1)
                self.assertIn("Home.md:2: unsupported link markup", output)

    def test_links_in_inline_code(self):
        status, output = self.check(
            "# Home\n`[bad](Missing)` and ``nested ` [[Missing]] [label][ref]``.\n"
        )
        self.assertEqual(status, 0, output)
        self.assertIn("2 internal links", output)

    def test_missing_internal_anchor(self):
        status, output = self.check("# Home\n[Try it](Home#absent)\n")
        self.assertEqual(status, 1)
        self.assertIn("Home.md:2: unresolved wiki link Home#absent", output)

    def test_unsupported_headings_and_anchors(self):
        for text, reason in (
            ("## Example ##", "plain ATX heading"),
            ("## [Example](Home)", "plain ATX heading"),
            ("## Example {#custom}", "plain ATX heading"),
            ("<a id=\"custom\"></a>", "unsupported HTML"),
            ("Example\n=======", "Setext underline"),
            ("## Home", "unique heading"),
        ):
            with self.subTest(text=text):
                status, output = self.check(f"# Home\n{text}\n")
                self.assertEqual(status, 1)
                self.assertIn(reason, output)

    def test_unsupported_fences_fail_explicitly(self):
        for text, reason in (
            ("    ```bash\n    if then\n    ```", "zero to three leading spaces"),
            ("> ```bash\n> if then\n> ```", "move nested fences"),
            ("```{.bash}\nif then\n```", "label the fence"),
            ("```bash\ntrue", "unclosed code fence"),
        ):
            with self.subTest(text=text):
                status, output = self.check(f"# Home\n{text}\n")
                self.assertEqual(status, 1)
                self.assertIn(reason, output)

    def test_navigation_requires_home(self):
        status, output = self.check("# Home\n", sidebar="[heading](Home#home)\n", footer="")
        self.assertEqual(status, 1)
        self.assertIn("Home.md: missing page link from _Sidebar.md", output)
        self.assertIn("_Footer.md: add a link to Home", output)

    def test_valid_supported_markdown(self):
        body = (
            "# Home\n\n## Try it, offline\n\n[Try it](#try-it-offline) · [[Home]]\n"
            "[External](https://example.org/guide)\n\n"
            "  ~~~~shell title=demo\n  printf '%s\\n' ok\n  ~~~~\n"
            "```sh\ntrue\n```\n```text\n[ignored][ref]\n```\n"
        )
        status, output = self.check(body)
        self.assertEqual(status, 0, output)
        self.assertIn("4 internal links, 1 external URLs listed, 2 shell blocks checked", output)


if __name__ == "__main__":
    unittest.main()
