#!/usr/bin/env python3
"""Check Tide document links, local formulas, and the canonical boundary.

Run from any directory with Python 3.10 or later. This checks repository
structure and notation; mathematical claims still require their proofs.
Canonical hashes record the reviewed edition. An intentional canonical edit
requires a reviewed diff, a revision record, and an explicit hash update.
"""

import argparse
from collections import Counter, defaultdict
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote


BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parent
sys.path.insert(0, str(ROOT / 'tools'))
from check_artifacts import ArtifactRegistry
from document_links import anchors, heading_text, prose_lines, references, resolve, slug

CANONICAL_HASHES = {
    "theory/graphs/positive-delay-graph-finite-cut-learning-note.md":
        "80666c18269b8e4798ef71d0c1976d455380338f210f67cdc0791b721a5acbc6",
    "theory/graphs/settlegraph-learning-note.md":
        "051f48c4f47b88d2bde8d22d794505f43c9541a19077977f700831f325b68154",
    "tide-learning-note.md":
        "578ab4ee70a28d9c72b942d5757c6e1fbcdcd4add3e34c3503261ab52ea30902",
    "theory/evaluation/timed-dag-chunk-prefill-learning-note.md":
        "2bbfda12d9eb7ccbc08f44e0fa99fdbfa750c16cad25530451c27d1293fd0767",
    "theory/graphs/timed-dag-region-selector-learning-note.md":
        "cf34194f8e555e9d2d98e51ecada67ce124938cf1c3116c1c079bc631584e4ac",
}
# Source drawings of the common volume. No generated or presentation file is canonical.
COMMON_DRAWINGS = {
    "figures/manual/choice.svg":
        "c6a4dd16b5cbd0690eb84e67f8359abe6377a7f9cdb162363fa4873e79ea4ec1",
    "figures/manual/detour.svg":
        "f8d07167b487eeb6a2d78700200ef329e7492cfa95734f31d4874fabc784036d",
    "figures/manual/psuf.svg":
        "f8b412827b1ac4283cd707526677e596065923f107d7e510ddf775a56b55172b",
    "figures/manual/second-parent.svg":
        "bacc7cf2a8dc9a719aaf5bbd0db7f85d46b6fdb08542760185260272e01b9316",
    "figures/manual/signal.svg":
        "406799f41925e52ad2c7597d066f42be1f2540e95a4e8821f9a3b57f1bb38e32",
}
REMOVED_ENTRIES = {
    "semantics-anchor",
    "weighted-kv-sparse-activation-example",
    "weighted-kv-layered-example",
}
# Historical records keep the names used in their respective editions.
RETIRED_CONFIG_NAMES = re.compile(
    r"\b(?:budget_family|tau_soft)\b"
    r"|\bselection_mode\s*=\s*(?:soft|direct|attention|pooled|dense|hard)\b"
)


def check_inline_markup(location, prose, errors):
    """Flag two ambiguous Markdown patterns found in Obsidian exports."""
    for anchor, label in re.findall(r"\[\[[^\]#|]*#(\d+(?:\.\d+)*)\.? [^\]|]+\|([^\]]+)\]\]", prose):
        section = re.search(r"第 (\d+(?:\.\d+)*) 节|§(\d+(?:\.\d+)*)", label)
        if section and (section[1] or section[2]) != anchor:
            errors.append(f"{location}: link label {label!r} disagrees with §{anchor}")

    # Obsidian may pair a bare name's underscore with a later _{ or _+
    # inside math. Each table cell is parsed independently.
    prose = re.sub(r"\[\[.*?\]\]|!?\[[^\]]*\]\([^)]+\)", " ", prose)
    cells = re.split(r"(?<!\\)\|", prose) if prose.startswith("|") else [prose]
    for cell in cells:
        key = None
        for index, part in enumerate(re.split(r"(?<!\\)\$", cell)):
            if index % 2 == 0:
                key = re.search(r"[A-Za-z][A-Za-z0-9]*_[A-Za-z0-9_]+", part) or key
            elif key and re.search(r"_[{+]", part):
                errors.append(f"{location}: wrap {key[0]} in backticks before inline math")
                break


