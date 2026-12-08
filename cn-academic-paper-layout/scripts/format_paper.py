#!/usr/bin/env python3
"""Reusable OpenXML (.docx) formatter for Chinese academic papers.

Enforces:
- 宋体 (East Asian) + Times New Roman (ASCII/Latin/digits)
- Fullwidth 宋体 quotation marks (“”‘’) in Chinese prose
- Standard heading/body/abstract/reference sizes and spacing
- Superscript in-text citations [n] and citation-vs-reference audit
- Optional lossless appendix image embedding before 参考文献
"""

import argparse
import copy
import json
import os
import re
import zipfile
import xml.etree.ElementTree as ET

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
WP_NS = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC_NS = "http://schemas.openxmlformats.org/drawingml/2006/picture"
XML_NS = "http://www.w3.org/XML/1998/namespace"
REL_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"

for prefix, uri in [
    ("w", W_NS),
    ("r", R_NS),
    ("wp", WP_NS),
    ("a", A_NS),
    ("pic", PIC_NS),
]:
    ET.register_namespace(prefix, uri)


def w(tag):
    return f"{{{W_NS}}}{tag}"


def has_cjk(text):
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def normalize_straight_quotes_in_chinese(text):
    """Convert straight quotes to paired fullwidth curly quotes in Chinese prose, skipping URLs."""
    if not has_cjk(text) or ('"' not in text and "'" not in text):
        return text
    # Split out URLs so we never touch them
    tokens = re.split(r"(https?://\S+)", text)
    out = []
    dbl_open = True
    sgl_open = True
    for tok in tokens:
        if tok.startswith(("http://", "https://")):
            out.append(tok)
            continue
        chars = []
        for ch in tok:
            if ch == '"':
                chars.append("“" if dbl_open else "”")
                dbl_open = not dbl_open
            elif ch == "'":
                chars.append("‘" if sgl_open else "’")
                sgl_open = not sgl_open
            else:
                chars.append(ch)
        out.append("".join(chars))
    return "".join(out)


def make_rPr(sz_half_pt, bold=False, superscript=False, fullwidth_quote=False):
    rPr = ET.Element(w("rPr"))
    rFonts = ET.SubElement(rPr, w("rFonts"))
    if fullwidth_quote:
        rFonts.set(w("ascii"), "宋体")
        rFonts.set(w("hAnsi"), "宋体")
        rFonts.set(w("eastAsia"), "宋体")
        rFonts.set(w("cs"), "宋体")
        rFonts.set(w("hint"), "eastAsia")
    else:
        rFonts.set(w("ascii"), "Times New Roman")
        rFonts.set(w("hAnsi"), "Times New Roman")
        rFonts.set(w("eastAsia"), "宋体")
        rFonts.set(w("cs"), "Times New Roman")
    if bold:
        ET.SubElement(rPr, w("b"))
        ET.SubElement(rPr, w("bCs"))
    sz = ET.SubElement(rPr, w("sz"))
    sz.set(w("val"), str(sz_half_pt))
    szCs = ET.SubElement(rPr, w("szCs"))
    szCs.set(w("val"), str(sz_half_pt))
    if superscript:
        va = ET.SubElement(rPr, w("vertAlign"))
        va.set(w("val"), "superscript")
    return rPr


def add_run(p, text, sz_half_pt, bold=False, superscript=False, chinese_quotes=True):
    """Add text to paragraph, isolating Chinese curly quotes into fullwidth 宋体 runs."""
    if chinese_quotes and any(q in text for q in ("“", "”", "‘", "’")):
        parts = re.split(r"([“”‘’])", text)
    else:
        parts = [text]
    for part in parts:
        if not part:
            continue
        is_q = chinese_quotes and part in ("“", "”", "‘", "’")
        r = ET.SubElement(p, w("r"))
        r.append(make_rPr(sz_half_pt, bold=bold, superscript=superscript, fullwidth_quote=is_q))
        t = ET.SubElement(r, w("t"))
        if part.startswith(" ") or part.endswith(" "):
            t.set(f"{{{XML_NS}}}space", "preserve")
        t.text = part


def add_body_runs_with_citations(p, text, sz_half_pt=24, chinese_quotes=True):
    parts = re.split(r"(\[\d+\])", text)
    for part in parts:
        if not part:
            continue
        is_cit = bool(re.fullmatch(r"\[\d+\]", part))
        add_run(p, part, sz_half_pt, bold=False, superscript=is_cit, chinese_quotes=chinese_quotes)


