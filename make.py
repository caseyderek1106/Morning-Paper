from reportlab.lib.pagesizes import letter
from reportlab.platypus import *
from reportlab.lib.styles import ParagraphStyle as S
from reportlab.lib import colors
W=letter[0]-72; K=colors.black
def st(**k):
    d=dict(name='x',fontName='Times-Roman',fontSize=12,leading=15,spaceAfter=7); d.update(k); return S(**d)
b=st(); P=Paragraph
h=st(fontName='Helvetica-Bold',fontSize=13,leading=16,spaceBefore=4)
def rule(t): return HRFlowable(width='100%',thickness=t,color=K,spaceBefore=4,spaceAfter=8)
def item(t,x): return P('<b>%s</b> %s'%(t,x),b)
s=[P('The Heckman Morning',st(fontName='Times-Bold',fontSize=40,leading=44,alignment=1,spaceAfter=2)),
P('Wednesday, December 23, 2026  |  Waukee, Iowa  |  Sample edition',st(alignment=1,fontSize=11)),rule(3),
P('Snow and wind today, bitter cold for Christmas Eve',st(fontName='Times-Bold',fontSize=22,leading=26)),
P('Snow is likely overnight and today, with gusts up to about 33 mph. The high is only 23, after a forecast 60 on Tuesday. Give yourself extra drive time.',b)]
w=Table([['Wed 23','Thu 24','Fri 25','Sat 26'],['23 / 15','19 / 13','37 / 15','35 / 21'],['Snow, windy','Clear, cold','Partly cloudy','Cloudy']],colWidths=[W/4]*4)
w.setStyle(TableStyle([('ALIGN',(0,0),(-1,-1),'CENTER'),('FONT',(0,0),(-1,0),'Helvetica-Bold',11),('FONT',(0,1),(-1,1),'Times-Bold',17),('FONT',(0,2),(-1,2),'Times-Roman',11),('BOX',(0,0),(-1,-1),1,K),('INNERGRID',(0,0),(-1,-1),.25,colors.grey),('BOTTOMPADDING',(0,1),(-1,1),9)]))
left=[P('CHIEFS',h),
item('Patriots 23, Chiefs 20.','A late collapse Monday night drops Kansas City to 9-5. The AFC West title is most likely out of reach. Next up: the 49ers.'),
item('Injury:','Felix Anudike-Uzomah left the game with an elbow injury.'),
P('CYCLONES',h),
item('Hoops:','Iowa State routed Northern Arizona. Jamarion Batemon scored a season-high 25 and went 6-for-6 from three.'),
item('Liberty Bowl:','Vs. LSU in Memphis, Saturday, Jan. 2.'),
P('HAWKEYES',h),
item('Cotton Bowl:','No. 11 Iowa (11-2) meets No. 3 Notre Dame in the playoff quarterfinal Friday, Jan. 1, at 11 a.m. our time.')]
right=[P('TOP NEWS',h),
item('Holiday storm:','A powerful winter system threatens Christmas travel with rain, snow and power outages.'),
item('AI chips:','The House passed export controls aimed at China 331-0 and sent them to the President.'),
item('White House:','President Trump says his library foundation has a contract to buy the American Red Cross headquarters.'),
P('TECH',h),
item('SpaceX:','Starship\'s booster and spacecraft were both recovered for the first time in a test flight.'),
item('Roblox:','The FTC is suing, saying the company misled parents about child safety.'),
item('IKEA:','A cyberattack on an outside supplier exposed some customer data.')]
s+=[w,Spacer(1,12),Table([[left,right]],colWidths=[W/2]*2,style=[('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBEFORE',(1,0),(1,0),.75,K),('LEFTPADDING',(0,0),(0,0),0),('RIGHTPADDING',(0,0),(0,0),10),('LEFTPADDING',(1,0),(1,0),10),('RIGHTPADDING',(1,0),(1,0),0)])]
c=st(alignment=1,fontSize=16,leading=21)
def box(title,text,by): return [P(title,st(fontName='Helvetica-Bold',fontSize=13,alignment=1)),P(text,c),P(by,st(alignment=1,fontSize=11))]
s+=[Spacer(1,16),Table([[box('QUOTE OF THE DAY','<i>"Do what you can, with what you have, where you are."</i>','Squire Bill Widener, as quoted by Theodore Roosevelt'),box('TODAY\'S AFFIRMATION','I can handle whatever today brings, one job at a time.','Say it once before you head out.')]],colWidths=[W/2]*2,style=[('VALIGN',(0,0),(-1,-1),'TOP'),('BOX',(0,0),(-1,-1),1.5,K),('LINEBEFORE',(1,0),(1,0),.75,K),('TOPPADDING',(0,0),(-1,-1),12),('BOTTOMPADDING',(0,0),(-1,-1),14),('LEFTPADDING',(0,0),(-1,-1),14),('RIGHTPADDING',(0,0),(-1,-1),14)])]
SimpleDocTemplate('Heckman Morning Dec 23.pdf',pagesize=letter,leftMargin=36,rightMargin=36,topMargin=36,bottomMargin=36).build(s)