def check_layout(name, text, errors, *, textbook=False):
    """Check the vault's Markdown subset, leaving visual checks to the reader."""
    front = re.match(r"\A---\n(.*?)\n---(?:\n|$)", text, re.S)
    meta = front[1] if front else ""
    for key in ("type", "status", "tags"):
        if not re.search(rf"^{key}:[ \t]*(?:\S|\n[ \t]+-[ \t]+\S)", meta, re.M):
            errors.append(f"{name}: missing frontmatter {key}")
    if textbook:
        classes = re.search(r"^cssclasses:([^\n]*(?:\n[ \t]+-[^\n]*)*)", meta, re.M)
        if not classes or not re.search(r"(?<![\w-])textbook-math(?![\w-])", classes[1]):
            errors.append(f"{name}: missing textbook-math class")

    display = None
    h1 = depth = columns = 0
    previous_paragraph = -1
    lines = dict(prose_lines(text))
    for line_no, line in lines.items():
        location = f"{name}:{line_no}"
        body = re.sub(r"^\s*(?:>\s*)?", "", line)
        if body == "$$":
            display = line_no if display is None else None
            continue
        if display is not None:
            continue
        if (textbook and h1 and line and
                not re.match(r"^(?:\s|[#>|<^*-]|\+ |\d+\. )", line)):
            if previous_paragraph == line_no - 1:
                errors.append(f"{location}: ordinary paragraph split across source lines")
            previous_paragraph = line_no
        heading = re.match(r"^(#{1,6})\s+", line)
        if heading:
            level = len(heading[1])
            if level > depth + 1:
                errors.append(f"{location}: heading jumps from {depth} to {level}")
            depth = level
            h1 += level == 1
        if line.startswith("|"):
            if not columns and not re.fullmatch(r"\|(?:\s*:?-+:?\s*\|)*\s*:?-+:?\s*\|?\s*",
                                                lines.get(line_no + 1, "")):
                errors.append(f"{location}: missing table header separator")
            cells = len(re.findall(r"(?<!\\)\|", line)) - int(line.rstrip().endswith("|"))
            if columns and cells != columns:
                errors.append(f"{location}: table has {cells} columns, expected {columns}")
            columns = cells
        else:
            columns = 0
        # Ignore literal delimiters in inline code. A display inside a
        # callout or a list uses the same delimiter on its own line.
        prose = re.sub(r"`[^`]*`", "", line)
        if "$$" in prose:
            errors.append(f"{location}: display delimiters must be on separate lines")
        elif len(re.findall(r"(?<!\\)\$", prose)) % 2:
            errors.append(f"{location}: unpaired inline math delimiter")
        elif "$" in prose or "[[" in prose:
            check_inline_markup(location, prose, errors)
    if display is not None:
        errors.append(f"{name}:{display}: unterminated math block")
    if h1 != 1:
        errors.append(f"{name}: expected one top-level heading, found {h1}")


# Names used in unlinked references. Markdown links have their own anchor check.
OWNERS = {
    "共同": "tide", "共同语义": "tide", "共同教材": "tide",
    "TimedDAG": "timed-dag-region-selector",
    "分块": "timed-dag-chunk-prefill", "分块篇": "timed-dag-chunk-prefill",
    "分块教材": "timed-dag-chunk-prefill", "正时延图教材": "positive-delay-graph-finite-cut",
    "共同架构": "weighted-propagation", "架构": "weighted-propagation",
    "带权构造": "weighted-propagation", "接收篇": "reception",
    "构造篇": "building-a-network", "条件篇": "conditional-contributions",
    "KV": "kv-memory",
    "评分篇": "region-scoring", "分配篇": "region-allocation", "分析篇": "allocation-analysis",
}
OWNER = r"(?P<owner>" + "|".join(sorted(OWNERS, key=len, reverse=True)) + r")?\s*"
SECTION = r"\d+(?:\.\d+)*"
RANGE = r"(?:--|—|–|、)"
EQUATION = r"\(\d+[a-z]?\)"
RESULT = r"(?:引理|定理|命题|推论)"
SECTION_REF = re.compile(OWNER + r"(?:§(?P<short>" + SECTION + "(?:" + RANGE + "§?" + SECTION + r")*)"
                         r"|第 (?P<long>" + SECTION + "(?:" + RANGE + SECTION + r")*) 节)")
