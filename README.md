# cn-academic-paper-skills

A paired collection of reusable Agent Skills covering the complete Chinese academic course-paper workflow—from bilingual source research and anti-fabrication drafting to publication-grade `.docx` OpenXML typesetting.

## Skills Included

| Skill | Stage | Purpose |
| :--- | :--- | :--- |
| [`cn-academic-paper-writer`](./cn-academic-paper-writer) | **1. Research & Draft** | 5-step topic exploration, bilingual source retrieval, secondary verification gate, outline & word budget, and GB/T 7714 full paper drafting. |
| [`cn-academic-paper-layout`](./cn-academic-paper-layout) | **2. Typeset** | Publication-grade `.docx` OpenXML formatter (`宋体` + `Times New Roman`, fullwidth `“”‘’`, superscript `[n]`, citation consistency audit, split hanging-indent references, and lossless appendix photos). |

## Pairing Workflow

1. **Research & Draft (`cn-academic-paper-writer`)**: Explore topics, verify bilingual sources, approve the outline, and generate the complete Markdown paper with sequential `[1]–[N]` citations and GB/T 7714 references.
2. **Typeset (`cn-academic-paper-layout`)**: Convert to `.docx` and run `cn-academic-paper-layout/scripts/format_paper.py` for publication-grade typography, fullwidth Chinese quotation marks, citation auditing, and lossless appendix image layout.

## Repository Structure

```text
cn-academic-paper-skills/
├── README.md
├── cn-academic-paper-writer/
│   ├── SKILL.md
│   └── README.md
└── cn-academic-paper-layout/
    ├── SKILL.md
    ├── README.md
    └── scripts/
        └── format_paper.py
```

## Installation

Install either skill individually (or both) by copying the desired skill folder into your agent's global skills directory (`~/.agents/skills/`):

```bash
# Install layout skill
cp -r cn-academic-paper-layout ~/.agents/skills/

# Install writer skill (optional, or import SKILL.md into Gemini / another agent)
cp -r cn-academic-paper-writer ~/.agents/skills/
```
