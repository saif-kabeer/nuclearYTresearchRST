from pathlib import Path
import csv
import json
from collections import Counter
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether

ROOT=Path(__file__).resolve().parent
OUT=ROOT.parent/'RST_Review'
OUT.mkdir(exist_ok=True)
summary=json.loads((ROOT/'Browser_batch/batch_summary.json').read_text())
confirmed=summary['import_status'].startswith('Confirmed')
if not confirmed:
    raise RuntimeError('Wait for the observed MAXQDA import outcome before building the final review brief.')

def readcsv(file):
    with file.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

first=readcsv(ROOT.parent/'First_Transcript_Pilot/Ready_to_import/coding_table.csv')
batch1=readcsv(ROOT/'Ready_to_import/coding_ledger.csv')
batch2=readcsv(ROOT/'Browser_batch/coding_ledger.csv')
combined=[]
for r in first:
    combined.append(dict(video_id=r['video_id'],block_id=r['segment_id'],code_path=r['code_path'],code_guid=r['original_qdc_guid'],method='passage_assessed',rationale=r['rationale'],text=r['exact_quote'],first_cue_start_seconds='',last_cue_start_seconds=''))
for r in batch1:
    combined.append({**r,'first_cue_start_seconds':r['start_seconds'],'last_cue_start_seconds':'','segment_end_seconds':r['end_seconds']})