FORMULA_REF = re.compile(OWNER + r"式\s*(?P<items>" + EQUATION + "(?:" + RANGE + EQUATION + r")*)")
RESULT_REF = re.compile(OWNER + r"(?P<kind>" + RESULT + r") (?P<items>\d+(?:、\d+)*)")
STATEMENT = re.compile(r"^(?:> \[![^]]+\] |\*\*)(" + RESULT + r") (\d+)[：。]")


def reading_lines(text):
    """Keep source line numbers. Skip fenced code, links and math as reference sources."""
    display = False
    for number, line in prose_lines(text):
        if line.lstrip(" >").strip() == "$$":
            display = not display
        elif not display:
            yield number, re.sub(r"`[^`]*`|\[\[.*?\]\]|\[[^\]]*\]\([^)]+\)|"
                                 r"(?<!\\)\$(?:\\.|[^$])*(?<!\\)\$", " ", line)


def numbering(name, text, errors):
    """Build per-book lookup tables and check numbered section and statement order."""
    sections, results = set(), []
    count = defaultdict(int)
    previous = ""
    for n, line in reading_lines(text):
        heading = re.match(r"^(#+) (" + SECTION + r")\.? ", line)
        if heading:
            number = heading[2]
            parent, _, index = number.rpartition(".")
            count[parent] += 1
            if ((parent and not (previous + ".").startswith(parent + "."))
                    or len(heading[1]) != 2 + number.count(".")
                    or int(index) != count[parent]):
                errors.append(f"{name}:{n}: unexpected section number {number}")
            sections.add(number)
            previous = number
        statement = STATEMENT.match(line)
        if statement:
            kind, number = statement.groups()
            results.append((kind, number))
            if int(number) != len(results):
                errors.append(f"{name}:{n}: unexpected statement number {number}")
    tags = re.findall(r"\\tag\{([^}]+)\}", "\n".join(line for _, line in prose_lines(text)))
    expected = [str(i + 1) for i in range(len(tags))]
    if name == "tide":
        # The two inserted equations retain their established references.
        expected = [str(i) for i in range(1, 42)]
        expected.insert(expected.index("18"), "17a")
        expected.insert(expected.index("25"), "25a")
    if tags != expected:
        errors.append(f"{name}: unexpected equation tag sequence")
    return sections, set(tags), set(results)


def check_references(name, text, books, errors):
    """Check explicit references, without inferring the intended mathematical dependency."""
    def source(match):
        target = OWNERS.get(match["owner"], name)
        return target, books.get(target, (set(), set(), set()))

    for n, line in reading_lines(text):
        if re.search(r"(?:前置教材|上篇|前篇)式\s*\(", line):
            errors.append(f"{name}:{n}: name the textbook for this equation")
        for m in SECTION_REF.finditer(line):
            target, entries = source(m)
            for value in re.findall(SECTION, m["short"] or m["long"]):
                if value not in entries[0]:
                    errors.append(f"{name}:{n}: missing {target} §{value}")
        for m in FORMULA_REF.finditer(line):
            target, entries = source(m)
            for value in re.findall(EQUATION, m["items"]):
                if value[1:-1] not in entries[1]:
                    errors.append(f"{name}:{n}: missing {target} 式 {value}")
        for m in RESULT_REF.finditer(line):
            target, entries = source(m)
            for value in m["items"].split("、"):
                if (m["kind"], value) not in entries[2]:
                    errors.append(f"{name}:{n}: missing {target} {m['kind']} {value}")


