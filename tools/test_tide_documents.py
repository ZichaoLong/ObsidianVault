"""Regression cases for Tide's textbook Markdown, without a renderer."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest


source = (Path(__file__).resolve().parents[1] / "20-tide-decentralized-neural-network"
          / "tools" / "check_documents.py")
spec = spec_from_file_location("tide_documents", source)
checker = module_from_spec(spec)
spec.loader.exec_module(checker)


class LayoutTests(unittest.TestCase):
    header = "---\ntype: note\nstatus: active\ntags: [math]\ncssclasses:\n  - textbook-math\n---\n\n# T\n\n"

    def check(self, body, header=None):
        errors = []
        checker.check_layout("sample.md", (self.header if header is None else header) + body,
                             errors, textbook=True)
        return "\n".join(errors)

    def test_valid_table_callout_list_and_example_code(self):
        self.assertEqual(self.check(r"""| term | value |
|---|---|
| $n$ | $\lvert A\rvert$ |
| a\|b | `$` |

> [!theorem] Bound
> $$
> |n| < 2
> $$

1. Test

   $$
   \sum_i x_i
   $$

```md
# Example
$$x$$
```
"""), "")

    def test_metadata_and_headings(self):
        self.assertIn("missing frontmatter tags", self.check("# T", ""))
        header = self.header.replace("textbook-math", "other")
        self.assertIn("missing textbook-math", self.check("## A", header))
        self.assertIn("heading jumps", self.check("### A"))
        self.assertIn("top-level heading", self.check("# Again"))

    def test_table_and_inline_math(self):
        self.assertIn("header separator", self.check("| a | b |\n| 1 | 2 |"))
        self.assertIn("3 columns", self.check("| term | value |\n|---|---|\n| a | $x|y$ |"))
        self.assertIn("unpaired inline", self.check("$x\n=y$"))

    def test_display_delimiters(self):
        self.assertIn("separate lines", self.check("$$x^2$$"))
        self.assertIn("unterminated", self.check("$$\nx^2\n"))
