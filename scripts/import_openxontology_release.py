#!/usr/bin/env python3
"""Import the ASAM OpenXOntology 1.0.0 Concept release into standards/asam-openxontology/.

Write mode copies the five release files from ASAM's zip, checks each against the SHA-256
that this script pins, records them in SHA256SUMS and converts the user guide HTML into
Markdown chapters and figures:

    python scripts/import_openxontology_release.py ASAM_OpenXONTOLOGY_BS_V1-0-0-PR1-43-g0248cfe.zip

Check mode rebuilds every file from the committed release files. It fails when a release
file has another SHA-256 than the release, when a chapter or figure differs, and when the
directory holds a file that the importer does not write:

    python scripts/import_openxontology_release.py --check

ASAM renders the user guide with Asciidoctor, like the OpenLABEL specification, so the
conversion extends the one in import_openlabel_release.py. It adds the blocks that the
OpenLABEL HTML does not have.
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

from bs4 import BeautifulSoup, Tag

from import_openlabel_release import Converter, chapters, elements, shape, sig

TARGET = Path(__file__).resolve().parent.parent / "standards" / "asam-openxontology"
BUILD = "V1-0-0-PR1-43-g0248cfe"
ZIP_ROOT = f"ASAM_OpenXONTOLOGY_BS_{BUILD}/"
GUIDE = f"documentation/html/ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_{BUILD}.html"
RELEASE = {
    GUIDE: "dfd3a44d31c1db57d6d6219485c1c93aa37f3e52e8c3b2eb94955f0a894f4037",
    f"documentation/html/ASAM_OpenXONTOLOGY_ModelReference_BS_2_of_2_{BUILD}.html": "8d60a76882efbc8d3b523d2a9b53fa55b4d42c2c64f627de99803022c1d5f5f5",
    f"documentation/pdf/ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_{BUILD}.pdf": "cef13d9aadd2a5d27221123a5fac5b9dc7a5379ef34a39966fe772b75794de9d",
    f"documentation/pdf/ASAM_OpenXONTOLOGY_ModelReference_BS_2_of_2_{BUILD}.pdf": "0a0be12258adc091259351ac1a33da4c82212c930692dffaf546d65a2649c4e1",
    "ontology/OpenXOntology.ttl": "962a64623e785ad3050ab1c7106e8589127aa9de5cc456b27ab59bd4e1a019b6",
}
SUMS = "SHA256SUMS"
DOCS = frozenset({"DELIVERABLES.md", "INDEX.md"})
IMAGE_EXT = {"image/png": "png", "image/svg+xml": "svg", "image/gif": "gif"}
HEADER = f"""# ASAM OpenXOntology 1.0.0 Concept — {{title}}

- **Source**: {Path(GUIDE).name}
- **Version**: 1.0.0 Concept. The HTML gives the build as 1.0.0-PR1-43-g0248cfe
- **Status**: Concept
- **Date**: 2022-01-24
- **License**: Unrestricted distribution (ASAM e.V.)

---

"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def from_zip(zip_path: Path) -> dict[str, bytes]:
    with zipfile.ZipFile(zip_path) as z:
        names = Counter(n for n in z.namelist() if not n.endswith("/"))
        expected = Counter(ZIP_ROOT + n for n in RELEASE)
        if names != expected:
            sys.exit(
                f"{zip_path.name} is not the OpenXOntology 1.0.0 Concept release. "
                f"Missing: {sorted(expected.keys() - names.keys())}. Extra: {sorted((names - expected).elements())}."
            )
        release = {n: z.read(ZIP_ROOT + n) for n in RELEASE}
    changed = sorted(n for n, data in release.items() if sha256(data) != RELEASE[n])
    if changed:
        sys.exit(f"{zip_path.name} holds other bytes than the release in: {changed}")
    return release


def from_tree() -> dict[str, bytes]:
    missing = sorted(n for n in RELEASE if not (TARGET / n).is_file())
    if missing:
        sys.exit(f"release files missing: {missing}")
    release = {n: (TARGET / n).read_bytes() for n in RELEASE}
    pointers = sorted(n for n, data in release.items() if data.startswith(b"version https://git-lfs"))
    if pointers:
        sys.exit("\n".join(f"{n} is a Git LFS pointer. Run `git lfs pull`." for n in pointers))
    return release


def sha256sums() -> bytes:
    return "".join(f"{sha}  {name}\n" for name, sha in sorted(RELEASE.items())).encode()


def figures(content: Tag) -> dict[int, tuple[str, bytes]]:
    """Name Figure N figure-NNN, and the Nth image without a title image-NNN."""
    out: dict[int, tuple[str, bytes]] = {}
    count = Counter()
    for img in content.find_all("img"):
        block = img.parent.parent
        if sig(img.parent) != "div.content" or sig(block) != "div.imageblock":
            raise ValueError(f"image {img.get('alt')!r} is not in an image block")
        kids = elements(block)
        if [sig(k) for k in kids] == ["div.content", "div.title"]:
            count["figure"] += 1
            if not kids[1].get_text().startswith(f"Figure {count['figure']}."):
                raise ValueError(f"figure {count['figure']} has title {kids[1].get_text()!r}")
            stem = f"figure-{count['figure']:03d}"
        elif [sig(k) for k in kids] == ["div.content"]:
            count["image"] += 1
            stem = f"image-{count['image']:03d}"
        else:
            raise ValueError(f"image block holds {[sig(k) for k in kids]}")
        meta, _, payload = img.get("src", "").partition(",")
        mime = meta.removeprefix("data:").split(";")[0]
        if not meta.startswith("data:") or mime not in IMAGE_EXT:
            raise ValueError(f"{stem} is not an embedded PNG, SVG or GIF")
        data = base64.b64decode(payload) if meta.endswith(";base64") else unquote_to_bytes(payload)
        out[id(img)] = (f"figures/{stem}.{IMAGE_EXT[mime]}", data)
    return out


