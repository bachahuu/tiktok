from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random, json
W,H=1080,1920
F='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
R='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
def font(size,bold=True):return ImageFont.truetype(F if bold else R,size)
def text(d,txt,x,y,maxw=765,size=90,fill='#222222',bold=True,leading=1.14):
    lines=txt.split('\n')
    while max(d.textlength(l,font=font(size,bold)) for l in lines)>maxw:size-=2
    f=font(size,bold)
    for i,l in enumerate(lines):
        d.text((x,y+round(i*size*leading)),l,font=f,fill=fill,anchor='lt')
    return y+round(len(lines)*size*leading)
def rr(d,box,r,fill,outline=None,width=1):d.rounded_rectangle(box,r,fill=fill,outline=outline,width=width)
def ring(d,x,y,r,fill,outline=None,width=1):d.ellipse((x-r,y-r,x+r,y+r),fill=fill,outline=outline,width=width)
def brand(d,c,n,i):
    text(d,'CHÁO IT  /  '+n,110,250,700,32,c)
    d.line((110,309,868,309),fill=c,width=3)
    text(d,f'{i}/3',785,335,78,34,c)
def cap(d,s,fill,yy=1380):
    text(d,s,110,yy,745,36,fill)
def save(img,slug,i):
    p=Path('out')/slug
    p.mkdir(parents=True,exist_ok=True)
    img.save(p/f'{i:02}.jpg',quality=91,subsampling=0,optimize=True)
def keyboard(d,dirty=False,clean=False):
    # Isometric-inspired sticker, chunky keyboard with original macro character
    rr(d,(129,810,856,1185),65,'#162630')
    rr(d,(120,783,850,1143),55,'#437478',outline='#162630',width=9)
    rr(d,(142,806,828,1118),36,'#E8F0D9')
    for row,n in enumerate([11,11,10,7]):
        x=164+row*10; y=832+row*64
        for col in range(n):
            ww=51 if row!=3 or col!=3 else 157
            color=['#FFFFFF','#D9F2DB','#FDF0B2'][(row+col)%3]
            rr(d,(x,y,x+ww,y+49),10,color,outline='#68857C',width=2)
            if row==0 and col<10:text(d,str((col+1)%10),x+15,y+12,30,22,'#3B5155')
            x+=ww+8
    if dirty:
        random.seed(24)
        for j in range(32):
            x=random.randint(155,815);y=random.randint(820,1110);r=random.randint(4,10)
            ring(d,x,y,r,'#B07C54')
        for x,y in [(220,750),(770,1210),(395,1165)]:
            d.polygon([(x,y),(x+41,y+18),(x+6,y+38),(x-12,y+18)],fill='#DA8F3D',outline='#8C5E36',width=3)
    if clean:
        for x,y in [(155,760),(800,1190),(800,750)]:
            d.polygon([(x,y-34),(x+9,y-9),(x+34,y),(x+9,y+9),(x,y+34),(x-9,y+9),(x-34,y),(x-9,y-9)],fill='#FFDA5A',outline='#173C37',width=3)
def mug(d,x,y,scale=1):
    def box(a):return tuple(round((v if i%2==0 else v)*scale+(x if i%2==0 else y)) for i,v in enumerate(a))
    d.ellipse(box((92,26,168,114)),fill='#A94336')
    d.ellipse(box((113,45,147,93)),fill='#F2DDAF')
    rr(d,box((0,10,125,137)),26,'#E16F55',outline='#50352B',width=5)
    d.ellipse(box((0,0,125,38)),fill='#FFF4D8',outline='#50352B',width=4)
    d.ellipse(box((15,7,110,32)),fill='#6F4939')
    for i in [35,70]:d.arc(box((i,-53,i+35,0)),200,355,fill='#F7F1D4',width=7)
# 15 - warm editorial illustrated keyboard carousel
for i in range(1,4):
    img=Image.new('RGB',(W,H),'#F4DDAE');d=ImageDraw.Draw(img)
    d.ellipse((-350,630,1300,1860),fill='#EDCF92');d.rectangle((0,1510,W,H),fill='#BA7651')
    brand(d,'#335652','GÓC SETUP',i)
    if i==1:
        text(d,'CODE THÌ SẠCH.',110,405,760,89,'#223E3A')
        text(d,'BÀN PHÍM\nTHÌ SAO?',110,525,760,112,'#A84330')
        keyboard(d,True);mug(d,680,678,.82);cap(d,'Vuốt tiếp để kiểm tra người bạn thân nhất.', '#335652',1320)
    elif i==2:
        text(d,'BÀN PHÍM\nGIỮ BÍ MẬT GÌ?',110,405,760,90,'#223E3A')
        keyboard(d,True);text(d,'Vụn bánh. Bụi.\nVà deadline.',110,1210,760,62,'#A84330')
    else:
        text(d,'NOEL NÀY,\nDỌN GÓC CODE.',110,405,760,87,'#223E3A')
        keyboard(d,clean=True);text(d,'Lần cuối bạn vệ sinh\nbàn phím là khi nào?',110,1210,760,58,'#335652')
    save(img,'15-keyboard',i)
