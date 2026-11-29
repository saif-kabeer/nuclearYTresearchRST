from pathlib import Path
import json
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

OUT = Path(__file__).resolve().parent.parent / 'RST_Review'
examples = json.loads((OUT/'Selected_examples.json').read_text(encoding='utf-8'))
PDF = OUT/'Nuclear_Sustainability_Progress_Brief.pdf'
W,H=A4
INK='#163444'; MUTED='#526773'; TEAL='#087F83'; GOLD='#D39A31'; PALE='#EDF4F5'; GRAY='#D9E1E6'
c=canvas.Canvas(str(PDF),pagesize=A4)
c.setTitle('Nuclear sustainability | Research progress')
c.setAuthor('N M Saif Kabir')

def rect(x,y,w,h,color,r=0):
    c.setFillColor(HexColor(color));c.setStrokeColor(HexColor(color))
    if r:c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=0)
    else:c.rect(x,H-y-h,w,h,fill=1,stroke=0)

def text(t,x,y,size=10,color=INK,bold=False):
    c.setFillColor(HexColor(color));c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
    c.drawString(x,H-y-size,t)

def para(t,x,y,w,size=10,leading=None,color=INK,bold=False):
    p=Paragraph(t,ParagraphStyle('p',fontName='Helvetica-Bold' if bold else 'Helvetica',fontSize=size,leading=leading or size*1.35,textColor=HexColor(color)))
    _,h=p.wrap(w,H);p.drawOn(c,x,H-y-h);return h

def footer(n):
    rect(40,795,W-80,0.6,GRAY)
    text('Prepared for Dr. Riasat Amir | Revised 13 November 2026',40,805,8,MUTED)
    text(f'{n} / 2',W-61,805,8,MUTED)

def label(t,y):text(t.upper(),40,y,9,TEAL,True)

rect(0,0,W,8,TEAL)
text('RESEARCH PROGRESS',40,33,9,TEAL,True)
text('Nuclear sustainability',40,52,27,INK,True)
text('YouTube discourse | MAXQDA review',40,87,12,MUTED)
text('Import confirmed 10 November 2026',40,108,8.5,MUTED)

cw=(W-104)/3
for i,(num,title,sub) in enumerate([('122','Transcripts in MAXQDA','English transcript documents'),('1,711','Coding assignments','Across the imported corpus'),('300','Shortlisted videos','Preliminary screening pool')]):
    x=40+i*(cw+12);rect(x,139,cw,89,PALE,7)
    text(num,x+13,148,29,TEAL,True)
    text(title,x+13,185,10,INK,True)
    text(sub,x+13,203,7.6,MUTED)

label('Corpus coverage',249)
text('125 transcript files collected',40,268,12,INK,True)
barw=W-80;x=40
for value,col in [(122,TEAL),(3,GOLD),(175,GRAY)]:
    ww=barw*value/300;rect(x,293,ww,17,col);x+=ww
for x,col,head,tail in [(40,TEAL,'122 imported','40.7% of shortlist'),(216,GOLD,'3 held outside import','Caption-language issues'),(392,'#899AA5','175 not collected','Unavailable or uncollected')]:
    rect(x,323,6,6,col);text(head,x+11,318,9,INK,True);text(tail,x+11,333,8,MUTED)

label('Depth of coding',371)
rect(40,394,barw*142/1711,15,TEAL)
rect(40+barw*142/1711,394,barw*1569/1711,15,'#B9D7DA')
text('142',40,420,23,TEAL,True);text('1,569',302,420,23,TEAL,True)
text('Assessed-passage assignments',40,450,10,INK,True)
text('Initial topic matches',302,450,10,INK,True)
para('Coding decisions made from passages in context.',40,468,230,9,color=MUTED)
para('Explicit topic expressions located for further contextual coding.',302,468,245,9,color=MUTED)
para('Multiple codes may describe one passage. Assignment counts are not independent claims or a measure of completed analysis.',40,507,barw,9,color=MUTED)

label('What the selected passages show',551)
for i,(title,body) in enumerate([
    ('Arguments','Stable supply and avoided fossil emissions; counterarguments on time, cost and waste.'),
    ('Evidence','Experiments, numerical comparisons and experience support different kinds of claims.'),
    ('Position','An explicit sustainability judgment is distinguished from criticism of one drawback.')]):
    x=40+i*(cw+12);rect(x,575,cw,94,PALE,5);text(title,x+11,585,11,INK,True)
    para(body,x+11,607,cw-22,9,12)

footer(1);c.showPage()

rect(0,0,W,8,TEAL)
text('CODING IN PRACTICE',40,33,9,TEAL,True)
text('Six passages. Six decisions.',40,53,25,INK,True)
para('Selected examples from the existing codebook. Source names link to the video; times are caption cue starts. These illustrate coding, not verified factual findings or disciplinary differences.',40,91,W-80,9.5,13,color=MUTED)
titles=['Emissions & stable supply','Laboratory evidence','Time available for action','An explicit overall position','A story with a lesson','Experience & criticism']
short_reason=[
 'Stable nuclear supply is used to explain avoided coal or gas generation: a causal warrant for the climate claim.',
 'Alloy testing in steam describes an experimental procedure; it does not establish an unreported result.',
 'The construction-time comparison supports an argument that new nuclear misses the stated climate-action window.',
 'Carbon-free operation is acknowledged, but sustainability is explicitly rejected because of other effects.',
 'A Three Mile Island childhood memory supports a lesson about communication. It is not professional experience.',
 'Experience reading environmental reviews supports criticism of the process. Allegations remain speaker claims.'
]
cardw=(W-94)/2;cardh=194
for i,e in enumerate(examples):
    x=40+(i%2)*(cardw+14);y=151+(i//2)*(cardh+12)
    rect(x,y,cardw,cardh,PALE,6);rect(x,y,3,cardh,TEAL)
    text(f'0{i+1}',x+13,y+11,9,TEAL,True)
    text(titles[i],x+37,y+10,10.5,INK,True)
    source=f'<link href="{escape(e["source_url"])}" color="{TEAL}">{escape(e["source_label"])}</link> | {e["cue_start_range"]}'
    sh=para(source,x+13,y+30,cardw-26,8,10.2,color=MUTED)
    qh=para(escape(e['quote']),x+13,y+35+sh,cardw-26,10,13,bold=True)
    top=y+43+sh+qh
    ch=para('<b>Codes:</b> '+escape(e['codes']),x+13,top,cardw-26,8.2,10.6,color=TEAL)
    rh=para(short_reason[i],x+13,top+ch+7,cardw-26,9,12)
    if top+ch+7+rh>y+cardh-8:raise ValueError(f'Card {i+1} overflow')
text('Full text, code paths and rationales are retained in the accompanying coding ledger.',40,773,8,MUTED)
footer(2);c.save()
print(PDF)
