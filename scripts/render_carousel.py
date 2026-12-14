from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import json
import sys

p = Path(sys.argv[1] if len(sys.argv)>1 else 'media/2026-12-15')
p.mkdir(parents=True, exist_ok=True)
W,H=1080,1920
font='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
F=lambda n:ImageFont.truetype(font,n)
navy='#10192C'; white='#F8FAFF'; mint='#69E4CD'; orange='#FFB96B'; dark='#1B2941'
slides=[('01','SẾP GIAO VIỆC','Từ nay dùng AI nhé.','Việc 3 ngày phải xong\ntrong 30 phút!','boss'),('02','DEV RẤT TỰ TIN','Dạ, chuyện nhỏ.','AI viết code trong\nđúng 30 giây.','happy'),('03','30 PHÚT SAU','AI: Đã sửa xong lỗi.','DEV: Thế 17 lỗi mới\nlà của ai?','panic'),('04','ĐẾN CUỐI NGÀY','Sếp: Sao chưa xong?','DEV: Em đang debug\ncái AI dùng để debug.','tired')]
def robot(d,x,y,mood):
    d.ellipse((x-230,y+320,x+230,y+390),fill='#0A1220')
    d.rounded_rectangle((x-135,y+110,x+135,y+337),radius=50,fill='#526B87',outline=mint,width=5)
    d.rounded_rectangle((x-85,y+163,x+85,y+241),radius=18,fill=navy)
    d.text((x,y+201),'</>',font=F(50),fill=mint,anchor='mm')
    for sign in [-1,1]:
        xx=x+sign*175
        d.rounded_rectangle((xx-43,y+144,xx+43,y+280),radius=34,fill='#8093AB')
    d.line((x,y-180,x,y-260),fill='#839BB8',width=15);d.ellipse((x-25,y-284,x+25,y-234),fill=orange)
    d.rounded_rectangle((x-224,y-187,x+224,y+130),radius=90,fill='#A2B6CB',outline='#D8E8F4',width=8)
    d.rounded_rectangle((x-189,y-153,x+189,y+97),radius=64,fill='#0A182C')
    for xx in [x-76,x+76]:
        if mood=='panic':
            d.ellipse((xx-31,y-64,xx+31,y+6),outline=orange,width=12);d.ellipse((xx-7,y-37,xx+7,y-23),fill=orange)
        elif mood=='tired': d.line((xx-32,y-23,xx+32,y-23),fill=mint,width=15)
        else: d.arc((xx-33,y-65,xx+33,y+4),180,360,fill=mint,width=14)
    if mood=='panic': d.ellipse((x-25,y+28,x+25,y+65),outline=orange,width=10)
    elif mood=='tired':d.line((x-28,y+49,x+28,y+49),fill=mint,width=8)
    else:d.arc((x-42,y+4,x+42,y+67),0,180,fill=mint,width=10)
if (p/'slides.json').exists():
    slides=json.loads((p/'slides.json').read_text(encoding='utf-8'))
for num,tag,line,body,mood in slides:
    im=Image.new('RGB',(W,H),navy);d=ImageDraw.Draw(im)
    for x in range(0,W,60):d.line((x,0,x,H),fill='#172238',width=1)
    for y in range(0,H,60):d.line((0,y,W,y),fill='#172238',width=1)
    d.rounded_rectangle((65,100,1015,218),radius=32,fill=dark)
    d.text((100,160),'CHÁO IT  /  NHẬT KÝ DEV',font=F(35),fill=mint,anchor='lm')
    d.text((980,160),num+'/'+str(len(slides)).zfill(2),font=F(31),fill=white,anchor='rm')
    d.text((80,320),tag,font=F(43),fill=orange)
    d.multiline_text((80,407),line,font=F(65),fill=white,spacing=15)
    d.rounded_rectangle((70,592,1010,928),radius=40,fill=white)
    d.polygon([(435,920),(510,1015),(575,920)],fill=white)
    d.multiline_text((540,750),body,font=F(65),fill=navy,anchor='mm',align='center',spacing=20)
    robot(d,540,1300,mood)
    d.text((80,1732),'@chaoit.vn',font=F(36),fill=mint)
    d.text((80,1790),'VUỐT TIẾP  >>' if num!=slides[-1][0] else 'AI CỨU HAY BÁO DEV?',font=F(31),fill=white)
    im.save(p/f'{num}.jpg',quality=94,subsampling=0)