def make_pPr(
    style_id=None,
    jc=None,
    before=None,
    after=None,
    line="360",
    line_rule="auto",
    first_line_chars=None,
    hanging=None,
    keep_next=False,
):
    pPr = ET.Element(w("pPr"))
    if style_id:
        pStyle = ET.SubElement(pPr, w("pStyle"))
        pStyle.set(w("val"), style_id)
    if keep_next:
        ET.SubElement(pPr, w("keepNext"))
    if before is not None or after is not None or line is not None:
        spacing = ET.SubElement(pPr, w("spacing"))
        if before is not None:
            spacing.set(w("before"), str(before))
        if after is not None:
            spacing.set(w("after"), str(after))
        if line is not None:
            spacing.set(w("line"), str(line))
            spacing.set(w("lineRule"), line_rule)
    if first_line_chars is not None or hanging is not None:
        ind = ET.SubElement(pPr, w("ind"))
        if first_line_chars is not None:
            ind.set(w("firstLineChars"), str(first_line_chars))
            ind.set(w("firstLine"), str(first_line_chars * 24 // 10))
        if hanging is not None:
            ind.set(w("left"), str(hanging))
            ind.set(w("hanging"), str(hanging))
    if jc:
        jc_el = ET.SubElement(pPr, w("jc"))
        jc_el.set(w("val"), jc)
    return pPr


def build_styles_xml():
    styles = ET.Element(w("styles"))
    docDefaults = ET.SubElement(styles, w("docDefaults"))
    rPrDefault = ET.SubElement(docDefaults, w("rPrDefault"))
    rPrDefault.append(make_rPr(24))
    pPrDefault = ET.SubElement(docDefaults, w("pPrDefault"))
    pPr_def = ET.SubElement(pPrDefault, w("pPr"))
    sp = ET.SubElement(pPr_def, w("spacing"))
    sp.set(w("after"), "0")
    sp.set(w("line"), "360")
    sp.set(w("lineRule"), "auto")

    def add_style(style_id, name, sz, bold=False, jc="both", outline_lvl=None):
        st = ET.SubElement(styles, w("style"))
        st.set(w("type"), "paragraph")
        st.set(w("styleId"), style_id)
        if style_id == "Normal":
            st.set(w("default"), "1")
        n = ET.SubElement(st, w("name"))
        n.set(w("val"), name)
        if style_id != "Normal":
            basedOn = ET.SubElement(st, w("basedOn"))
            basedOn.set(w("val"), "Normal")
        pPr = ET.SubElement(st, w("pPr"))
        jc_el = ET.SubElement(pPr, w("jc"))
        jc_el.set(w("val"), jc)
        if outline_lvl is not None:
            ol = ET.SubElement(pPr, w("outlineLvl"))
            ol.set(w("val"), str(outline_lvl))
        st.append(make_rPr(sz, bold=bold))

    add_style("Normal", "Normal", 24, bold=False, jc="both")
    add_style("Title", "Title", 36, bold=True, jc="center")
    add_style("Subtitle", "Subtitle", 30, bold=True, jc="center")
    add_style("Heading1", "heading 1", 28, bold=True, jc="left", outline_lvl=0)
    add_style("Heading2", "heading 2", 24, bold=True, jc="left", outline_lvl=1)
    add_style("Heading3", "heading 3", 24, bold=False, jc="left", outline_lvl=2)
    return ET.tostring(styles, encoding="utf-8", xml_declaration=True)


def build_footer_xml():
    ftr = ET.Element(w("ftr"))
    p = ET.SubElement(ftr, w("p"))
    p.append(make_pPr(jc="center", before="0", after="0", line="240"))
    for kind in ("begin", "instr", "separate", "val", "end"):
        r = ET.SubElement(p, w("r"))
        r.append(make_rPr(21))
        if kind in ("begin", "separate", "end"):
            fc = ET.SubElement(r, w("fldChar"))
            fc.set(w("fldCharType"), kind)
        elif kind == "instr":
            instr = ET.SubElement(r, w("instrText"))
            instr.set(f"{{{XML_NS}}}space", "preserve")
            instr.text = " PAGE "
        else:
            t = ET.SubElement(r, w("t"))
            t.text = "1"
    return ET.tostring(ftr, encoding="utf-8", xml_declaration=True)


def make_page_break_p():
    p = ET.Element(w("p"))
    r = ET.SubElement(p, w("r"))
    br = ET.SubElement(r, w("br"))
    br.set(w("type"), "page")
    return p


def make_image_p(rId, docPr_id, media_name, cx, cy):
    p = ET.Element(w("p"))
    p.append(make_pPr(jc="center", before="120", after="60", line="240", keep_next=True))
    r = ET.SubElement(p, w("r"))
    drawing = ET.SubElement(r, w("drawing"))
    inline = ET.SubElement(drawing, f"{{{WP_NS}}}inline", {
        "distT": "0", "distB": "0", "distL": "0", "distR": "0"
    })
    ET.SubElement(inline, f"{{{WP_NS}}}extent", {"cx": str(cx), "cy": str(cy)})
    ET.SubElement(inline, f"{{{WP_NS}}}effectExtent", {"l": "0", "t": "0", "r": "0", "b": "0"})
    ET.SubElement(inline, f"{{{WP_NS}}}docPr", {"id": str(docPr_id), "name": media_name})
    cNv = ET.SubElement(inline, f"{{{WP_NS}}}cNvGraphicFramePr")
    ET.SubElement(cNv, f"{{{A_NS}}}graphicFrameLocks", {"noChangeAspect": "1"})
    graphic = ET.SubElement(inline, f"{{{A_NS}}}graphic")
    gd = ET.SubElement(graphic, f"{{{A_NS}}}graphicData", {"uri": PIC_NS})
    pic = ET.SubElement(gd, f"{{{PIC_NS}}}pic")
    nv = ET.SubElement(pic, f"{{{PIC_NS}}}nvPicPr")
    ET.SubElement(nv, f"{{{PIC_NS}}}cNvPr", {"id": str(docPr_id), "name": media_name})
    ET.SubElement(nv, f"{{{PIC_NS}}}cNvPicPr")
    bf = ET.SubElement(pic, f"{{{PIC_NS}}}blipFill")
    ET.SubElement(bf, f"{{{A_NS}}}blip", {f"{{{R_NS}}}embed": rId})
    stretch = ET.SubElement(bf, f"{{{A_NS}}}stretch")
    ET.SubElement(stretch, f"{{{A_NS}}}fillRect")
    spPr = ET.SubElement(pic, f"{{{PIC_NS}}}spPr")
    xfrm = ET.SubElement(spPr, f"{{{A_NS}}}xfrm")
    ET.SubElement(xfrm, f"{{{A_NS}}}off", {"x": "0", "y": "0"})
    ET.SubElement(xfrm, f"{{{A_NS}}}ext", {"cx": str(cx), "cy": str(cy)})
    prst = ET.SubElement(spPr, f"{{{A_NS}}}prstGeom", {"prst": "rect"})
    ET.SubElement(prst, f"{{{A_NS}}}avLst")
    return p


def extract_paragraphs(docx_path):
    with zipfile.ZipFile(docx_path, "r") as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find(w("body"))
    paras = []
    for child in body:
        if child.tag == w("p"):
            text = "".join(t.text or "" for t in child.findall(f".//{w('t')}")).strip()
            pStyle = child.find(f".//{w('pStyle')}")
            style = pStyle.attrib.get(w("val")) if pStyle is not None else "Normal"
            if text:
                paras.append((style, text))
    return paras


def audit_citations(body_texts, ref_texts):
    body_cits = [int(m.group(1)) for t in body_texts for m in re.finditer(r"\[(\d+)\]", t)]
    ref_nums = []
    for t in ref_texts:
        m = re.match(r"^\[(\d+)\]", t.strip())
        if m:
            ref_nums.append(int(m.group(1)))
    seen = []
    for n in body_cits:
        if n not in seen:
            seen.append(n)
    missing = sorted(set(body_cits) - set(ref_nums))
    unused = sorted(set(ref_nums) - set(body_cits))
    print(f"[Audit] Body unique citations: {len(seen)}, References: {len(ref_nums)}")
    print(f"[Audit] First-appearance sequential? {seen == list(range(1, len(seen) + 1))}")
    if missing:
        print(f"[Audit WARNING] Missing in References: {missing}")
    if unused:
        print(f"[Audit WARNING] Unused References: {unused}")


def main():
    parser = argparse.ArgumentParser(description="Format Chinese academic paper .docx")
    parser.add_argument("input_docx")
    parser.add_argument("output_docx")
    parser.add_argument("--images-json", help="Optional JSON list of {file, caption, cx, cy, page_break_before}")
    args = parser.parse_args()

    paras = extract_paragraphs(args.input_docx)
    doc = ET.Element(w("document"))
    body = ET.SubElement(doc, w("body"))

    body_texts_for_audit = []
    ref_texts_for_audit = []
    in_refs = False

    images = json.loads(open(args.images_json, encoding="utf-8").read()) if args.images_json else []
    appendix_inserted = False

    def insert_appendix():
        nonlocal appendix_inserted
        if appendix_inserted or not images:
            return
        appendix_inserted = True
        body.append(make_page_break_p())
        hp = ET.SubElement(body, w("p"))
        hp.append(make_pPr(style_id="Heading1", jc="left", before="240", after="180", line="360", keep_next=True))
        add_run(hp, "附录", 28, bold=True)
        for idx_i, img in enumerate(images, 1):
            if img.get("page_break_before"):
                body.append(make_page_break_p())
            ext = os.path.splitext(img["file"])[1].lower()
            mname = f"image{idx_i}{ext}"
            body.append(make_image_p(f"rIdImg{idx_i}", 100 + idx_i, mname, img["cx"], img["cy"]))
            cp = ET.SubElement(body, w("p"))
            cp.append(make_pPr(jc="center", before="0", after="180", line="300"))
            add_run(cp, img["caption"], 21, bold=False)
        body.append(make_page_break_p())

    for idx, (orig_style, raw_text) in enumerate(paras):
        text = normalize_straight_quotes_in_chinese(raw_text)

        if text == "参考文献":
            in_refs = True
            insert_appendix()
            p = ET.SubElement(body, w("p"))
            p.append(make_pPr(style_id="Heading1", jc="left", before="240", after="120", line="360", keep_next=True))
            add_run(p, text, 28, bold=True)
            continue

        if in_refs:
            # Split concatenated references if needed
            entries = re.split(r"\s+(?=\[\d+\]\s)", text) if re.match(r"^\[\d+\]\s", text) else [text]
            for entry in entries:
                entry = entry.strip()
                if not entry:
                    continue
                ref_texts_for_audit.append(entry)
                rp = ET.SubElement(body, w("p"))
                rp.append(make_pPr(style_id="Normal", jc="left", before="0", after="60", line="300", hanging=420))
                add_run(rp, entry, 21, bold=False, chinese_quotes=has_cjk(entry))
            continue

        body_texts_for_audit.append(text)
        p = ET.SubElement(body, w("p"))

        if idx == 0:
            p.append(make_pPr(style_id="Title", jc="center", before="0", after="120", line="300", keep_next=True))
            add_run(p, text, 36, bold=True)
        elif idx == 1 and text.startswith("——"):
            p.append(make_pPr(style_id="Subtitle", jc="center", before="0", after="360", line="300", keep_next=True))
            add_run(p, text, 30, bold=True)
        elif text.startswith(("摘要：", "摘要:")):
            prefix = "摘要："
            p.append(make_pPr(style_id="Normal", jc="both", before="0", after="120", line="360", first_line_chars=200))
            add_run(p, prefix, 24, bold=True)
            add_run(p, text[3:].lstrip(), 24, bold=False)
        elif text.startswith(("关键词：", "关键词:")):
            prefix = "关键词："
            p.append(make_pPr(style_id="Normal", jc="both", before="0", after="240", line="360", first_line_chars=200))
            add_run(p, prefix, 24, bold=True)
            add_run(p, text[4:].lstrip(), 24, bold=False)
        elif re.match(r"^(Abstract|ABSTRACT)\s*[:：]", text):
            m = re.match(r"^(Abstract|ABSTRACT)\s*[:：]\s*", text)
            p.append(make_pPr(style_id="Normal", jc="both", before="0", after="120", line="360"))
            add_run(p, "Abstract: ", 24, bold=True, chinese_quotes=False)
            add_run(p, text[m.end():], 24, bold=False, chinese_quotes=False)
        elif re.match(r"^(Keywords|KEYWORDS)\s*[:：]", text):
            m = re.match(r"^(Keywords|KEYWORDS)\s*[:：]\s*", text)
            p.append(make_pPr(style_id="Normal", jc="both", before="0", after="240", line="360"))
            add_run(p, "Keywords: ", 24, bold=True, chinese_quotes=False)
            add_run(p, text[m.end():], 24, bold=False, chinese_quotes=False)
        elif orig_style == "Heading3" or re.match(r"^[一二三四五六七八九十]+、", text):
            p.append(make_pPr(style_id="Heading1", jc="left", before="240", after="120", line="360", keep_next=True))
            add_run(p, text, 28, bold=True)
        elif orig_style == "Heading4" or re.match(r"^（[一二三四五六七八九十]+）", text):
            p.append(make_pPr(style_id="Heading2", jc="left", before="120", after="60", line="360", keep_next=True))
            add_run(p, text, 24, bold=True)
        elif re.match(r"^(\d+\.|（\d+）)\s*\S+", text) and len(text) < 60:
            p.append(make_pPr(style_id="Heading3", jc="left", before="60", after="0", line="360", first_line_chars=200, keep_next=True))
            add_run(p, text, 24, bold=False)
        else:
            p.append(make_pPr(style_id="Normal", jc="both", before="0", after="0", line="360", first_line_chars=200))
            add_body_runs_with_citations(p, text, 24, chinese_quotes=has_cjk(text))

    audit_citations(body_texts_for_audit, ref_texts_for_audit)

    # A4 page setup + centered page number footer
    sectPr = ET.SubElement(body, w("sectPr"))
    ET.SubElement(sectPr, w("footerReference"), {w("type"): "default", f"{{{R_NS}}}id": "rIdFooter1"})
    ET.SubElement(sectPr, w("pgSz"), {w("w"): "11906", w("h"): "16838", w("orient"): "portrait"})
    ET.SubElement(sectPr, w("pgMar"), {
        w("top"): "1440", w("bottom"): "1440", w("left"): "1701", w("right"): "1701",
        w("header"): "720", w("footer"): "720"
    })
    ET.SubElement(sectPr, w("pgNumType"), {w("start"): "1"})

    doc_xml = ET.tostring(doc, encoding="utf-8", xml_declaration=True)
    styles_xml = build_styles_xml()
    footer_xml = build_footer_xml()

    with zipfile.ZipFile(args.input_docx, "r") as zin:
        rels_root = ET.fromstring(zin.read("word/_rels/document.xml.rels"))
        ET.register_namespace("", REL_NS)
        existing_ids = {el.attrib.get("Id") for el in rels_root}
        if "rIdFooter1" not in existing_ids:
            ET.SubElement(rels_root, f"{{{REL_NS}}}Relationship", {
                "Id": "rIdFooter1",
                "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer",
                "Target": "footer1.xml",
            })
        for idx_i, img in enumerate(images, 1):
            rid = f"rIdImg{idx_i}"
            if rid not in existing_ids:
                ext = os.path.splitext(img["file"])[1].lower()
                ET.SubElement(rels_root, f"{{{REL_NS}}}Relationship", {
                    "Id": rid,
                    "Type": "http://schemas.openxmlformats.org/officeDocument/2006/relationships/image",
                    "Target": f"media/image{idx_i}{ext}",
                })

        ct_root = ET.fromstring(zin.read("[Content_Types].xml"))
        ET.register_namespace("", CT_NS)
        existing_exts = {el.attrib.get("Extension", "").lower() for el in ct_root.findall(f"{{{CT_NS}}}Default")}
        for ext, ctype in [("jpg", "image/jpeg"), ("jpeg", "image/jpeg"), ("png", "image/png")]:
            if ext not in existing_exts:
                ET.SubElement(ct_root, f"{{{CT_NS}}}Default", {"Extension": ext, "ContentType": ctype})

        rels_xml = ET.tostring(rels_root, encoding="utf-8", xml_declaration=True)
        ct_xml = ET.tostring(ct_root, encoding="utf-8", xml_declaration=True)

        with zipfile.ZipFile(args.output_docx, "w", zipfile.ZIP_DEFLATED) as zout:
            for item in zin.infolist():
                if item.filename == "word/document.xml":
                    zout.writestr(item, doc_xml)
                elif item.filename == "word/styles.xml":
                    zout.writestr(item, styles_xml)
                elif item.filename == "word/_rels/document.xml.rels":
                    zout.writestr(item, rels_xml)
                elif item.filename == "[Content_Types].xml":
                    zout.writestr(item, ct_xml)
                else:
                    zout.writestr(item, zin.read(item.filename))
            zout.writestr("word/footer1.xml", footer_xml)
            for idx_i, img in enumerate(images, 1):
                ext = os.path.splitext(img["file"])[1].lower()
                zi = zipfile.ZipInfo(f"word/media/image{idx_i}{ext}")
                zi.compress_type = zipfile.ZIP_STORED
                with open(img["file"], "rb") as f:
                    zout.writestr(zi, f.read())

    print("Saved:", args.output_docx)


if __name__ == "__main__":
    main()
