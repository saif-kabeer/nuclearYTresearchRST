"""Build a Word manuscript in the WIREs article template from a plain-text source.

Usage: python3 build_wires_docx.py SOURCE.md TEMPLATE.docx OUTPUT.docx
The template is the WIREs Article Template from the WIREs "For Authors" page.
Figures are read from ../../Journal_Figures.
"""
import re, struct, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

SRC, TEMPLATE, OUT = map(Path, sys.argv[1:4])
FIG_DIR = Path(__file__).resolve().parent.parent.parent / "Journal_Figures"
TEXT_W = 9026            # text width in twentieths of a point (A4, 1-inch margins)
EMU_PER_DXA = 635
MAX_H = 7_900_000        # tallest figure allowed, EMU (about 21.9 cm)
BLUE = "1F497D"


def runs(text, base=""):
    """Turn *italic*, **bold** and [[to confirm]] marks into Word runs."""
    out = []
    for part in re.split(r"(\*\*.+?\*\*|\*.+?\*|\[\[.+?\]\])", text):
        if not part:
            continue
        rpr = base
        if part.startswith("**"):
            part, rpr = part[2:-2], rpr + "<w:b/>"
        elif part.startswith("[["):
            part, rpr = part[2:-2], rpr + '<w:highlight w:val="yellow"/>'
        elif part.startswith("*"):
            part, rpr = part[1:-1], rpr + "<w:i/>"
        out.append(f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(part)}</w:t></w:r>')
    return "".join(out)


def para(text, style=None, ppr="", base=""):
    st = f'<w:pStyle w:val="{style}"/>' if style else ""
    return f"<w:p><w:pPr>{st}{ppr}</w:pPr>{runs(text, base)}</w:p>"


def label(text):
    return para(text, base=f'<w:b/><w:color w:val="{BLUE}"/>', ppr="<w:keepNext/>")


def table(rows):
    ncol = len(rows[0])
    first = 2400 if ncol > 4 else 3400
    rest = (TEXT_W - first) // (ncol - 1)
    widths = [first] + [rest] * (ncol - 1)
    grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    small = '<w:sz w:val="16"/><w:szCs w:val="16"/>'
    cell_ppr = '<w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/>'
    xml = []
    for r, row in enumerate(rows):
        group = len(row) > 1 and all(c == "" for c in row[1:]) and row[0].startswith("*")
        cells = []
        if group:
            cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{sum(widths)}" w:type="dxa"/><w:gridSpan w:val="{ncol}"/></w:tcPr>'
                         + para(row[0], ppr=cell_ppr, base=small) + "</w:tc>")
        else:
            for c, (txt, w) in enumerate(zip(row, widths)):
                base = small + ("<w:b/>" if r == 0 else "")
                jc = "" if c == 0 else '<w:jc w:val="center"/>'
                cells.append(f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr>'
                             + para(txt, ppr=cell_ppr + jc, base=base) + "</w:tc>")
        head = "<w:trPr><w:tblHeader/></w:trPr>" if r == 0 else ""
        xml.append(f"<w:tr>{head}{''.join(cells)}</w:tr>")
    return (f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{sum(widths)}" w:type="dxa"/>'
            f'<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{"".join(xml)}</w:tbl>')


class Media:
    def __init__(self):
        self.items = []          # (rel id, part name, bytes)

    def picture(self, name):
        data = (FIG_DIR / name).read_bytes()
        w, h = struct.unpack(">II", data[16:24])
        cx = TEXT_W * EMU_PER_DXA
        cy = cx * h // w
        if cy > MAX_H:
            cx, cy = cx * MAX_H // cy, MAX_H
        n = len(self.items) + 1
        rid = f"rIdFig{n}"
        self.items.append((rid, f"media/fig{n}.png", data))
        return (
            '<w:p><w:pPr><w:keepNext/><w:spacing w:line="240" w:lineRule="auto"/><w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{100 + n}" name="Figure {n}" descr="{escape(name)}"/>'
            '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
            '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:nvPicPr><pic:cNvPr id="{100 + n}" name="{escape(name)}"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            "</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>"
        )