def indent(md: str, pad: str) -> str:
    return "\n".join(pad + line if line else "" for line in md.split("\n"))


def quote(md: str) -> str:
    return "\n".join("> " + line if line else ">" for line in md.split("\n"))


class GuideConverter(Converter):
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

    def nested(self, el: Tag) -> str:
        return "\n\n".join(md for _, md in self.blocks(el))

    def block(self, el: Tag) -> list[tuple[str, str]]:
        kind = sig(el)
        if kind == "div" and not elements(el) and "page-break" in el.get("style", ""):
            return []
        if kind == "div.imageblock":
            content, *title = elements(el)
            (img,) = shape(content, "img")
            md = f"{self.anchor(el)}![{img.get('alt', '')}]({self.figures[id(img)][0]})"
            return [("image", md + "".join(f"\n\n*{self.inline(t)}*" for t in title))]
        if kind in {"div.ulist", "div.olist"}:
            (lst,) = elements(el)
            if lst.name not in {"ul", "ol"}:
                raise ValueError(f"<{kind}> holds <{sig(lst)}>")
            return [("list", self.list_block(lst))]
        if kind == "div.exampleblock":
            title, content = shape(el, "div.title", "div.content")
            return [("quote", self.anchor(el) + quote(f"**{self.inline(title)}**\n\n{self.nested(content)}"))]
        if kind == "div.listingblock":
            return [("fence", self.listing(el))]
        return super().block(el)

    def list_block(self, lst: Tag) -> str:
        items = []
        for number, li in enumerate(elements(lst), int(lst.get("start", 1))):
            if li.name != "li":
                raise ValueError(f"<{sig(lst)}> holds <{sig(li)}>")
            first, *rest = elements(li)
            if sig(first) != "p":
                raise ValueError(f"<li> starts with <{sig(first)}>")
            marker = f"{number}. " if lst.name == "ol" else "- "
            pad = " " * len(marker)
            item = marker + self.inline(first, br="\\\n" + pad)
            for index, child in enumerate(rest):
                for kind, md in self.block(child):
                    item += ("\n" if index == 0 and kind == "list" else "\n\n") + indent(md, pad)
            items.append(item)
        return "\n".join(items)

    def listing(self, el: Tag) -> str:
        kids = elements(el)
        title = kids.pop(0) if kids and sig(kids[0]) == "div.title" else None
        if [sig(k) for k in kids] != ["div.content"]:
            raise ValueError(f"listing block holds {[sig(k) for k in elements(el)]}")
        (pre,) = elements(kids[0])
        if sig(pre) == "pre.highlightjs":
            (code,) = elements(pre)
            lang = (code.get("class") or [""])[0].removeprefix("language-")
            if code.name != "code" or not lang:
                raise ValueError(f"listing holds <{sig(code)}>")
            source = code
        elif sig(pre) == "pre":
            lang, source = "", pre
        else:
            raise ValueError(f"listing holds <{sig(pre)}>")
        if source.find(True):
            raise ValueError(f"markup inside listing {source.get_text()[:60]!r}")
        text = source.get_text().rstrip("\n")
        if "```" in text:
            raise ValueError(f"code fence inside listing {text[:60]!r}")
        fence = f"```{lang}\n{text}\n```"
        caption = f"*{self.anchor(el)}{self.inline(title)}*" if title else self.anchor(el)
        return f"{caption}\n\n{fence}" if caption else fence


def strays(files: dict[str, bytes]) -> list[str]:
    on_disk = {p.relative_to(TARGET).as_posix() for p in TARGET.rglob("*") if p.is_file()}
    return sorted(on_disk - files.keys() - DOCS)


def differences(files: dict[str, bytes]) -> list[str]:
    found = []
    for name, data in sorted(files.items()):
        path = TARGET / name
        if not path.is_file():
            found.append(f"missing: {name}")
        elif path.read_bytes() != data:
            found.append(f"differs: {name}")
    return found


def check(release: dict[str, bytes]) -> int:
    files = {**release, SUMS: sha256sums()}
    problems = [
        f"{name} has SHA-256 {sha256(data)}, not the release's {RELEASE[name]}"
        for name, data in sorted(release.items())
        if sha256(data) != RELEASE[name]
    ]
    problems += differences({SUMS: files[SUMS]})
    try:
        converted = GuideConverter(release[GUIDE]).files()
    except ValueError as error:
        problems.append(f"cannot convert {GUIDE}: {error}")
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
    parser.add_argument("zip", nargs="?", type=Path, help="ASAM's OpenXOntology 1.0.0 Concept release zip")
    parser.add_argument("--check", action="store_true", help="rebuild from the committed release files and compare")
    args = parser.parse_args()
    if args.check == (args.zip is not None):
        parser.error("pass ZIP, or --check alone")
    if args.check:
        return check(from_tree())
    release = from_zip(args.zip)
    try:
        files = {**release, SUMS: sha256sums(), **GuideConverter(release[GUIDE]).files()}
    except ValueError as error:
        sys.exit(f"cannot convert {GUIDE}: {error}")
    write(files)
    return 0


if __name__ == "__main__":
    sys.exit(main())