# 16 - cool technical infographic
for i in range(1,4):
    img=Image.new('RGB',(W,H),'#101E34');d=ImageDraw.Draw(img)
    for j in range(14):
        d.line((0,150+j*145,W,150+j*145),fill='#192B43',width=2)
    brand(d,'#80E9D5','DEBUG NOTES',i)
    if i==1:
        text(d,'BUG LẠI XUẤT\nHIỆN?',110,407,760,104,'#F5F9F8')
        text(d,'ĐỪNG SỬA BỪA.',110,680,760,66,'#80E9D5')
        rr(d,(110,814,865,1263),42,'#1E3450',outline='#446786',width=5)
        for x in [150,190,230]:ring(d,x,858,12,'#80E9D5')
        text(d,'ERROR',158,930,640,116,'#FF8E7B')
        text(d,'Đọc dấu vết trước.',158,1092,630,53,'#F5F9F8')
        cap(d,'2 thói quen giúp debug có hướng hơn.', '#80E9D5',1360)
    elif i==2:
        text(d,'01 / TÁI HIỆN\nLỖI TRƯỚC.',110,405,760,91,'#F5F9F8')
        for k,(title,desc) in enumerate([('Input','Mình nhập gì?'),('Kết quả','Mong đợi gì?'),('Thực tế','Sai ở đâu?')]):
            yy=730+k*184
            rr(d,(110,yy,865,yy+151),27,'#1E3450')
            ring(d,170,yy+76,33,'#80E9D5');text(d,str(k+1),155,yy+50,40,34,'#101E34')
            text(d,title,225,yy+23,610,45,'#80E9D5');text(d,desc,225,yy+78,610,42,'#F5F9F8',False)
        cap(d,'Lỗi tái hiện được mới dễ khoanh vùng.', '#80E9D5',1360)
    else:
        text(d,'02 / CHỈ ĐỔI\nMỘT THỨ.',110,405,760,91,'#F5F9F8')
        rr(d,(110,750,865,1088),34,'#1E3450',outline='#446786',width=4)
        text(d,'-  thay 5 chỗ',160,815,640,59,'#FF8E7B')
        text(d,'+  thử 1 thay đổi',160,939,640,57,'#80E9D5')
        text(d,'Rồi chạy lại để biết\nđiều gì tạo khác biệt.',110,1170,760,53,'#F5F9F8')
        cap(d,'Bạn có mẹo debug nào hay hơn?', '#80E9D5',1370)
    save(img,'16-debug',i)
# 17 - pop comic about meetings
def face(d,x,y,s=1,tired=False):
    def p(a):return tuple(round(v*s+(x if i%2==0 else y)) for i,v in enumerate(a))
    rr(d,p((20,260,335,520)),84,'#4168C5',outline='#201D33',width=7)
    rr(d,p((112,218,238,300)),36,'#EDAD79',outline='#201D33',width=5)
    ring(d,x+int(175*s),y+int(130*s),int(128*s),'#FFD3A3','#201D33',8)
    d.polygon([p((49,100)),p((63,37)),p((122,1)),p((240,7)),p((298,59)),p((302,123)),p((251,62)),p((165,77)),p((95,65))],fill='#201D33')
    for ox in [130,222]:
        if tired:d.line(p((ox-22,137,ox+22,137)),fill='#201D33',width=9)
        else:ring(d,x+int(ox*s),y+int(143*s),int(12*s),'#201D33')
    if tired:d.line(p((153,197,203,197)),fill='#201D33',width=8)
    else:d.arc(p((144,167,211,215)),0,180,fill='#201D33',width=8)
def dots(d,col):
    for x in range(40,1080,45):
        for y in range(500,1700,45):
            ring(d,x,y,5,col)
for i in range(1,4):
    bg=['#F9E48B','#ED9ABC','#98D8C2'][i-1]
    img=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(img)
    dots(d,['#EDD17A','#DC80A4','#80C7B1'][i-1])
    brand(d,'#201D33','CHUYỆN VĂN PHÒNG',i)
    if i==1:
        text(d,'“HỌP NHANH\n5 PHÚT THÔI”',110,408,760,94,'#201D33')
        rr(d,(115,720,860,927),40,'#FFFFFF',outline='#201D33',width=7)
        text(d,'Dev: Dạ được!',160,765,650,70,'#201D33')
        face(d,345,925,.78);cap(d,'Một câu nói quen thuộc ở công ty.', '#201D33',1370)
    elif i==2:
        text(d,'45 PHÚT SAU...',110,407,760,90,'#201D33')
        rr(d,(115,600,865,900),42,'#FFFFFF',outline='#201D33',width=7)
        text(d,'“Mình bàn nốt\nchuyện này nhé.”',150,655,675,73,'#201D33')
        face(d,345,895,.82,True);cap(d,'Code vẫn đang chờ.', '#201D33',1370)
    else:
        text(d,'KẾT LUẬN\nCUỘC HỌP:',110,407,760,94,'#201D33')
        rr(d,(115,672,865,892),42,'#FFFFFF',outline='#201D33',width=7)
        text(d,'Hẹn họp tiếp.',155,731,675,75,'#201D33')
        face(d,345,895,.82,True);cap(d,'Team bạn họp nhanh thật không?', '#201D33',1370)
    save(img,'17-meeting',i)
# 3 contact sheets at 324 x 576 per slide to inspect
for p in sorted(Path('out').iterdir()):
    if not p.is_dir():continue
    sheet=Image.new('RGB',(972,576),'#ffffff')
    for i,f in enumerate(sorted(p.glob('*.jpg'))):
        with Image.open(f) as im:
            assert im.size==(1080,1920), im.size
            sheet.paste(im.resize((324,576),Image.Resampling.LANCZOS),(i*324,0))
    sheet.save('out/'+p.name+'-preview.jpg',quality=94)
