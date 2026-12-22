# ASAM OpenXOntology 1.0.0 Concept — Release deliverables

This directory holds the complete ASAM OpenXOntology 1.0.0 release. ASAM gives its status as
**Concept**. `scripts/import_openxontology_release.py` writes every file in it except this file
and [INDEX.md](INDEX.md). CI runs the importer with `--check`. The check fails when a release
file does not have the SHA-256 that the importer pins, when a chapter or figure differs from
what the importer writes, and when the directory holds a file that the importer does not write.

**These files are not original works of this project.** ASAM e.V. holds the copyright. This
repository redistributes them under the unrestricted distribution clause in the user guide's
[disclaimer](00-preamble.md). The ontology states the same clause in its `owl:versionInfo`. See
the repository [LICENSE](../../LICENSE).

## Provenance

| Field | Value |
|---|---|
| Standard | ASAM OpenXOntology |
| Version | **1.0.0 Concept**. The documents give the build as 1.0.0-PR1-43-g0248cfe and are dated 2022-01-24 |
| Status | Concept, as ASAM's [overview page](https://www.asam.net/standards/asam-openxontology/) states |
| Source | <https://www.asam.net/standards/asam-openxontology/> |
| Download | [`ASAM_OpenXONTOLOGY_BS_V1-0-0-PR1-43-g0248cfe.zip`](https://www.asam.net/index.php?eID=dumpFile&t=f&f=4785&token=106e62b3b590faca17d62e5e3d528d273aac4988), 17,988,710 bytes |
| Zip SHA-256 | `092386ed87059b41cccf060cc0dec5fd72a7fd83797b8fc685d1b2be8d776625` |
| Retrieved | 2026-12-22 |
| SHA-256 | [`SHA256SUMS`](SHA256SUMS) lists the hash of each of the 5 release files |

## Where ASAM publishes the release

ASAM's overview page links the zip directly, without a download form. Two downloads on
2026-12-22 had the same SHA-256, and every entry in the zip carries a time from 2022-01-24. The
repository stores the five files in the zip, not the zip itself.

The overview page lists the ontology, the reference documentation, the minimum working product
(MWP) examples and the user guide. The zip holds no separate example files. The user guide
describes the MWP in §10.2, "Sample data journey in ASAM OpenX".

## Files

| Path | Content |
|---|---|
| `ontology/OpenXOntology.ttl` | The ontology, OWL 2 in Turtle: 346 classes, 96 object properties, 2 datatype properties and 17 SWRL rules |
| `documentation/html/ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.html` | The user guide, part 1 of 2, as ASAM published it, stored in Git LFS |
| `documentation/html/ASAM_OpenXONTOLOGY_ModelReference_BS_2_of_2_V1-0-0-PR1-43-g0248cfe.html` | The model reference, part 2 of 2, stored in Git LFS |
| `documentation/pdf/ASAM_OpenXONTOLOGY_UserGuide_BS_1_of_2_V1-0-0-PR1-43-g0248cfe.pdf` | The user guide as PDF, stored in Git LFS |
| `documentation/pdf/ASAM_OpenXONTOLOGY_ModelReference_BS_2_of_2_V1-0-0-PR1-43-g0248cfe.pdf` | The model reference as PDF, stored in Git LFS |
| `SHA256SUMS` | The SHA-256 hash of each file above |
| `00-preamble.md` to `15-appendix-d-list-of-tables.md` | The user guide, one file per chapter |
| `figures/` | The user guide's 376 images. `figure-001` to `figure-020` are Figures 1 to 20: 17 PNG, 2 SVG and 1 GIF. `image-001.png` to `image-356.png` are the images without a title, in the order of the text |

The first five rows hold ASAM's files byte for byte, with ASAM's LF line endings.
`.gitattributes` stops Git from converting them. The importer converts the user guide HTML into
the chapters. It decodes the figures from the data URIs that the HTML embeds.

The user guide holds the model reference as Appendix A. The model reference HTML has the same
headings, tables and text as Appendix A, without the section numbers A.1 to A.2.2, and the same
345 diagrams, byte for byte. The importer converts only the user guide, so the chapters hold the
model reference once, in `12-appendix-a-asam-openxontology-model-reference.md`.

The four documentation files are 31 MB. The HTML files embed their images as data URIs, and the
PDFs render the same two documents. Git LFS stores them, so that a clone does not download them
from the Git history. A clone without Git LFS gets pointer files in their place, and `--check`
stops with "is a Git LFS pointer". Run `git lfs pull` to get the files.

## Checking your own download

1. Download the zip from the link in the provenance table. Its SHA-256 is the one in the table.
2. Unzip it.
3. In `ASAM_OpenXONTOLOGY_BS_V1-0-0-PR1-43-g0248cfe/`, run `sha256sum -c` with the path to this
   directory's `SHA256SUMS`.

All 5 lines print `OK`. The importer pins the same five hashes. A commit that changes a release
file and its line in `SHA256SUMS` therefore still fails `--check`, unless it changes the
importer too.

## How the chapters differ from the HTML

The chapters hold the content of the HTML. They leave out the title block, the table of contents
and the footer. [INDEX.md](INDEX.md) lists the chapters instead. The importer reuses the
conversion of the OpenLABEL importer, which
[asam-openlabel/DELIVERABLES.md](../asam-openlabel/DELIVERABLES.md#how-the-chapters-differ-from-the-html)
describes, and adds the blocks that the OpenLABEL HTML does not have:

| In the HTML | In the chapters |
|---|---|
| A numbered list | A Markdown numbered list |
| A list numbered a, b, c | A list numbered 1, 2, 3, because Markdown has no lettered lists |
| A paragraph, list, code listing, note, table or figure inside a list item | The same block, indented under the item |
| An example block | A quote that starts with the example's title in bold |
| A code listing without line numbers | A fenced code block, tagged with the listing's language if the HTML names one, under the listing's title in italics |
| An image without a title | `![alt](figures/image-NNN.png)` |
| A page break | Nothing |

## Updating

1. Download the zip and keep it outside the repository.
2. Import it, then check the result:

   ```bash
   python scripts/import_openxontology_release.py ASAM_OpenXONTOLOGY_BS_V1-0-0-PR1-43-g0248cfe.zip
   python scripts/import_openxontology_release.py --check
   ```

3. Update the provenance table.

The importer needs `beautifulsoup4`. CI runs it with version 4.15.0 on Python 3.12. Write mode
deletes every file in this directory that it does not write, except this file and `INDEX.md`.

The importer stops in three cases. The zip holds other files than the 1.0.0 Concept release, or
holds a file twice. A release file has another SHA-256 than the one the importer pins. The HTML
holds a structure that the importer has no conversion for. A new release therefore starts with a
review of the script.

## Errata in the release

The import keeps ASAM's text as published, errors included. For example, 78 of the 429 tables
that describe a class or a property have a row that puts the `EXAMPLES:` text in the Element
column and the `USAGE:` text in the Description column.
