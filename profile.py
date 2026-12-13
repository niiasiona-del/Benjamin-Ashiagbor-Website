from content import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit
from PIL import Image,ImageFont,ImageDraw
for f in ['serif','sans']:fm.registerFont(TTFont(f,'dist/'+f+'.ttf'))
c=Canvas('dist/'+pdf,pagesize=(595,842));c.setTitle('Benjamin Ashiagbor | Board profile');c.setAuthor('Benjamin Ashiagbor')
c.setSubject('UK board and advisory profile covering banking leadership, financial stewardship, charity trusteeship and school governance.')
c.setCreator('Benjamin Ashiagbor')
ink='#59172a';gold='#ebc8ce';white='#faf9f6'
def line(y,t,s=11,f='sans',colour=ink,x=43):
 c.setFillColor(colour);c.setFont(f,s);c.drawString(x,842-y,t)
def para(y,t,w=498,s=11,x=43):
 for a in simpleSplit(t,'sans',s,w):
  line(y,a,s,'sans',ink,x);y+=s*1.48
 return y
def head(i,title):
 c.setFillColor(white);c.rect(0,0,595,842,fill=1,stroke=0);c.setFillColor(ink);c.rect(0,659,595,183,fill=1,stroke=0)
 line(45,'BA     /     BOARD PROFILE                                     UNITED KINGDOM',10,'sans',gold)
 line(103,title,42,'serif',white);line(144,'Benjamin Ashiagbor   •   Governance and banking' if i==2 else 'Deposits Director   |   Charity trustee   |   School governor',11,'sans',white)
 if i==1:c.drawImage('dist/benjamin.jpg',425,684,131,131)
 c.setStrokeColor(gold);c.line(43,82,553,82);line(785,'Contact Benjamin on LinkedIn',11);c.linkURL(linkedin,(43,51,222,72));line(807,origin,10);c.linkURL(origin,(43,26,367,48));line(805,str(i)+' / 2',11,x=523)
head(1,'Benjamin Ashiagbor')
line(230,'Contribution to a board',28,'serif')
para(256,'As Deposits Director at Reliance Bank and a charity trustee, I see cash from both sides of a banking relationship. I help boards ask what growth will cost, when the money is needed and how customers will benefit.',s=12)
for i,(a,b,d) in enumerate(matrix):
 y=343+i*65
 line(y,a,18,'serif');para(y+19,b+'.',205,10);para(y+2,d,260,11,286)
line(688,'Appointment interests',23,'serif')
para(711,'Non-executive, advisory, trustee and Chair roles in financial services, growing businesses, charities, education and faith organisations. All appointments are subject to employer permissions, conflict checks and applicable regulatory requirements.',s=10.5)
c.showPage();head(2,'Experience and service')
line(226,'Executive career',28,'serif')
for i,((dates,e,t,*_),detail) in enumerate(zip(career,['I lead on deposits, including relationships with charities and faith organisations. As Head of Customer Experience, I led service improvements and a customer website relaunch.','I recruited and developed teams, helped launch a store and built local partnerships through community engagement and financial education.','I managed branches serving individuals, SMEs and charities, bringing together lending, deposits and relationship management.'])):
 y=262+i*86;line(y,e,21,'serif');line(y,dates,10,x=442);para(y+20,t+'. '+detail,s=10.5)
line(531,'Current governance roles',27,'serif')
for i,(a,b,_) in enumerate(appointments):
 line(565+i*53,a,18,'serif');line(584+i*53,b+'.')
line(680,'Qualifications',23,'serif');line(702,'BA (Hons) Business Management   •   Certified Accounting Technician (CAT)')
line(740,'Personal profile. No endorsement by my employer or associated organisations is implied.',9)
c.save()
im=Image.new('RGB',(1200,630),ink);im.paste(Image.open('dist/benjamin.jpg'),(720,115))
d=ImageDraw.Draw(im)
for t,y,s,f,col in [('Benjamin',96,138,'serif',white),('Ashiagbor',225,138,'serif',white),('Banking executive and charity trustee',445,31,'sans',gold)]:d.text((76,y),t,font=ImageFont.truetype('dist/'+f+'.ttf',s),fill=col)
im.save('dist/share.jpg',quality=93)