# Unnumbered results have the same standing as numbered ones in the index.
RESULT_TITLE = re.compile(r"^(?:> \[![^]]+\] |\*\*)(" + RESULT + r"(?: \d+)?)[：。]")
INDEX_ENTRY = re.compile(r"^\| [^|]*?\[(" + RESULT + r"(?: \d+)?)\]\(\.\./([^#)]+)#([^)]+)\)")


def result_locations(text):
    """Match the enclosing section, independent of callout formatting."""
    section = ""
    for _, line in prose_lines(text):
        if line.startswith("#"):
            section = slug(heading_text(line.lstrip("# ")))
        match = RESULT_TITLE.match(line)
        if match:
            yield match[1], section


def check_result_index(locations, index, errors):
    """Check coverage and location, leaving hypotheses and proofs for review."""
    expected = Counter(locations)
    found = Counter(m.groups() for _, line in prose_lines(index) if (m := INDEX_ENTRY.match(line)))
    for difference, label in ((expected - found, "missing"), (found - expected, "unexpected")):
        for (result, name, section), n in sorted(difference.items()):
            errors.append(f"mathematical-results.md: {label} {n} × {result} at {name}#{section}")


def check_formulas(path, errors):
    """Check TeX grouping. Numbered references are checked across books."""
    text = "\n".join(re.sub(r"`[^`]*`", "", line) for _, line in prose_lines(path.read_text()))
    for match in re.finditer(r"\$\$[\s\S]*?\$\$|\$(?!\$)[^\n$]*\$", text):
        formula = match[0]
        unsupported = re.search(r"\\(?:multicolumn|multirow)\b", formula)
        if unsupported:
            number = text.count("\n", 0, match.start() + unsupported.start()) + 1
            errors.append(f"{path.relative_to(ROOT)}:{number}: unsupported MathJax command {unsupported[0]}")
        level = 0
        for brace in re.finditer(r"(?<!\\)[{}]", formula):
            level += 1 if brace[0] == "{" else -1
            if level < 0:
                break
        if level != 0:
            number = text.count("\n", 0, match.start()) + 1
            errors.append(f"{path.relative_to(ROOT)}:{number}: unbalanced TeX braces")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--require-built', action='store_true',
                        help='Also require every registered artifact after a complete build.')
    args = parser.parse_args()
    try:
        registry = ArtifactRegistry(ROOT)
        errors, pending = registry.audit(args.require_built)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f'artifact manifest: {exc}', file=sys.stderr)
        return 1
    # Include new documents before staging, while respecting the repository's ignores.
    names = subprocess.check_output(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "*.md"],
        cwd=ROOT,
    ).decode().split("\0")
    # Generated notes are ignored by Git but are still checked when available.
    names += [name for name in registry.outputs if name.endswith('.md')]
    paths = sorted({(ROOT / name).resolve() for name in names if name
                    and (ROOT / name).is_file()
                    and not any(part in {".playwright-cli", "appendices"}
                                for part in Path(name).parts)})
    by_name = defaultdict(list)
    for path in paths:
        by_name[path.stem].append(path)
    canonical = {BASE / name for name in CANONICAL_HASHES}
    drawings = {BASE / name for name in COMMON_DRAWINGS}
    for path in drawings:
        if path.relative_to(ROOT).as_posix() not in registry.asset_sources:
            errors.append(f"{path.relative_to(ROOT)}: missing canonical asset source")
    for name, expected in (CANONICAL_HASHES | COMMON_DRAWINGS).items():
        path = BASE / name
        if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            errors.append(f"{path.relative_to(ROOT)}: canonical edition changed; review the diff")
    for name in REMOVED_ENTRIES:
        if (BASE / f"{name}.md").exists():
            errors.append(f"{name}.md: obsolete redirect entry has returned")

    textbooks = {p for p in paths if p.is_relative_to(BASE)
                 and p.name.endswith("-learning-note.md")}
    for path in textbooks:
        if path.parent in (BASE, BASE / "theory/graphs", BASE / "theory/evaluation") and path not in canonical:
            errors.append(f"{path.relative_to(ROOT)}: unregistered canonical edition")
    if len({p.name for p in textbooks}) != len(textbooks):
        errors.append("textbook names must be unique for cross-book references")
    locations = []
    layout_count = 0
    links = 0
    inbound = 0
    for source in paths:
        text = source.read_text()
        inside = source.is_relative_to(BASE)
        if inside and (source in textbooks or source.name == 'README.md'
                       or (text.startswith("---\n") and "textbook-math" in text.partition("\n---")[0])
                       or source.parent.name in {'instances', 'topologies', 'properties', 'evaluation', 'reference'}):
            check_layout(source.relative_to(ROOT), text, errors, textbook=source in textbooks)
            layout_count += 1
        if inside and (source in textbooks or source.parent.name in
                       {"instances", "topologies", "properties", "evaluation"}):
            locations.extend((result, source.relative_to(BASE).as_posix(), section)
                             for result, section in result_locations(text))
        if inside and any(ord(char) < 32 and char not in "\n\t\r" for char in text):
            errors.append(f"{source.relative_to(ROOT)}: unexpected control character")
        if inside and source not in canonical and not source.is_relative_to(BASE / "records"):
            for number, line in enumerate(text.splitlines(), 1):
                for match in RETIRED_CONFIG_NAMES.finditer(line):
                    errors.append(
                        f"{source.relative_to(ROOT)}:{number}: retired configuration name: {match[0]}"
                    )
        for number, raw, wiki in references(text):
            target = unquote(raw.strip().strip("<>"))
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("//"):
                continue
            path, separator, anchor = target.partition("#")
            destination = resolve(source, path, wiki, by_name, registry)
            concerns_tide = (inside or BASE.name in path or Path(path).stem in REMOVED_ENTRIES
                             or destination is not None and destination.is_relative_to(BASE))
            if not concerns_tide:
                continue
            links += 1
            inbound += not inside
            location = f"{source.relative_to(ROOT)}:{number}"
            if destination is None:
                errors.append(f"{location}: missing target {raw}")
            elif (separator and destination.suffix == ".md" and destination.is_file()
                  and anchor not in anchors(destination)):
                errors.append(f"{location}: missing anchor {raw}")
            common_drawing = source == BASE / 'tide-learning-note.md' and destination in drawings
            if source in canonical and destination not in canonical and not common_drawing:
                errors.append(f"{location}: canonical textbook refers to downstream material: {raw}")

    check_result_index(locations, (BASE / "records/mathematical-results.md").read_text(), errors)
    sources = {p.name.removesuffix("-learning-note.md"): p for p in sorted(textbooks)}
    books = {name: numbering(name, p.read_text(), errors) for name, p in sources.items()}
    for name, path in sources.items():
        check_formulas(path, errors)
        check_references(name, path.read_text(), books, errors)
    for path in BASE.rglob("*"):
        if path.is_dir() and not any(path.iterdir()) and not registry.recognizes(path):
            errors.append(f"{path.relative_to(ROOT)}: empty directory")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    documents = sum(path.is_relative_to(BASE) for path in paths)
    print(f"PASS: {len(canonical)} canonical editions match; links confined to textbooks and {len(drawings)} reviewed source drawings")
    print(f"PASS: {len(locations)} stated results linked at their defining sections")
    print(f"PASS: {links} local Markdown/wiki links ({inbound} incoming) across {documents} Tide documents")
    print(f"PASS: frontmatter, headings, table columns and math delimiters in {layout_count} sources")
    print(f"PASS: explicit references and TeX grouping in {len(books)} textbooks, "
          f"{sum(len(b[1]) for b in books.values())} numbered equations; no empty directories")
    print("PASS: no retired sending configuration names in current noncanonical documents")
    print(f'{"PENDING" if pending else "PASS"}: {len(pending)} registered outputs await local build')
    return 0


if __name__ == "__main__":
    sys.exit(main())
