# ASAM OpenLABEL® v1.0.0 — Release deliverables

This directory holds the complete ASAM OpenLABEL 1.0.0 release.
`scripts/import_openlabel_release.py` writes every file in it except this file and
[INDEX.md](INDEX.md). CI runs the importer with `--check`. The check fails when a release file
does not match [`SHA256SUMS`](SHA256SUMS), when the slides are not ASAM's public copy, when a
chapter or figure differs from what the importer writes, and when the directory holds a file
that the importer does not write.

**These files are not original works of this project.** ASAM e.V. holds the copyright. This
repository redistributes them under the unrestricted distribution clause in the specification's
[disclaimer](00-preamble.md). See the repository [LICENSE](../../LICENSE).

## Provenance

| Field | Value |
|---|---|
| Standard | ASAM OpenLABEL® |
| Version | **1.0.0**. `README.txt` is dated 2021-11-09, the specification 2021-11-12 |
| Source | <https://www.asam.net/standards/detail/openlabel/> |
| Retrieved | 2026-12-04 |
| SHA-256 | [`SHA256SUMS`](SHA256SUMS) lists the hash of each of the 15 release files |

## Where ASAM publishes the release

The standard's page offers the release in two ways:

- A zip with all 15 files, through a download form. Members log in to download it. Anyone
  else leaves their details, and ASAM sends the zip by email. `scripts/download_asam_specs.py`
  cannot fill in the form.
- Direct links to two of the files, the
  [specification HTML](https://www.asam.net/index.php?eID=dumpFile&t=f&f=4566&token=9d976f840af04adee33b9f85aa3c22f2de4968dd)
  and the
  [release slides](https://www.asam.net/index.php?eID=dumpFile&t=f&f=4565&token=0bcf0a6ad0095c714068bedd815562aa5a173350).
  The ontology, the schema, the examples and `README.txt` come only in the zip.

The repository does not store the zip, for two reasons:

- ASAM builds the zip for each download, and each entry carries the download time. Two
  downloads of the same release have different hashes.
- The slides in the zip carry a stamp on every page with the name of the person who
  downloaded them and the name of their company. The repository holds the public copy from the
  direct link instead, and the importer refuses any other copy of the slides.

The specification HTML has the same bytes in the zip, at the direct link, and at
<https://www.asam.net/fileadmin/Standards/OpenLABEL/ASAM_OpenLABEL_BS_V1-0-0.html>.

## Files

| Path | Content |
|---|---|
| `README.txt` | ASAM's list of the deliverables |
| `specification/ASAM_OpenLABEL_BS_V1-0-0.html` | The specification as ASAM published it, stored in Git LFS |
| `ontologies/openlabel_ontology_scenario_tags.ttl` | The scenario tagging ontology: 243 classes, 33 properties |
| `schema/openlabel_json_schema.json` | The annotation schema, JSON Schema draft-07 with 46 definitions |
| `examples/` | 10 annotation examples, each valid against the schema |
| `release_presentation/Release_Presentation_ASAM_OpenLABEL_V1-0-0.pdf` | The release slides, ASAM's public copy |
| `SHA256SUMS` | The SHA-256 hash of each file above |
| `00-preamble.md` to `12-bibliography.md` | The specification, one file per chapter |
| `figures/` | The specification's 120 figures, 106 SVG and 14 PNG. `figure-075.svg` is Figure 75 |

The first six rows hold ASAM's files byte for byte. `README.txt`, the ontology and the schema
keep ASAM's CRLF line endings, and `.gitattributes` stops Git from converting them. The
importer converts the specification HTML into the chapters. It decodes the figures from the
data URIs that the HTML embeds.

The HTML is 13 MB, and 92% of that is the figures. Compressed, it is still 7 MB, which every
clone would download if Git stored it. Git LFS stores it instead. A clone without Git LFS gets
a pointer file in its place, and `--check` stops with "is a Git LFS pointer". Run
`git lfs pull` to get the file.

## Checking your own download

To check the committed release files against a zip that you downloaded yourself:

1. Unzip your download into an empty directory.
2. Replace `release_presentation/Release_Presentation_ASAM_OpenLABEL_V1-0-0.pdf` with the
   slides from the direct link.
3. In that directory, run `sha256sum -c` with the path to this directory's `SHA256SUMS`.

All 15 lines print `OK`. If you skip step 2, the slides line prints `FAILED`, because the
zip's copy carries the stamp.

`sha256sum -c` and `--check` prove that the files match `SHA256SUMS`. They do not prove that
`SHA256SUMS` holds ASAM's hashes. A commit that changes a release file and its line in
`SHA256SUMS` passes both. The slides are the exception, because the importer pins the hash of
the public copy. Check every change to `SHA256SUMS` against your own download.

## How the chapters differ from the HTML

The chapters hold the content of the HTML. They leave out the title block and the table of
contents above it, and the footer below it. [INDEX.md](INDEX.md) lists the chapters instead.
The importer changes only what Markdown writes another way:

| In the HTML | In the chapters |
|---|---|
| A link to an id in the same chapter | `[text](#id)` |
| A link to an id in another chapter | `[text](07-multi-sensor-data-labeling.md#id)` |
| A link inside inline code | A link whose text is the code, such as ``[`https://…`](https://…)`` |
| Math, written `\(…\)` | GitHub math, written `` $`…`$ `` |
| A table without a header row | The same table under an empty header row, because a Markdown table needs one |
| A table caption | The caption in italics above the table |
| A line break | A backslash at the end of the line, or `<br>` in a table cell |
| Two paragraphs in one table cell | One cell with `<br>` between the paragraphs |
| Underlined text | `<ins>…</ins>` |
| The one blue phrase, "blue boxes" in §6.4 | The phrase without its color |
| A definition list | The term in bold, a line break, and the definition |
| A note or another admonition | A quote that starts with the label, such as `> **NOTE**:` |
| A code listing with line numbers | A fenced code block without line numbers, tagged with the listing's language |
| A figure | `![alt](figures/figure-NNN.svg)` and the figure title in italics |

Each element that a link points to gets an `<a id="…"></a>` anchor.

The HTML gives 77 ids to more than one element. A browser follows a link to such an id to the
first of those elements. The chapters do the same, because the importer anchors only the first.
For example, the link "Figure 79" in the list of figures opens Figure 39. Both figures have the
title "Diagram of the bbox class".

## Updating

1. Download the zip through the form, and the slides from the direct link. Keep both outside
   the repository.
2. Import them, then check the result:

   ```bash
   python scripts/import_openlabel_release.py OpenLabel.zip Release_Presentation_ASAM_OpenLABEL_V1-0-0.pdf
   python scripts/import_openlabel_release.py --check
   ```

3. Update the provenance table.

The importer needs `beautifulsoup4`. CI runs it with version 4.15.0 on Python 3.12. Write mode
deletes every file in this directory that it does not write, except this file and `INDEX.md`.

The importer stops in three cases. The zip holds other files than the 1.0.0 release, or holds
a file twice. The slides are not the public 1.0.0 copy. The HTML holds a structure that the
importer has no conversion for. A new release therefore starts with a review of the script.

## Errata in the release

The import keeps ASAM's text as published, errors included. Requests 11 to 15 in the
[ASAM change-request register](../../pipeline/asam-change-requests.md) list the errors in the
release itself.
