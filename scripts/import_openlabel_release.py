#!/usr/bin/env python3
"""Import the ASAM OpenLABEL 1.0.0 release into standards/asam-openlabel/.

Write mode copies the release files from ASAM's zip and the slides from ASAM's
public download link. It records their SHA-256 hashes in SHA256SUMS and converts
the specification HTML into Markdown chapters and figures:

    python scripts/import_openlabel_release.py OpenLabel.zip Release_Presentation_ASAM_OpenLABEL_V1-0-0.pdf

Check mode rebuilds every file from the committed release files. It fails when a
release file has a hash that SHA256SUMS does not list, when the slides are not
ASAM's public copy, when a chapter or figure differs, and when the directory
holds a file that the importer does not write:

    python scripts/import_openlabel_release.py --check
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path
from urllib.parse import unquote_to_bytes

from bs4 import BeautifulSoup, Comment, NavigableString, Tag

TARGET = Path(__file__).resolve().parent.parent / "standards" / "asam-openlabel"
SPEC = "specification/ASAM_OpenLABEL_BS_V1-0-0.html"
SLIDES = "release_presentation/Release_Presentation_ASAM_OpenLABEL_V1-0-0.pdf"
SLIDES_URL = "https://www.asam.net/index.php?eID=dumpFile&t=f&f=4565&token=0bcf0a6ad0095c714068bedd815562aa5a173350"
PUBLIC_SLIDES_SHA256 = "b66166620e30b350dd5de23fef61a9dee80402cd1104ec4ab504275db75a5dea"
RELEASE = frozenset({
    "README.txt",
    SPEC,
    SLIDES,
    "schema/openlabel_json_schema.json",
    "ontologies/openlabel_ontology_scenario_tags.ttl",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_class_MODE_POLY2D_ABSOLUTE.json",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_class_MODE_POLY2D_SRF6DCC.json",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_class_b64.json",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_instances_MODE_POLY2D_ABSOLUTE.json",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_instances_MODE_POLY2D_SRF6DCC.json",
    "examples/openlabel-3-MmXdwhyIQhtb4-8NqHQ_instances_b64.json",
    "examples/openlabel100_example_cuboids.json",
    "examples/openlabel100_point_cloud_labels_rle.json",
    "examples/openlabel100_test_bbox_simple.json",
    "examples/openlabel100_test_bbox_simple_attributes.json",
})
SUMS = "SHA256SUMS"
DOCS = frozenset({"DELIVERABLES.md", "INDEX.md"})
IMAGE_EXT = {"image/png": "png", "image/svg+xml": "svg"}
MATH = re.compile(r"\\\(([^`]*?)\\\)")
HEADER = """# ASAM OpenLABEL v1.0.0 — {title}

- **Source**: ASAM_OpenLABEL_BS_V1-0-0.html
- **Version**: v1.0.0
- **Date**: 2021-11-12
- **License**: Unrestricted distribution (ASAM e.V.)

---

