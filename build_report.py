from pathlib import Path
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,PageBreak,Table,TableStyle
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
root=Path(__file__).resolve().parent
styles=getSampleStyleSheet(); styles.add(ParagraphStyle(name='BodyCustom',fontName='Helvetica',fontSize=10.5,leading=15,spaceAfter=9,textColor=colors.black));styles.add(ParagraphStyle(name='SectionCustom',fontName='Helvetica-Bold',fontSize=18,leading=23,spaceAfter=15,textColor=colors.black))
styles.add(ParagraphStyle(name='CoverCustom',fontName='Helvetica-Bold',fontSize=29,leading=35,alignment=TA_CENTER,textColor=colors.black,spaceAfter=20))
story=[]
for line in (root/'report/Report_source.md').read_text().splitlines():
 if not line.strip():continue
 if line.startswith('# '):
  if story:story.append(PageBreak())
  story.append(Paragraph(escape(line[2:]),styles['SectionCustom']));continue
 if line=='[PIPELINE]':story.append(Image(str(root/'diagrams/pipeline.png'),width=350,height=238));story.append(Spacer(1,12));continue
 if line=='[RESULTS]':
  t=Table([['Verification','Outcome'],['Unit tests (mock / synthetic)','5 passed, 0 failed'],['Actual handwriting inference','Not executed'],['Measured CER / WER','Pending real evaluation']],colWidths=[245,225]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e4e9ed')),('TEXTCOLOR',(0,0),(-1,-1),colors.black),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#eff5f8'),colors.white]),('FONTSIZE',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),9)]));story.extend([t,Spacer(1,12)]);continue
 if line=='Handwritten Text Recognition and Correction':story.extend([Spacer(1,60),Paragraph(line,styles['CoverCustom']),Spacer(1,30)]);continue
 story.append(Paragraph(escape(line),styles['BodyCustom']))
def footer(c,d):
 c.setStrokeColor(colors.HexColor('#cbd6df'));c.line(48,48,547,48);c.setFont('Helvetica',9);c.setFillColor(colors.black);c.drawString(48,33,'Experiential Learning | Handwritten Text Recognition');c.drawRightString(547,33,str(d.page))
SimpleDocTemplate(str(root/'report/Project_Report.pdf'),pagesize=A4,rightMargin=54,leftMargin=54,topMargin=54,bottomMargin=62,title='Handwritten Text Recognition and Correction').build(story,onFirstPage=footer,onLaterPages=footer)
