# cn-academic-paper-writer

A reusable Agent Skill for researching and writing Chinese ideological-political (思政课) and general social-science university course papers, with verified bilingual sources, zero fabricated citations, and layout-ready formatting paired with [`cn-academic-paper-layout`](../cn-academic-paper-layout).

## Features

- **5-Step Collaborative Workflow**: Topic exploration -> Bilingual source retrieval -> Secondary verification gate -> Detailed outline & word budget -> Full academic drafting
- **Strict Anti-Fabrication Gate**: Cross-checks authors, venues, dates, quotes, and statistics before writing; forbids invented citations, page ranges, or cross-source attribution bleed
- **Bilingual Grounding**: Combines official Chinese policy documents, international organization files, authoritative news, CSSCI journals, and international peer-reviewed literature
- **Layout-Ready Output**: Automatically produces Title, Subtitle, `摘要：`, `关键词：`, `一、`/`（一）` headings, fullwidth Chinese quotes (`“”‘’`), sequential `[1]`..`[N]` citations, and split GB/T 7714 references ready for `cn-academic-paper-layout`
- **Clear Scope Boundary**: Designed for ideological-political and general social-science coursework; explicitly excludes specialized archival historiography papers requiring primary manuscripts and footnote citations

## Installation

Copy this folder into your global skills directory (or import `SKILL.md` into your Agent Skills Manager):

```bash
~/.agents/skills/cn-academic-paper-writer/
```

## Pairing Workflow

1. **Research & Draft (`cn-academic-paper-writer`)**: Explore topics, verify bilingual sources, approve the outline, and generate the complete Markdown paper.
2. **Typeset (`cn-academic-paper-layout`)**: Convert to `.docx` and run `format_paper.py` for publication-grade typography and citation auditing.