combined.extend(batch2)
fields=list(dict.fromkeys(k for r in combined for k in r))
with (OUT/'Coding_ledger_all_imported.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(combined)
counts=Counter((r['code_path'],r['method']) for r in combined)
with (OUT/'Code_counts_by_method.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f);w.writerow(['code_path','assessed_passage_assignments','initial_topic_matches','total_assignments'])
    for code in sorted({r['code_path'] for r in combined}):
        a=counts[(code,'passage_assessed')];t=counts[(code,'explicit_topic_expression')];w.writerow([code,a,t,a+t])

black=colors.HexColor('#171C24');navy=colors.HexColor('#213E53');gray=colors.HexColor('#5F6973')
styles={
 'title':ParagraphStyle('title',fontName='Helvetica-Bold',fontSize=20,leading=24,textColor=black,spaceAfter=9),
 'subtitle':ParagraphStyle('subtitle',fontName='Helvetica',fontSize=10,leading=14,textColor=gray,spaceAfter=17),
 'body':ParagraphStyle('body',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=9,textColor=black),
 'h':ParagraphStyle('h',fontName='Helvetica-Bold',fontSize=12,leading=16,spaceBefore=9,spaceAfter=7,textColor=black),
 'small':ParagraphStyle('small',fontName='Helvetica',fontSize=8.6,leading=11.5,textColor=gray,spaceAfter=7),
 'cell':ParagraphStyle('cell',fontName='Helvetica',fontSize=9,leading=12,textColor=black),
 'header':ParagraphStyle('header',fontName='Helvetica-Bold',fontSize=9,leading=12,textColor=colors.white),
 'num':ParagraphStyle('num',fontName='Helvetica',fontSize=9,leading=12,textColor=black,alignment=TA_CENTER),
 'example':ParagraphStyle('example',fontName='Helvetica-Bold',fontSize=10.5,leading=14,spaceAfter=3,textColor=black),
 'examplebody':ParagraphStyle('examplebody',fontName='Helvetica',fontSize=9.4,leading=12,spaceAfter=5,textColor=black),
}
P=lambda text,style='body':Paragraph(text,styles[style])
story=[P('Nuclear sustainability research progress','title'),P('Prepared for Dr. Riasat Amir  |  10 November 2026','subtitle')]
story.append(P('The MAXQDA project now contains <b>122 English transcript documents and 1,711 code assignments</b>. The material is ready for a review of the coding framework and selected interpretations before further collection.'))
story.append(P('Collection and import status','h'))
table=[[P('Material','header'),P('Documents','header'),P('Assignments','header')]]
for a,b,c in [('First transcript','1','7'),('First caption batch','56','685'),('Browser caption batch','65','1,019'),('Total imported','122','1,711')]:
    table.append([P(a,'cell'),P(b,'num'),P(c,'num')])
t=Table(table,colWidths=[285,95,119],hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),navy),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#F1F4F6')]),('GRID',(0,0),(-1,-1),0.5,colors.HexColor('#D9D9D9')),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8),('LEFTPADDING',(0,0),(-1,-1),9),('VALIGN',(0,0),(-1,-1),'MIDDLE')]))
story.extend([t,Spacer(1,10)])
story.append(P('The preliminary shortlist has 300 videos. Transcript files have been collected for 125: 122 are imported and 3 are held outside the coded corpus because of caption-language or recognition problems. Text is still unavailable or uncollected for 175 videos. Collection is paused for this review.'))
story.append(P('Depth of coding','h'))
story.append(P('<b>142 assignments</b> follow assessment of passages in context. A further <b>1,569 assignments</b> are initial matches to explicit sustainability-topic expressions. The ledger separates these methods. Multiple codes can describe the same passage, so assignments are not counts of independent claims.'))
story.append(P('What the examples demonstrate','h'))
story.append(P('Supporting claims connect nuclear generation with avoided fossil emissions and stable supply. Critical claims compare delivery time, costs, waste and other consequences. Experimental procedures, numerical comparisons and professional experience provide different kinds of evidence. The framework also separates criticism of one drawback from an explicit overall sustainability judgment.'))
story.append(P('Points for discussion before extending the sample','h'))
story.append(P('Agree how engineers, science communicators and short clips fit the sample; decide whether proliferation needs a separate code; and confirm the rule for interpreting overall sustainability positions. Audio alignment, final speaker attribution and disciplinary classification remain open. The present examples do not establish differences between scientific disciplines.'))
story.append(P('Working project: Nuclear_Sustainability_Practice 2.mqda. The accompanying ledger retains source IDs, text, coding rationales and available timestamps. The original codebook hierarchy is unchanged.','small'))
story.append(PageBreak())
story.append(P('Selected coding examples','title'))
story.append(P('These examples illustrate decisions within the existing codebook. They are not a representative sample or a verification of the speakers\' factual claims. Times below are caption cue starts.','subtitle'))

examples=[
('1  Emissions and dependable supply','6vRduf9uVPw',17,'Anthropocene Institute clip','0:17 to 0:36',
 '“a stable source of energy”',
 'Low-carbon electricity; Reliability; Rationalization',
 'The answer uses stable nuclear supply to explain why coal or gas generation can be avoided. The causal link is the warrant for the climate claim.'),
('2  A concrete laboratory procedure','QK_0UVYfBY4',36,'MIT Open Learning laboratory clip','0:36 to 0:52',
 '“This is a zirconium steam oxidation facility.”',
 'Safety and health; Empirical observations and experiments',
 'The passage describes alloy testing in steam under accident-like conditions. It identifies an experimental procedure without claiming an unreported result.'),
('3  Comparing the time available for action','EKszV0ipCnk',12,'Mark Z. Jacobson channel','0:12 to 0:23',
 '“First, new nuclear takes 12 to 23 years between planning and operation versus 1 to 5 years for new wind or solar.”',
 'Economic viability; Low-carbon electricity; Statistics and quantitative comparisons; Rationalization',
 'The numerical construction-time comparison is used to argue that new nuclear misses the stated climate-action window.'),
('4  An explicit overall position','oxwopcYI5hc',31,'World Society of Sustainable Energy Technologies clip','0:31 to 0:56',
 '“It\'s not even I would say a sustainable energy source”',
 'Low-carbon electricity; Unsustainable; Rationalization',
 'The answer acknowledges carbon-free operation but explicitly rejects sustainability because of other unresolved effects. This warrants a position code.'),
('5  A personal narrative with a lesson','Fc29y3tyP4M',3,'First American Nuclear interview','0:03 to 0:58',
 '“poor communication on the part of technical people could have such an impact on my family”',
 'Safety and health; Mythopoesis; Rationalization',
 'A childhood memory of family fear during Three Mile Island supports a lesson about clear communication and trust. Childhood memory is not coded as professional scientific experience.'),
('6  Experience as a basis for criticism','c-AmonqiOEs',168,'Nuclear Energy Information Service discussion','2:48 to 3:37',
 '“That\'s the fastest turnaround I have ever seen in my many years of analyzing environmental review.”',
 'Professional experience; Standards of evidence and disciplinary boundaries; Rationalization',
 'Experience reading environmental reviews is invoked to question the assessment process. The speaker\'s allegations are retained as claims, not treated as established findings.'),
]
example_records=[]
for heading,vid,second,label,timing,quote,labels,reason in examples:
    url=f'https://www.youtube.com/watch?v={vid}&amp;t={second}s'
    parts=[P(heading,'example'),P(f'<link href="{url}" color="#245A7A">{escape(label)}</link> | {timing}','small'),P(escape(quote),'examplebody'),P('<b>Codes:</b> '+escape(labels)+'. '+escape(reason),'examplebody'),Spacer(1,4)]
    story.append(KeepTogether(parts))
    example_records.append({'video_id':vid,'source_label':label,'cue_start_range':timing,'quote':quote,'codes':labels,'interpretation':reason,'source_url':url.replace('&amp;','&')})
(OUT/'Selected_examples.json').write_text(json.dumps(example_records,indent=2,ensure_ascii=False),encoding='utf-8')

def footer(canvas,doc):
    canvas.setFillColor(gray);canvas.setFont('Helvetica',8)
    canvas.drawString(48,28,'Nuclear sustainability research | Progress review')
    canvas.drawRightString(A4[0]-48,28,str(doc.page))

pdf=OUT/'Nuclear_Sustainability_Progress_Brief.pdf'
doc=SimpleDocTemplate(str(pdf),pagesize=A4,rightMargin=48,leftMargin=48,topMargin=43,bottomMargin=44,title='Nuclear sustainability research progress',author='N M Saif Kabir')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print(str(pdf))
