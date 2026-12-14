/* Generates 1080x1920 baseline JPEG carousel artwork with no dependencies. */
export function render(s,idx){
const W=135,H=240;const pix=new Uint8Array(W*H);const pal=[[12,22,39],[23,40,63],[43,65,91],[109,149,178],[204,223,232],[242,247,248],[95,229,204],[255,181,100],[13,30,45],[248,103,102]];
function rect(x,y,w,h,c){for(let j=Math.max(0,y);j<Math.min(H,y+h);j++)for(let i=Math.max(0,x);i<Math.min(W,x+w);i++)pix[j*W+i]=c}
function ellipse(cx,cy,rx,ry,c){for(let y=cy-ry;y<=cy+ry;y++)for(let x=cx-rx;x<=cx+rx;x++)if(x>=0&&x<W&&y>=0&&y<H&&((x-cx)/rx)**2+((y-cy)/ry)**2<=1)pix[y*W+x]=c}
const G={A:"0E11111F111111",B:"1E11111E11111E",C:"0F10101010100F",D:"1E11111111111E",E:"1F10101E10101F",F:"1F10101E101010",G:"0F10101311110F",H:"1111111F111111",I:"1F04040404041F",J:"0702020212120C",K:"11121418141211",L:"1010101010101F",M:"111B1515111111",N:"11191513111111",O:"0E11111111110E",P:"1E11111E101010",Q:"0E11111115120D",R:"1E11111E141211",S:"0F10100E01011E",T:"1F040404040404",U:"1111111111110E",V:"11111111110A04",W:"11111115151B11",X:"11110A040A1111",Y:"11110A04040404",Z:"1F01020408101F","0":"0E11131519110E","1":"040C040404040E","2":"0E11010204081F","3":"1E01010601011E","4":"02060A121F0202","5":"1F10101E01011E","6":"0E10101E11110E","7":"1F010204080808","8":"0E11110E11110E","9":"0E11110F01010E","?":"0E110102040004","!":"04040404040004",":":"00040000040000",".":"00000000000004",",":"00000000000408","/":"01010204081010","@":"0E11171D17100F","-":"0000001F000000","<":"01020408040201",">":"10080402040810"," ":"00000000000000","Đ":"1E11111F11111E"};
function glyph(ch,x,y,z,c){const a=ch.normalize("NFD");const base=a[0];const g=G[base]||G[ch]||G[" "];for(let j=0;j<7;j++){const n=parseInt(g.slice(j*2,j*2+2),16);for(let i=0;i<5;i++)if(n&(1<<(4-i)))rect(x+i*z,y+(j+3)*z,z,z,c)}
const marks=[...a.slice(1)];let tone=marks.find(m=>["\u0300","\u0301","\u0303","\u0309","\u0323"].includes(m));let shape=marks.find(m=>["\u0302","\u0306","\u031b"].includes(m));const dot=(u,v)=>rect(x+u*z,y+v*z,z,z,c);if(shape==="\u0302"){dot(1,2);dot(2,1);dot(3,2)}if(shape==="\u0306"){dot(1,1);dot(2,2);dot(3,1)}if(shape==="\u031b"){dot(4,2);dot(5,1)}if(tone==="\u0301"){dot(3,0);dot(2,1)}if(tone==="\u0300"){dot(1,0);dot(2,1)}if(tone==="\u0303"){dot(1,0);dot(2,1);dot(3,0)}if(tone==="\u0309"){dot(2,0);dot(3,0);dot(3,1)}if(tone==="\u0323")dot(2,11)}
function line(str,y,c,z=1){const chars=[...str];let x=Math.floor((W-(chars.length*6-1)*z)/2);for(const ch of chars){glyph(ch,x,y,z,c);x+=6*z}}
for(let x=0;x<W;x+=12)rect(x,0,1,H,1);for(let y=0;y<H;y+=12)rect(0,y,W,1,1);
rect(5,6,125,17,2);rect(5,6,2,17,6);line("CHÁO IT / NHẬT KÝ DEV",8,6);
line(s.tag,28,7);rect(11,43,113,1,3);
s.top.forEach((t,i)=>line(t,50+15*i,5));
rect(8,88,119,65,2);rect(10,90,115,61,5);rect(62,151,11,7,5);rect(65,158,5,4,5);
s.bottom.forEach((t,i)=>line(t,94+(s.bottom.length===2?9:0)+15*i,8));
ellipse(67,214,33,5,8);
rect(45,193,44,22,3);rect(50,194,34,18,2);rect(58,198,18,9,8);line("</>",197,6);
rect(39,193,6,15,3);rect(89,193,6,15,3);
rect(66,160,3,8,3);ellipse(67,161,3,3,7);
ellipse(43,181,6,9,3);ellipse(91,181,6,9,3);rect(43,169,49,26,4);rect(46,167,43,30,4);rect(49,171,37,22,8);
for(const x of [58,77]){if(s.mood==="panic"){ellipse(x,180,5,6,7);ellipse(x,180,2,3,8)}else if(s.mood==="tired"){rect(x-4,181,9,2,6)}else{rect(x-4,179,2,4,6);rect(x-2,177,5,2,6);rect(x+3,179,2,4,6)}}
if(s.mood==="panic")ellipse(67,188,3,3,7);else if(s.mood==="tired")rect(63,188,9,1,6);else {rect(63,187,2,2,6);rect(65,189,5,1,6);rect(70,187,2,2,6)}
rect(5,221,125,1,3);line(idx===3?"AI CỨU HAY BÁO DEV?":"VUỐT TIẾP >>",225,6);
const out=[];const u16=n=>[(n>>8)&255,n&255];const mark=(m,arr)=>{out.push(255,m,...u16(arr.length+2),...arr)};
out.push(255,216);mark(224,[74,70,73,70,0,1,1,0,0,1,0,1,0,0]);mark(219,[0,...Array(64).fill(8)]);mark(192,[8,...u16(H*8),...u16(W*8),3,1,0x11,0,2,0x11,0,3,0x11,0]);
const dc=[0,0,0,12,...Array(12).fill(0)];const ac=[1,...Array(15).fill(0)];mark(196,[0,...dc,...Array.from({length:12},(_,i)=>i),16,...ac,0]);mark(218,[3,1,0,2,0,3,0,0,63,0]);
let byte=0,bits=0;function bit(v,n){for(let i=n-1;i>=0;i--){byte=(byte<<1)|((v>>i)&1);if(++bits===8){out.push(byte);if(byte===255)out.push(0);byte=0;bits=0}}}
const ycc=pal.map(([r,g,b])=>[Math.round(.299*r+.587*g+.114*b)-128,Math.round(-.168736*r-.331264*g+.5*b),Math.round(.5*r-.418688*g-.081312*b)]);const prev=[0,0,0];for(const px of pix){for(let c=0;c<3;c++){let d=ycc[px][c]-prev[c];prev[c]=ycc[px][c];let n=d===0?0:Math.floor(Math.log2(Math.abs(d)))+1;bit(n,4);if(n)bit(d<0?d+(1<<n)-1:d,n);bit(0,1)}}
if(bits)bit((1<<(8-bits))-1,8-bits);out.push(255,217);
const abc="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";let b64="";for(let i=0;i<out.length;i+=3){const n=(out[i]<<16)|((out[i+1]||0)<<8)|(out[i+2]||0);b64+=abc[(n>>18)&63]+abc[(n>>12)&63]+(i+1<out.length?abc[(n>>6)&63]:"=")+(i+2<out.length?abc[n&63]:"=")}
return {b64,bytes:out.length};
}
