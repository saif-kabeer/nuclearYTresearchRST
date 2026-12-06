"""Write Eligibility_Variable.xlsx (Document group, Document name, eligible = 1/0) for MAXQDA.

Used to build the scientist-only project: import into a copy of the continuation project
(Variables > Import Document Variables), activate documents with eligible = 1, then
Home > Project from Activated Documents. Reads Eligibility_300.csv and the project (read-only).
Run from November_17: python3 Speaker_Discipline_Sources/eligibility_variable.py <project.mqda>
"""
import csv, sqlite3, sys, zipfile
from pathlib import Path
from xml.sax.saxutils import escape

P = Path(sys.argv[1]).resolve()
c = sqlite3.connect(P.as_uri() + '?mode=ro&immutable=1', uri=True)
eligible = {r['video_id'] for r in csv.DictReader(open('Eligibility_300.csv')) if r['decision'] == 'Eligible'}
rows = [['Document group', 'Document name', 'eligible']]
for name, group in c.execute('SELECT t.Name, g.Name FROM (SELECT ID,GroupID,Name,max(TID) FROM Texts GROUP BY ID) t '
                             'LEFT JOIN (SELECT ID,Name FROM Textgroups GROUP BY ID) g ON g.ID=t.GroupID ORDER BY t.Name'):
    rows.append([group or '', name, int(any(v in name for v in eligible))])
def col(i):
    s = ''; i += 1
    while i: i, m = divmod(i - 1, 26); s = chr(65 + m) + s
    return s
xml = []
for ri, row in enumerate(rows, 1):
    cells = [f'<c r="{col(ci)}{ri}"><v>{v}</v></c>' if isinstance(v, int) else
             f'<c r="{col(ci)}{ri}" t="inlineStr"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>' for ci, v in enumerate(row)]
    xml.append(f'<row r="{ri}">{"".join(cells)}</row>')
H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
with zipfile.ZipFile('Eligibility_Variable.xlsx', 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', H + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/></Types>')
    z.writestr('_rels/.rels', H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
    z.writestr('xl/workbook.xml', H + '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="Variables" sheetId="1" r:id="rId1"/></sheets></workbook>')
    z.writestr('xl/_rels/workbook.xml.rels', H + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>')
    z.writestr('xl/worksheets/sheet1.xml', H + '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>' + ''.join(xml) + '</sheetData></worksheet>')
print(len(rows) - 1, 'documents;', sum(r[2] for r in rows[1:]), 'eligible;', sum(1 for r in rows[1:] if not r[0]), 'outside a document group')