def body_xml(lines, media):
    out, i = [], 0
    big = '<w:b/><w:sz w:val="28"/><w:szCs w:val="28"/>'
    while i < len(lines):
        ln = lines[i].rstrip()
        i += 1
        if not ln:
            continue
        if ln.startswith("TITLE: "):
            out.append(para("Article Title: " + ln[7:], style="Title"))
        elif ln.startswith("CATEGORY: "):
            out.append(para("**Article Category:** " + ln[10:], base='<w:sz w:val="28"/><w:szCs w:val="28"/>'))
        elif ln == "AUTHORS:":
            out.append(para("Authors:", base=big))
            while i < len(lines) and lines[i].strip():
                name, detail = [x.strip() for x in lines[i].split("|", 1)]
                out.append(para(f"**{name}**"))
                out.append(para(detail))
                i += 1
        elif ln.startswith("LABEL: "):
            out.append(label(ln[7:]))
        elif ln.startswith("### "):
            out.append(para(ln[4:], style="Heading3"))
        elif ln.startswith("## "):
            out.append(para(ln[3:], style="Heading2"))
        elif ln.startswith("# "):
            out.append(para(ln[2:], style="Heading1"))
        elif ln.startswith("FIGURE: "):
            out.append(media.picture(ln[8:].strip()))
        elif ln.startswith("TABLE: "):
            out.append(para(lines[i].rstrip(), ppr="<w:keepNext/>"))   # caption above the table
            i += 1
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append(table(rows))
        elif ln.startswith("SIDEBAR: "):
            cell_ppr = '<w:spacing w:before="60" w:after="60" w:line="276" w:lineRule="auto"/>'
            inner = [para("**Sidebar: " + ln[9:] + "**", ppr=cell_ppr)]
            while lines[i].rstrip() != "ENDSIDEBAR":
                if lines[i].strip():
                    inner.append(para(lines[i].rstrip(), ppr=cell_ppr))
                i += 1
            i += 1
            out.append(f'<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/><w:tblW w:w="{TEXT_W}" w:type="dxa"/>'
                       f'<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid><w:gridCol w:w="{TEXT_W}"/></w:tblGrid>'
                       f'<w:tr><w:tc><w:tcPr><w:tcW w:w="{TEXT_W}" w:type="dxa"/>'
                       '<w:shd w:val="clear" w:color="auto" w:fill="F2F2F2"/></w:tcPr>'
                       + "".join(inner) + "</w:tc></w:tr></w:tbl>" + para(""))
        elif ln.startswith("- "):
            out.append(para(ln[2:], ppr='<w:ind w:left="720" w:hanging="360"/>'))
        elif ln.startswith("REF: "):
            out.append(para(ln[5:], ppr='<w:ind w:left="720" w:hanging="720"/>'))
        else:
            out.append(para(ln))
    return "".join(out)


def build():
    lines = SRC.read_text(encoding="utf-8").split("\n")
    media = Media()
    body = body_xml(lines, media)
    zin = zipfile.ZipFile(TEMPLATE)
    drop = re.compile(r"word/(activeX/|media/|comments|_rels/comments|header1|_rels/header1|_rels/settings)|customXml/|docProps/custom")
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            name = item.filename
            if drop.match(name):
                continue
            data = zin.read(name)
            if name == "word/document.xml":
                x = data.decode("utf-8")
                head = x[: x.index("<w:body>") + len("<w:body>")]
                sect = re.search(r"<w:sectPr.*?</w:sectPr>", x, flags=re.S).group(0)
                sect = re.sub(r"<w:headerReference[^>]*/>", "", sect)
                data = (head + body + sect + "</w:body></w:document>").encode("utf-8")
            elif name == "word/_rels/document.xml.rels":
                x = data.decode("utf-8")
                x = re.sub(r'<Relationship [^>]*Type="[^"]*/(comments|commentsExtended|commentsIds|control|image|header|customXml|hyperlink)"[^>]*/>', "", x)
                new = "".join(
                    f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="{part}"/>'
                    for rid, part, _ in media.items)
                data = x.replace("</Relationships>", new + "</Relationships>").encode("utf-8")
            elif name == "[Content_Types].xml":
                x = data.decode("utf-8")
                x = re.sub(r'<Override PartName="/(word/(activeX|comments|header1)|customXml/|docProps/custom)[^>]*/>', "", x)
                if 'Extension="png"' not in x:
                    x = x.replace("<Default ", '<Default Extension="png" ContentType="image/png"/><Default ', 1)
                data = x.encode("utf-8")
            elif name == "_rels/.rels":
                x = data.decode("utf-8")
                data = re.sub(r'<Relationship [^>]*custom[^>]*/>', "", x).encode("utf-8")
            elif name == "word/settings.xml":
                data = re.sub(r"<w:attachedTemplate[^>]*/>", "", data.decode("utf-8")).encode("utf-8")
            elif name == "docProps/app.xml":
                data = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
                        "<Application>Microsoft Office Word</Application></Properties>").encode("utf-8")
            elif name == "docProps/core.xml":
                x = data.decode("utf-8")
                x = re.sub(r"<dc:creator>.*?</dc:creator>", "<dc:creator>N M Saif Kabir</dc:creator>", x)
                x = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>", "<cp:lastModifiedBy>N M Saif Kabir</cp:lastModifiedBy>", x)
                x = re.sub(r"<cp:lastPrinted>.*?</cp:lastPrinted>", "", x)
                data = x.encode("utf-8")
            zout.writestr(name, data)
        for _, part, data in media.items:
            zout.writestr("word/" + part, data)
    print("wrote", OUT, f"({len(media.items)} figures)")


build()