"""
BR = "\x00"


def from_zip(zip_path: Path, slides_path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(zip_path) as z:
        names = Counter(n for n in z.namelist() if not n.endswith("/"))
        if names != Counter(RELEASE):
            sys.exit(
                f"{zip_path.name} is not the OpenLABEL 1.0.0 release. "
                f"Missing: {sorted(RELEASE - names.keys())}. Extra: {sorted((names - Counter(RELEASE)).elements())}."
            )
        release = {n: z.read(n) for n in RELEASE}
    slides = slides_path.read_bytes()
    if not public(slides):
        sys.exit(f"{slides_path.name} is not ASAM's public copy of the release slides. Download it from {SLIDES_URL}")
    return release | {SLIDES: slides}


def public(slides: bytes) -> bool:
    return hashlib.sha256(slides).hexdigest() == PUBLIC_SLIDES_SHA256


def from_tree() -> dict[str, bytes]:
    missing = sorted(n for n in RELEASE if not (TARGET / n).is_file())
    if missing:
        sys.exit(f"release files missing: {missing}")
    release = {n: (TARGET / n).read_bytes() for n in RELEASE}
    pointers = sorted(n for n, data in release.items() if data.startswith(b"version https://git-lfs"))
    if pointers:
        sys.exit("\n".join(f"{n} is a Git LFS pointer. Run `git lfs pull`." for n in pointers))
    return release


def sha256sums(release: dict[str, bytes]) -> bytes:
    return "".join(f"{hashlib.sha256(data).hexdigest()}  {name}\n" for name, data in sorted(release.items())).encode()


def elements(el: Tag) -> list[Tag]:
    out = []
    for child in el.children:
        if isinstance(child, Tag):
            out.append(child)
        elif not isinstance(child, Comment) and child.strip():
            raise ValueError(f"stray text {child.strip()[:60]!r} in <{sig(el)}>")
    return out


def sig(el: Tag) -> str:
    classes = el.get("class") or []
    return f"{el.name}.{classes[0]}" if classes else el.name


def shape(el: Tag, *expected: str) -> list[Tag]:
    kids = elements(el)
    found = tuple(sig(k) for k in kids)
    if found != expected:
        raise ValueError(f"<{sig(el)}> holds {list(found)}, expected {list(expected)}")
    return kids


def figures(content: Tag) -> dict[int, tuple[str, bytes]]:
    out: dict[int, tuple[str, bytes]] = {}
    for number, img in enumerate(content.find_all("img"), 1):
        if sig(img.parent) != "div.content" or sig(img.parent.parent) != "div.imageblock":
            raise ValueError(f"image {number} is not in an image block")
        _, title = shape(img.parent.parent, "div.content", "div.title")
        if not title.get_text().startswith(f"Figure {number}."):
            raise ValueError(f"image {number} has title {title.get_text()!r}")
        meta, _, payload = img.get("src", "").partition(",")
        mime = meta.removeprefix("data:").split(";")[0]
        if not meta.startswith("data:") or mime not in IMAGE_EXT:
            raise ValueError(f"image {number} is not an embedded PNG or SVG")
        data = base64.b64decode(payload) if meta.endswith(";base64") else unquote_to_bytes(payload)
        out[id(img)] = (f"figures/figure-{number:03d}.{IMAGE_EXT[mime]}", data)
    return out


def chapters(content: Tag) -> list[tuple[str, str, Tag]]:
    out = []
    for index, top in enumerate(elements(content)):
        if index == 0 and top.get("id") == "preamble":
            out.append(("00-preamble.md", "Preamble", top))
            continue
        if sig(top) != "div.sect1":
            raise ValueError(f"unhandled top-level <{sig(top)}>")
        h2, _ = shape(top, "h2", "div.sectionbody")
        title = " ".join(h2.get_text().split())
        slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"^\d+\.\s*", "", title).lower()).strip("-")
        out.append((f"{index:02d}-{slug}.md", title, top))
    return out


def math(text: str) -> str:
    out = MATH.sub(r"$`\1`$", text)
    if "\\(" in out or "\\)" in out:
        raise ValueError(f"unpaired math delimiter in {text.strip()[:60]!r}")
    return out


def _wrap(start: str, end: str, text: str) -> str:
    core = text.strip()
    if not core:
        return text
    return text[: len(text) - len(text.lstrip())] + start + core + end + text[len(text.rstrip()) :]


class Converter:
    def __init__(self, html: bytes) -> None:
        content = BeautifulSoup(html.decode("utf-8"), "html.parser").find("div", id="content")
        if content is None:
            raise ValueError('no <div id="content">')
        self.figures = figures(content)
        self.chapters = chapters(content)
        self.targets = {a["href"][1:] for a in content.find_all("a", href=re.compile(r"^#"))}
        self.first: dict[str, Tag] = {}
        self.homes: dict[str, str] = {}
        for name, _, top in self.chapters:
            for el in top.find_all(id=True):
                if el["id"] not in self.first:
                    self.first[el["id"]] = el
                    self.homes[el["id"]] = name
        self.anchored: set[str] = set()
        self.chapter = ""

    def files(self) -> dict[str, bytes]:
        out = dict(self.figures.values())
        for name, title, top in self.chapters:
            self.chapter = name
            out[name] = (HEADER.format(title=title) + self.document(top)).encode("utf-8")
        if self.targets != self.anchored:
            raise ValueError(f"links point to ids without an anchor: {sorted(self.targets - self.anchored)}")
        return out

    def document(self, top: Tag) -> str:
        out = ""
        for i, (kind, md) in enumerate(self.blocks(top)):
            if i:
                out += "\n\n" if kind == "image" else "\n\n\n"
            out += md
        return out + "\n"

    def blocks(self, el: Tag) -> list[tuple[str, str]]:
        return [block for child in elements(el) for block in self.block(child)]

    def block(self, el: Tag) -> list[tuple[str, str]]:
        kind = sig(el)
        if kind in {"h2", "h3", "h4", "h5", "h6"}:
            return [("h", "#" * int(el.name[1]) + " " + self.anchor(el) + self.inline(el))]
        if kind == "table.tableblock":
            return [("table", self.table(el))]
        if re.fullmatch(r"div\.(sectionbody|sect[1-5])", kind):
            return self.blocks(el)
        if kind == "div.paragraph":
            (p,) = shape(el, "p")
            return [("p", self.inline(p, br="\\\n"))]
        if kind == "div.ulist":
            (ul,) = shape(el, "ul")
            return [("list", self.ulist(ul, 0))]
        if kind == "div.dlist":
            (dl,) = shape(el, "dl")
            return self.dlist(dl)
        if kind == "div.admonitionblock":
            return [("admon", self.admonition(el))]
        if kind == "div.imageblock":
            content, title = shape(el, "div.content", "div.title")
            (img,) = shape(content, "img")
            path = self.figures[id(img)][0]
            return [("image", f"{self.anchor(el)}![{img.get('alt', '')}]({path})\n\n*{self.inline(title)}*")]
        if kind == "div.listingblock":
            (content,) = shape(el, "div.content")
            (pre,) = shape(content, "pre.rouge")
            (code,) = shape(pre, "code")
            (table,) = shape(code, "table.linenotable")
            (tbody,) = shape(table, "tbody")
            (tr,) = shape(tbody, "tr")
            _, source = shape(tr, "td.linenos", "td.code")
            (source,) = shape(source, "pre")
            return [("fence", f"```{code.get('data-lang', '')}\n{source.get_text().rstrip(chr(10))}\n```")]
        if kind == "div.literalblock":
            (content,) = shape(el, "div.content")
            (pre,) = shape(content, "pre")
            if pre.find(True):
                raise ValueError(f"markup inside literal block {pre.get_text()[:60]!r}")
            anchor = self.anchor(el)
            fence = f"```\n{pre.get_text().rstrip(chr(10))}\n```"
            return [("fence", f"{anchor}\n\n{fence}" if anchor else fence)]
        raise ValueError(f"unhandled block <{kind}>")

    def anchor(self, el: Tag) -> str:
        key = el.get("id")
        if key not in self.targets or self.first[key] is not el:
            return ""
        self.anchored.add(key)
        return f'<a id="{key}"></a>'

    def inline(self, el: Tag, br: str | None = None) -> str:
        text = re.sub(r"[ \t\r\n]+", " ", self._inline(el)).strip(" " + BR)
        if br is None and BR in text:
            raise ValueError(f"line break inside {text[:60]!r}")
        return re.sub(rf" ?{BR} ?", br or "", text)

    def _inline(self, el: Tag) -> str:
        parts = []
        for child in el.children:
            if isinstance(child, Comment):
                continue
            if isinstance(child, NavigableString):
                parts.append(math(child))
                continue
            kind = sig(child)
            if kind == "code":
                parts.append(self.code(child))
            elif kind == "strong":
                parts.append(_wrap("**", "**", self._inline(child)))
            elif kind == "em":
                parts.append(_wrap("*", "*", self._inline(child)))
            elif kind == "span.underline":
                parts.append(_wrap("<ins>", "</ins>", self._inline(child)))
            elif kind == "span.blue":
                parts.append(self._inline(child))
            elif child.name == "a":
                parts.append(self.link(child))
            elif kind == "br":
                parts.append(BR)
            else:
                raise ValueError(f"unhandled inline <{kind}>")
        return "".join(parts)

    def code(self, el: Tag) -> str:
        text = el.get_text()
        if "`" in text:
            raise ValueError(f"backtick in inline code {text!r}")
        if not el.find(True):
            return f"`{text}`"
        (a,) = shape(el, "a.bare")
        if a.find(True) or not re.match(r"https?://", a.get("href", "")):
            raise ValueError(f"unhandled link in inline code {str(a)[:80]!r}")
        return f"[`{text}`]({a['href']})"

    def link(self, a: Tag) -> str:
        href = a.get("href")
        if href is None:
            if a.contents or not a.get("id"):
                raise ValueError(f"unhandled <a> {str(a)[:80]!r}")
            return self.anchor(a)
        text = self._inline(a)
        if href.startswith("#"):
            key = href[1:]
            if key not in self.homes:
                raise ValueError(f"link to missing id {key!r}")
            home = self.homes[key]
            return f"[{text}]({'' if home == self.chapter else home}#{key})"
        if re.match(r"https?://", href):
            return f"[{text}]({href})"
        raise ValueError(f"unhandled link {href!r}")

    def ulist(self, ul: Tag, depth: int) -> str:
        lines = []
        for li in elements(ul):
            kids = elements(li)
            kinds = [sig(k) for k in kids]
            if li.name != "li" or kinds[:1] != ["p"] or set(kinds[1:]) - {"div.ulist"}:
                raise ValueError(f"<{sig(li)}> holds {kinds}")
            lines.append("  " * depth + "- " + self.inline(kids[0], br="\\\n" + "  " * (depth + 1)))
            for sub in kids[1:]:
                (inner,) = shape(sub, "ul")
                lines.append(self.ulist(inner, depth + 1))
        return "\n".join(lines)

    def dlist(self, dl: Tag) -> list[tuple[str, str]]:
        items = elements(dl)
        if [i.name for i in items] != ["dt", "dd"] * (len(items) // 2):
            raise ValueError(f"<dl> holds {[sig(i) for i in items]}")
        out: list[tuple[str, str]] = []
        for dt, dd in zip(items[::2], items[1::2]):
            first, *rest = elements(dd)
            if sig(first) != "p":
                raise ValueError(f"<dd> starts with <{sig(first)}>")
            out.append(("dt", f"**{self.inline(dt)}**\\\n{self.inline(first)}"))
            out.extend(block for el in rest for block in self.block(el))
        return out

    def admonition(self, el: Tag) -> str:
        (table,) = shape(el, "table")
        (tr,) = shape(table, "tr")
        icon, body = shape(tr, "td.icon", "td.content")
        (i,) = shape(icon, "i.fa")
        if not i.get("title"):
            raise ValueError("admonition icon has no title")
        label = i["title"].upper()
        if not any(isinstance(c, Tag) and c.name == "div" for c in body.children):
            return f"> **{label}**: {self.inline(body)}"
        title, *paragraphs = elements(body)
        if sig(title) != "div.title" or not paragraphs or any(sig(p) != "div.paragraph" for p in paragraphs):
            raise ValueError(f"admonition holds {[sig(k) for k in elements(body)]}")
        lines = [f"> **{label}**: **{self.inline(title)}**"]
        for paragraph in paragraphs:
            (p,) = shape(paragraph, "p")
            lines += [">", "> " + self.inline(p)]
        return "\n".join(lines)

    def table(self, el: Tag) -> str:
        parts = elements(el)
        if {p.name for p in parts} - {"caption", "colgroup", "thead", "tbody"}:
            raise ValueError(f"<table> holds {[sig(p) for p in parts]}")
        rows: dict[str, list[list[str]]] = {"thead": [], "tbody": []}
        for part in parts:
            for tr in elements(part) if part.name in rows else []:
                cells = elements(tr)
                if tr.name != "tr" or any(
                    c.name not in {"th", "td"} or c.get("colspan", "1") != "1" or c.get("rowspan", "1") != "1"
                    for c in cells
                ):
                    raise ValueError(f"unhandled table row {str(tr)[:80]!r}")
                rows[part.name].append([self.cell(c) for c in cells])
        head, body = rows["thead"], rows["tbody"]
        if len(head) > 1 or not (head or body):
            raise ValueError(f"table has {len(head)} header rows and {len(body)} body rows")
        width = len((head or body)[0])
        header = head[0] if head else [""] * width
        if any(len(row) != width for row in [header, *body]):
            raise ValueError("table rows differ in length")
        lines = ["| " + " | ".join(header) + " |", "|" + " --- |" * width]
        lines += ["| " + " | ".join(row) + " |" for row in body]
        caption = el.find("caption", recursive=False)
        anchor = self.anchor(el)
        if anchor and caption is None:
            raise ValueError(f"table {el['id']} is a link target without a caption")
        return (f"*{anchor}{self.inline(caption)}*\n\n" if caption else "") + "\n".join(lines)

    def cell(self, el: Tag) -> str:
        if el.find("p", recursive=False) is None:
            return self.inline(el, br="<br>").replace("|", "\\|")
        paragraphs = elements(el)
        if any(sig(p) != "p.tableblock" for p in paragraphs):
            raise ValueError(f"table cell holds {[sig(p) for p in paragraphs]}")
        return "<br>".join(self.inline(p, br="<br>") for p in paragraphs).replace("|", "\\|")


def strays(files: dict[str, bytes]) -> list[str]:
    on_disk = {p.relative_to(TARGET).as_posix() for p in TARGET.rglob("*") if p.is_file()}
    return sorted(on_disk - files.keys() - DOCS)


def sums_problems(committed: bytes, rebuilt: bytes) -> list[str]:
    listed = {}
    for line in committed.decode("utf-8", "replace").splitlines():
        sha, _, name = line.partition("  ")
        listed[name] = sha
    found = []
    for line in rebuilt.decode().splitlines():
        sha, _, name = line.partition("  ")
        if listed.get(name) != sha:
            found.append(f"{name} has SHA-256 {sha}, not the one in {SUMS}")
    return found or [f"differs: {SUMS}"]


def differences(files: dict[str, bytes]) -> list[str]:
    found = []
    for name, data in sorted(files.items()):
        path = TARGET / name
        if not path.is_file():
            found.append(f"missing: {name}")
        elif path.read_bytes() != data:
            found += sums_problems(path.read_bytes(), data) if name == SUMS else [f"differs: {name}"]
    return found


def check(release: dict[str, bytes]) -> int:
    files = {**release, SUMS: sha256sums(release)}
    problems = differences(files)
    if not public(release[SLIDES]):
        problems.append(f"{SLIDES} is not ASAM's public copy of the release slides")
    try:
        converted = Converter(release[SPEC]).files()
    except ValueError as error:
        problems.append(f"cannot convert {SPEC}: {error}")
    else:
        files |= converted
        problems += differences(converted)
        problems += [f"not written by the importer: {name}" for name in strays(files)]
    for problem in problems:
        print(problem)
    print(f"{len(files)} files checked, {len(problems)} problems")
    return 1 if problems else 0


def write(files: dict[str, bytes]) -> None:
    for name, data in files.items():
        (TARGET / name).parent.mkdir(parents=True, exist_ok=True)
        (TARGET / name).write_bytes(data)
    stale = strays(files)
    for name in stale:
        (TARGET / name).unlink()
        print(f"removed {name}")
    print(f"wrote {len(files)} files, removed {len(stale)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("zip", nargs="?", type=Path, help="ASAM's OpenLABEL 1.0.0 release zip")
    parser.add_argument("slides", nargs="?", type=Path, help="the release slides from ASAM's public download link")
    parser.add_argument("--check", action="store_true", help="rebuild from the committed release files and compare")
    args = parser.parse_args()
    if (args.check, args.zip is None, args.slides is None) not in {(True, True, True), (False, False, False)}:
        parser.error("pass ZIP and SLIDES, or --check alone")
    if args.check:
        return check(from_tree())
    release = from_zip(args.zip, args.slides)
    try:
        files = {**release, SUMS: sha256sums(release), **Converter(release[SPEC]).files()}
    except ValueError as error:
        sys.exit(f"cannot convert {SPEC}: {error}")
    write(files)
    return 0


if __name__ == "__main__":
    sys.exit(main())
