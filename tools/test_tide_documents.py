"""Regression cases for Tide's textbook Markdown, without a renderer."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import unittest
from unittest.mock import Mock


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

    def test_table_link_label_does_not_add_a_column(self):
        table = "| topic | reference |\n|---|---|\n| chunk | {} and more |"
        self.assertIn("3 columns", self.check(table.format("[[note|alias]]")))
        for link in (r"[[note\|alias]]", "[alias](note.md)"):
            self.assertEqual(self.check(table.format(link)), "")

    def test_config_underscore_cannot_consume_a_math_subscript(self):
        for formula in (r"$d_{\mathrm{sel}}=32$", r"$C_+=\varnothing$"):
            self.assertIn("wrap region_key", self.check(f"region_key 对应 $x$ 和 {formula}"))
            self.assertEqual(self.check(f"`region_key` 对应 $x$ 和 {formula}"), "")
        self.assertEqual(self.check(r"""[region_key](region_key.md) 与 $d_A,H_{A}$

| 配置 | 宽度 |
|---|---|
| region_key | $d_{A}$ |
"""), "")

    def test_section_alias_matches_wiki_target(self):
        self.assertIn("link label", self.check("[[note#10. 嵌入|教材第 5 节]]"))
        self.assertIn("link label", self.check("[[note#4.6 复合|教材 §7]]"))
        self.assertEqual(self.check("[[note#10. 嵌入|教材第 10 节，定理 5]] 和 "
                                    "[[note#4.6 复合|教材 §4.6]]"), "")

    def test_textbook_paragraphs_and_code(self):
        self.assertIn("paragraph split", self.check("First\nline.\n"))
        self.assertEqual(self.check("First.\n\nSecond.\n\n> A\n> B\n\n- A\n- B"), "")

    def test_mathjax_array_commands(self):
        path = Mock()
        path.relative_to.return_value = "sample.md"
        path.read_text.return_value = r"""$$
\begin{array}{cc}
\multicolumn{2}{c}{x}
\end{array}
$$
"""+chr(96)+r"$\multirow$"+chr(96)
        errors = []
        checker.check_formulas(path, errors)
        self.assertEqual(len(errors), 1)
        self.assertIn("sample.md:3: unsupported MathJax command", errors[0])


class ResultIndexTests(unittest.TestCase):
    def test_numbered_unnumbered_and_code(self):
        self.assertEqual(list(checker.result_locations("""## 1. First
> [!theorem|keep] 定理 1：区间
### 1.1 Second
**命题。** 结论
~~~
**推论 2。** 样例
~~~
""")), [("定理 1", "1-first"), ("命题", "11-second")])

    def test_coverage_includes_section_and_cardinality(self):
        positions = [("命题", "example.md", "1-first")] * 2
        row = "| 样例 [命题](../example.md#1-first) | 有限 | 归纳 |\n"
        errors = []
        checker.check_result_index(positions, row * 2, errors)
        self.assertEqual(errors, [])
        checker.check_result_index(positions, row + row.replace("1-first", "2-last"), errors)
        self.assertEqual(len(errors), 2)
        self.assertIn("missing 1", errors[0])
        self.assertIn("unexpected 1", errors[1])


class NumberingTests(unittest.TestCase):
    def test_hierarchy_and_order(self):
        errors = []
        checker.numbering("example", r"""## 1. First
### 1.1 Start
> [!theorem|keep] 定理 1：区间
**推论 2。** 结论
$$
x=y \tag{1}
$$
""", errors)
        self.assertFalse(errors)
        checker.numbering("example", r"""## 2. First
### 3.1 Missing parent
**推论 3。** 缺少前两项
$$
x=y \tag{2}
$$
""", errors)
        self.assertEqual(len(errors), 4)
        self.assertIn("statement number", errors[2])
        self.assertIn("equation tag sequence", errors[3])

    def test_numbered_heading_belongs_to_current_parent(self):
        errors = []
        checker.numbering("example", "## 1. A\n## 2. B\n### 1.1 Wrong", errors)
        self.assertIn("section number 1.1", errors[0])

    def test_target_and_kind(self):
        books = {"example": ({"1", "1.1"}, {"1"}, {("定理", "1")}),
                 "tide": ({"2"}, {"2", "3", "3a"}, {("定理", "2"), ("推论", "3")}),
                 "allocation-analysis": ({"2.2", "2.4", "2.5"}, set(), set())}
        errors = []
        checker.check_references("example", """第 1.1 节，式 (1)，定理 1。
共同教材 §2，分析篇 §2.2、§2.4—2.5。共同式 (2)--(3a)，共同定理 2，共同推论 3。
[示例 §8](other.md#8-示例) `式 (9)`
~~~
### 5.3 跳号
引理 3
~~~
""", books, errors)
        self.assertFalse(errors)
        checker.check_references("example", """第 1--3 节与共同教材 §1。
共同定理 2、3，推论 1，式 (1)、(3)，共同式 (2)--(4)。
前置教材式 (1)
""", books, errors)
        self.assertEqual(len(errors), 7)
        for excerpt in ("example §3", "tide §1", "tide 定理 3", "example 推论 1",
                        "example 式 (3)", "tide 式 (4)", "name the textbook"):
            self.assertTrue(any(excerpt in item for item in errors), excerpt)
