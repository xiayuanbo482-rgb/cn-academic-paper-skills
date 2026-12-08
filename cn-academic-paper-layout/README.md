# cn-academic-paper-layout

A reusable Antigravity / Agent Skill for formatting Chinese academic papers (`.docx`) with publication-grade OpenXML typography, paired with [`cn-academic-paper-writer`](../cn-academic-paper-writer).

## Features

- **Fonts**: `宋体` (East Asian) + `Times New Roman` (ASCII / Latin / digits)
- **Fullwidth Chinese Quotation Marks**: Explicitly locks `“”‘’` to fullwidth `宋体` (`hint="eastAsia"`) in Chinese prose (including embedded English terms per GB/T 15834)
- **Standard Hierarchy**:
  - Title: `18pt` (小二号) bold, centered
  - Subtitle: `15pt` (小三号) bold, centered
  - H1 / `附录` / `参考文献`: `14pt` (四号) bold, left-aligned
  - H2: `12pt` (小四号) bold, left-aligned
  - H3 / Body / Abstract / Keywords: `12pt` (小四号), 1.5x line spacing, 2-char first-line indent
  - References: `10.5pt` (五号), split into individual hanging-indent entries, left-aligned
- **Citations & Audit**: Converts in-text `[n]` markers to superscript and verifies `[1]–[N]` sequential correspondence against the reference list
- **Lossless Appendix Photos**: Embeds original image bytes (`ZIP_STORED`) before `参考文献` with proportional A4 scaling and centered `附图 N` captions

## Installation

Copy this folder into your global skills directory:

```bash
~/.agents/skills/cn-academic-paper-layout/
```

## Usage

```bash
python3 scripts/format_paper.py input.docx output.docx
```

With optional appendix images (`images.json`):

```bash
python3 scripts/format_paper.py input.docx output.docx --images-json images.json
```

## Pairing Workflow

1. **Research & Draft (`cn-academic-paper-writer`)**: Explore topics, verify bilingual sources, approve the outline, and generate the complete Markdown paper.
2. **Typeset (`cn-academic-paper-layout`)**: Convert to `.docx` and run `format_paper.py` for publication-grade typography and citation auditing.
