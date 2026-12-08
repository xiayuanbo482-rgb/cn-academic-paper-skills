---
name: cn-academic-paper-layout
description: >-
  Format Chinese academic papers (.docx) with 宋体 (Chinese) and Times New Roman
  (English/numbers), standard heading and body sizes, fullwidth 宋体 quotation
  marks, superscript sequential citations, split hanging-indent GB/T 7714
  references, and lossless appendix photo layout. Use when the user asks to
  format or typeset a Chinese academic paper or course essay using their saved
  layout standard; do NOT enforce if the user asks for free-form styling or a
  different template.
---

# Chinese Academic Paper Layout (`cn-academic-paper-layout`)

Standardized OpenXML (`.docx`) formatting workflow for Chinese humanities and social-science papers.

> [!IMPORTANT]
> **Content Integrity First**: Never rewrite or alter the user's body text wording unless explicitly requested. Only apply formatting, citation superscripting, quote width normalization, reference splitting, and structural layout.

---

## 1. Page Setup & Footer

- **Paper Size**: A4 (`w="11906"`, `h="16838"` twips)
- **Margins**: Top / Bottom `2.54 cm` (`1440` twips); Left / Right `3.0 cm` (`1701` twips)
- **Header**: None by default (add only if user requests)
- **Footer**: Centered page number (`PAGE` field), 五号 (`10.5pt`, `sz="21"`), Times New Roman

---

## 2. Fonts & Quotation Marks

- **Default Font Pair**:
  - East Asian (`w:eastAsia`): `宋体`
  - ASCII / Latin / Digits (`w:ascii`, `w:hAnsi`, `w:cs`): `Times New Roman`
- **Quotation Marks (`“”‘’`)**:
  - **Chinese paragraphs** (including English terms/phrases quoted inside Chinese sentences, per GB/T 15834): Force **fullwidth 宋体** by isolating `“`, `”`, `‘`, `’` into dedicated `<w:r>` runs with `w:ascii="宋体"`, `w:hAnsi="宋体"`, `w:eastAsia="宋体"`, `w:cs="宋体"`, and `w:hint="eastAsia"`. If straight quotes (`"`, `'`) appear in Chinese prose (excluding URLs/code), convert them to paired fullwidth `“”` / `‘’`.
  - **Pure English paragraphs / English reference entries**: Retain Times New Roman quotation marks.

---

## 3. Hierarchy & Paragraph Formatting

| Element | Font Size | Style & Alignment | Spacing & Indentation |
| :--- | :--- | :--- | :--- |
| **主标题** (Title) | 小二号 `18pt` (`sz=36`) | Bold, Centered | Before `0pt`, After `6pt`, Line `1.25x` (`300`), `keepNext` |
| **副标题** (`——……`) | 小三号 `15pt` (`sz=30`) | Bold, Centered | Before `0pt`, After `18pt`, Line `1.25x` (`300`), `keepNext` |
| **作者/学院/学号** *(if present)* | 五号 `10.5pt` (`sz=21`) | Regular, Centered | Before `0pt`, After `12pt`, Line `1.25x` (`300`) |
| **摘要 / 关键词** | 小四号 `12pt` (`sz=24`) | `摘要：` / `关键词：` Bold, Justified | First-line `2 chars`, Line `1.5x` (`360`), After `6pt` / `12pt` |
| **英文摘要** *(only if present)* | 小四号 `12pt` (`sz=24`) | `Abstract:` / `Keywords:` Bold, Justified | Line `1.5x` (`360`), After `6pt` / `12pt` |
| **一级标题** (`一、…`, `附录`, `参考文献`) | 四号 `14pt` (`sz=28`) | Bold, Left-aligned | Before `12pt` (`240`), After `6pt` (`120`), Line `1.5x`, `keepNext` |
| **二级标题** (`（一）…`) | 小四号 `12pt` (`sz=24`) | Bold, Left-aligned | Before `6pt` (`120`), After `3pt` (`60`), Line `1.5x`, `keepNext` |
| **三级标题** (`1. …` / `（1）…`) | 小四号 `12pt` (`sz=24`) | Regular, Left-aligned | First-line `2 chars`, Before `3pt`, After `0pt`, Line `1.5x`, `keepNext` |
| **正文** (Body) | 小四号 `12pt` (`sz=24`) | Regular, Justified (`both`) | First-line `2 chars` (`firstLineChars="200"`), Line `1.5x` (`360`), After `0pt` |
| **参考文献条目** (`[1]`–`[N]`) | 五号 `10.5pt` (`sz=21`) | Regular, Left-aligned (prevents URL stretching) | Split into individual paragraphs; Hanging indent `2 chars` (`420` twips), Line `1.25x` (`300`), After `3pt` (`60`) |
| **图注** (Captions) | 五号 `10.5pt` (`sz=21`) | Regular, Centered | `附图 N  <说明>`, Before `0pt`, After `9pt` (`180`), Line `1.25x` (`300`) |

---

## 4. Citations & Verification

- **Superscript**: Convert all in-text sequential citation markers (`[1]`, `[2][3]`, etc.) in body paragraphs to superscript (`<w:vertAlign w:val="superscript"/>`).
- **Consistency Audit**: After formatting, run a verification pass checking:
  1. First-appearance order of `[1]`..`[N]` in body text is strictly sequential.
  2. Every in-text `[n]` exists in the `参考文献` list, and no reference entry is orphaned/unused.
  3. Report any discrepancies to the user without silently altering text.

---

## 5. Appendix & Lossless Image Embedding

When the user provides photos/figures for an appendix:
1. Place the `附录` section **immediately before `参考文献`**, with a page break before `附录` and a page break before `参考文献`.
2. Embed original image files into `word/media/` using `zipfile.ZIP_STORED` **byte-for-byte without compression or re-encoding**.
3. Scale display dimensions (`wp:extent` / `a:ext` in EMUs, `1 cm = 360,000 EMUs`) proportionally to fit A4 printable area (`max width ~13.5 cm`, `max height ~19.5 cm` for tall portraits).
4. Center the image paragraph with `keepNext` so it stays on the same page as its `附图 N` caption.

---

## 6. Reference Script

Use the bundled Python OpenXML script [`scripts/format_paper.py`](scripts/format_paper.py) as the base implementation when processing `.docx` files (or exporting from Google Docs / Markdown into `.docx`), adapting only the input/output paths and optional appendix image list.
