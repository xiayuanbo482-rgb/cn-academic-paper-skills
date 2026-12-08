---
name: cn-academic-paper-writer
description: Research and write Chinese ideological-political (思政课) and general social-science or university elective course papers (课程论文、研习论文、期末论文) with verified bilingual sources, zero fabricated citations, and GB/T 7714 formatting ready for cn-academic-paper-layout. Use whenever the user asks to write, plan, or research a Chinese course essay on topics such as Chinese modernization, public policy, global governance, social issues, or general humanities/social-science themes. Do NOT use for specialized archival historiography papers that require primary historical manuscripts and footnote-style historical citations.
allowed-tools: google
---

# cn-academic-paper-writer

A disciplined, step-by-step research and writing workflow for Chinese ideological-political and general social-science university papers, prioritizing strict source authenticity, bilingual academic grounding, and seamless handoff to `cn-academic-paper-layout`.

## When to Use

- The user asks to write or plan a Chinese ideological-political course paper (e.g., 中国式现代化, 习概, 毛概, 思政研习论文).
- The user asks for a general Chinese social-science, public-policy, international-affairs, or university general-education course paper (课程论文, 期末论文).
- The user emphasizes authentic, verifiable sources, zero hallucinated references, and standard academic formatting.

Do NOT use this skill for specialized history-major archival papers that depend on primary historical manuscripts, gazetteers, or footnote-based historiographical conventions (`《历史研究》` style).

## Workflow Steps

Follow this five-step collaborative sequence by default. Pause for user confirmation after Steps 1, 2, and 4 unless the user explicitly asks to complete the entire paper in one pass.

### Step 1: Topic Exploration (选题探讨)

1. Read the course prompt, word-count requirement, and any user context (university, local region, current events, or major).
2. Propose 3 to 4 distinct, well-scoped candidate topics that balance theoretical relevance, current policy or real-world cases, and verifiable source availability.
3. For each candidate, state the proposed title, course-module alignment, core analytical angle, and key advantage. Wait for the user to select or refine a topic.

### Step 2: Bilingual Source Retrieval (中外资料与文献调研)

1. Use `google:search` to gather real, verifiable materials across four tiers:
   - Official policy documents and international organization files (e.g., central government reports, ministry releases, UN/UNESCO portals).
   - Authoritative Chinese and international news reports (e.g., Xinhua, People's Daily, Qiushi, official agency releases).
   - Verified Chinese core academic journal articles (CSSCI) and scholarly monographs.
   - Verified English peer-reviewed journal articles and academic books for international dialogue.
2. Record exact titles, authors, publication venues, years, issue numbers, exact statistics, verbatim quotes, and clickable URLs.
3. Organize the research into a structured briefing (or Markdown notes) grouped by source tier, plus a concise timeline or data table if helpful.

### Step 3: Secondary Source Verification Gate (真实性二次核验)

Before drafting any outline or prose, audit every collected source to prevent fabrication and misattribution:

1. Cross-check key journal articles, books, and statistics via targeted search queries to confirm author names, publication years, and venues exist verbatim.
2. Verify strict 1-to-1 attribution: never attribute a fact or number from Source B to Source A. Remove or correct any detail whose exact origin cannot be confirmed.
3. Never invent page numbers, DOIs, journal issue numbers, quotes, or statistics. If a page range is not explicitly verified in retrieved output, omit the page range rather than guessing.

### Step 4: Detailed Outline and Word Budget (详细提纲与字数分配)

1. Design a 2-level or 3-level academic outline with explicit word-count targets per section so the final body comfortably exceeds the user's minimum word count (e.g., target 5,000+ characters for a 4,000-character requirement).
2. Map verified sources to each section so every argument rests on concrete evidence and engages both domestic and international perspectives.
3. Present the outline and wait for user approval or adjustments.

### Step 5: Full Paper Drafting and Layout-Ready Audit (正文写作与排版自查)

Draft the complete paper in formal, cohesive Chinese academic prose (avoid bullet-point lists in body paragraphs) and ensure seamless compatibility with `cn-academic-paper-layout`:

1. **Required Structure**: Include 主标题, optional 副标题 (prefixed with Chinese double-dash 破折号), `摘要：`, `关键词：`, numbered body sections (`一、`, `（一）`, and `1.` or `（1）` if needed), `结语`, and `参考文献`. Omit English Abstract unless requested.
2. **Quotation Marks**: Use fullwidth Chinese quotation marks (`“”`, `‘’`) consistently throughout Chinese prose.
3. **Sequential Citations**: Use bracketed sequential numbers (`[1]`, `[2][3]`) in strict order of first appearance in the body text.
4. **GB/T 7714 References**: Place each reference on its own line (`[1]` to `[N]`) in standard GB/T 7714 format, never merging two works into a single entry.
5. **Final Consistency Audit**: Before delivering, verify that:
   - First-appearance order of `[1]` through `[N]` in the text is strictly sequential with no gaps.
   - Every in-text citation exists in `参考文献`, and every reference entry is cited in the text.
   - Zero draft notes, placeholder tokens, or unverified claims remain.

## Gotchas

- **Zero Fabrication Rule**: Under no circumstances fabricate a journal article, book, author, statistic, or direct quote. If a needed fact is missing, run another search or omit the claim.
- **No Attribution Bleed**: When synthesizing multiple search snippets, keep each statistic tied to the exact source that stated it.
- **No Bullet-Dumping in Prose**: Course papers should read like cohesive academic essays with topic sentences, evidence, and analytical transitions, not slide decks.
- **Keep History Archival Work Separate**: Do not force footnote-based archival historiography conventions into this workflow; stay within GB/T 7714 sequential endnotes suited for general Chinese social-science and ideological-political courses.
