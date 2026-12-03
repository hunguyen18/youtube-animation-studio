const rect=(x,y,w,h,f,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}"/>`;
const backgrounds={white:()=>rect(0,0,1280,720,'#fff'),studio:()=>rect(0,0,1280,720,'#f3e8dc')+rect(0,570,1280,150,'#d8c8ba')+rect(770,80,420,320,'#fff',15)+rect(795,105,370,270,'#c4d6da',8),classroom:()=>rect(0,0,1280,720,'#f4e5cf')+rect(0,550,1280,170,'#c6ac92')+rect(260,70,760,340,'#59483b',8)+rect(275,85,730,310,'#39665a',4),office:()=>rect(0,0,1280,720,'#dfe8eb')+rect(0,560,1280,160,'#b5c0c5')+rect(800,65,370,300,'#fff',8)+rect(815,80,340,270,'#a9cbdc')+rect(75,420,400,30,'#916e54',4)+rect(100,450,20,130,'#55483f')+rect(420,450,20,130,'#55483f'),city:()=>rect(0,0,1280,720,'#cae3ef')+[0,1,2,3,4,5,6].map((n)=>rect(n*190,180+(n%3)*70,160,390,'#a1b2bf')+Array.from({length:5},(_,i)=>rect(n*190+30,210+(n%3)*70+i*50,95,24,'#e7eff1')).join('')).join('')+rect(0,570,1280,150,'#c1bdb5'),park:()=>rect(0,0,1280,720,'#d7eaf4')+rect(0,480,1280,240,'#b0c99a')+[100,470,1100].map(x=>rect(x,290,24,220,'#8a6852')+ellipse(x+12,270,95,110,'#7ea76e',0)).join(''),tech:()=>rect(0,0,1280,720,'#252b38')+Array.from({length:8},(_,i)=>rect(60+i*160,80,2,560,'#394354')).join('')+rect(280,130,720,360,'#48586d',20)+rect(300,150,680,320,'#d4e5e8',12)};
const props={desk:()=>rect(-150,0,300,22,'#9b7358',5)+rect(-130,22,22,120,'#695446')+rect(108,22,22,120,'#695446'),laptop:()=>rect(-85,-85,170,85,'#555761',8)+rect(-75,-75,150,65,'#c7dce6',4)+rect(-100,0,200,10,'#33353b',4),book:()=>rect(-55,-75,110,75,'#759bc7',5)+rect(-2,-70,4,65,'#e6e8ee'),board:()=>rect(-180,-220,360,220,'#5c4c3d',8)+rect(-170,-210,340,200,'#fff',5)};

// ---- V3.1: nền có viền mực, chi tiết hơn ----
const INK='#1b1a1d';
const R=(x,y,w,h,f,sw=5,r=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${f}" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round"/>`;
const P=(d,f='none',sw=5)=>`<path d="${d}" fill="${f}" stroke="${INK}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>`;
const E=(x,y,rx,ry,f,sw=5)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f}" stroke="${INK}" stroke-width="${sw}"/>`;
function cobbles(y0,h,base,line){let s=rect(0,y0,1280,h,base);for(let r=0;r*26<h;r++){const y=y0+r*26+8;for(let i=-1;i<34;i++){const x=i*40+(r%2?20:0);s+=`<path d="M${x+4} ${y} Q${x+19} ${y-7} ${x+34} ${y} Q${x+19} ${y+9} ${x+4} ${y}Z" fill="none" stroke="${line}" stroke-width="2.5"/>`;}}return s+`<path d="M0 ${y0} L1280 ${y0}" stroke="${INK}" stroke-width="5"/>`;}
function tudor(x,w,h,wall,roof,seed){const y=575-h;let s=P(`M${x-14} ${y+4} L${x+w/2} ${y-0.55*w} L${x+w+14} ${y+4}Z`,roof,6);
for(let i=1;i<5;i++)s+=`<path d="M${x-14+i*(w/2+14)/5} ${y+4-i*0.55*w/5} L${x+w+14-i*(w/2+14)/5} ${y+4-i*0.55*w/5}" stroke="${INK}" stroke-width="2.5" opacity=".45"/>`;
s+=R(x,y,w,h,wall,6);const fl=Math.floor(h/115);for(let f=1;f<=fl;f++)s+=R(x-6,y+f*(h/(fl+1))-7,w+12,14,'#5b3a26',4);
s+=R(x,y,14,h,'#5b3a26',4)+R(x+w-14,y,14,h,'#5b3a26',4);
for(let f=0;f<=fl;f++){const fy=y+f*(h/(fl+1));const fh=h/(fl+1);if(f<fl){for(let k=0;k<2;k++){const wx=x+w*(0.18+k*0.46);s+=R(wx,fy+fh*0.28,w*0.2,fh*0.42,'#9fc3cf',4)+`<path d="M${wx+w*0.1} ${fy+fh*0.28} L${wx+w*0.1} ${fy+fh*0.7} M${wx} ${fy+fh*0.49} L${wx+w*0.2} ${fy+fh*0.49}" stroke="${INK}" stroke-width="3"/>`+((seed+k)%2?`<path d="M${wx+4} ${fy+fh*0.3} L${wx+w*0.2-4} ${fy+fh*0.68}" stroke="#d7e9ee" stroke-width="5" opacity=".8"/>`:'');}
s+=`<path d="M${x+w*0.47} ${fy+6} L${x+w*0.47} ${fy+fh-6} M${x+w*0.53} ${fy+6} L${x+w*0.53} ${fy+fh-6}" stroke="#5b3a26" stroke-width="7"/>`;}
else{s+=P(`M${x+w*0.36} 575 L${x+w*0.36} ${575-fh*0.62} Q${x+w*0.5} ${575-fh*0.8} ${x+w*0.64} ${575-fh*0.62} L${x+w*0.64} 575Z`,'#7a4b2e',5)+E(x+w*0.6,575-fh*0.3,4,4,'#d9b44a',2);}}
return s;}
backgrounds.medieval_street=()=>rect(0,0,1280,720,'#bfe0ee')+E(1110,95,48,48,'#fff1b8',4)+
 P('M0 330 L60 300 L120 330 L160 250 L200 330 L260 290 L330 330 L330 400 L0 400Z','#9fb8c4',0)+P('M900 330 L960 280 L1010 330 L1060 230 L1100 330 L1180 300 L1280 330 L1280 400 L900 400Z','#9fb8c4',0)+
 E(260,120,70,22,'#fff',0)+E(310,108,50,22,'#fff',0)+E(760,80,80,24,'#fff',0)+
 tudor(-30,250,330,'#f1e2c4','#a8473a',1)+tudor(250,230,390,'#e9d2a8','#7d5a44',2)+tudor(510,260,300,'#f4e8d2','#9c3d33',3)+tudor(800,230,420,'#ecd9b6','#6e4c3a',4)+tudor(1060,250,340,'#f1e2c4','#a8473a',5)+
 cobbles(575,145,'#cbb89c','#a89478');
backgrounds.town_square=()=>backgrounds.medieval_street()+
 P('M180 0 Q640 60 1100 0','none',3)+[230,340,450,560,670,780,890,1000].map((x,i)=>P(`M${x} ${10+Math.sin(i)*4+i%2*6} l22 0 l-11 30Z`,['#d94f3d','#e8b13b','#3b7fc4','#5aa05a'][i%4],3)).join('');
backgrounds.studio=()=>rect(0,0,1280,720,'#f6ead8')+rect(0,0,1280,40,'#ead9c1')+
 R(760,70,360,250,'#cfe6ef',7,6)+`<path d="M940 70 L940 320 M760 195 L1120 195" stroke="${INK}" stroke-width="6"/>`+P('M740 60 L770 60 Q800 200 770 340 L740 340Z','#d96c4e',5)+P('M1140 60 L1110 60 Q1080 200 1110 340 L1140 340Z','#d96c4e',5)+R(730,52,420,14,'#7a5238',4,6)+
 R(90,150,260,20,'#8a5a3c',5,4)+[0,1,2,3,4,5].map(i=>R(104+i*26,92+(i%3)*6,22,58-(i%3)*6,['#d94f3d','#3b7fc4','#e8b13b','#5aa05a','#9a6bb8','#e07a3e'][i],4,3)).join('')+E(300,128,22,22,'#5aa05a',4)+R(288,138,24,14,'#c97b4e',4,3)+
 R(450,110,190,150,'#fff8e8',6,4)+`<text x="545" y="205" font-size="80" fill="${INK}" text-anchor="middle" font-family="Arial" font-weight="bold">?</text>`+
 rect(0,575,1280,145,'#c9a27e')+`<path d="M0 575 L1280 575" stroke="${INK}" stroke-width="5"/>`+[0,1,2,3,4,5,6,7].map(i=>`<path d="M${i*170+40} 575 L${i*170-40} 720" stroke="#a9845f" stroke-width="3"/>`).join('')+
 P('M1180 575 L1170 470 Q1200 420 1230 470 L1220 575Z','#c97b4e',5)+E(1200,440,46,40,'#5aa05a',5)+E(1170,470,26,22,'#4e8d4e',4)+E(1232,468,26,22,'#4e8d4e',4);
props.stage=()=>R(-260,-90,520,90,'#9b6b45',6,4)+[0,1,2,3].map(i=>`<path d="M${-260+i*130} -90 L${-260+i*130} 0" stroke="#6e4a30" stroke-width="4"/>`).join('')+R(-280,-104,560,18,'#7a5238',6,4)+P('M-250 -104 Q-125 -60 0 -104 Q125 -60 250 -104','#c43d3d',5);
props.drum=()=>E(0,-70,48,16,'#f1e2c4',5)+P('M-48 -70 L-44 0 Q0 16 44 0 L48 -70','#b8462f',6)+P('M-44 -60 L44 -10 M44 -60 L-44 -10','none',3)+P('M60 -150 L20 -80 M75 -140 L35 -76','none',6);
props.banner=()=>P('M-6 0 L-6 -300','none',8)+P('M-6 -290 L150 -290 L150 -150 L72 -180 L-6 -150Z','#c43d3d',6)+E(72,-235,26,26,'#e8b13b',5);

// ---- V3.2: chiến trường, bảo tàng, phố đêm; giếng, xô, tủ trưng bày ----
backgrounds.town_square_night=()=>backgrounds.town_square()+`<rect width="1280" height="720" fill="#141a3d" opacity=".5"/>`+E(1110,95,44,44,'#f4f1d8',4)+[[120,60],[300,120],[480,40],[700,90],[880,30],[980,140],[1220,170],[60,200]].map(([x,y])=>`<path d="M${x} ${y-7} L${x+2} ${y-2} L${x+7} ${y} L${x+2} ${y+2} L${x} ${y+7} L${x-2} ${y+2} L${x-7} ${y} L${x-2} ${y-2}Z" fill="#fff6c8"/>`).join('');
backgrounds.battlefield=()=>rect(0,0,1280,720,'#cfe6f2')+E(180,90,60,20,'#fff',0)+E(240,78,44,18,'#fff',0)+E(900,120,70,22,'#fff',0)+
 P('M-20 430 Q200 300 420 400 Q620 470 820 360 Q1050 250 1300 380 L1300 720 L-20 720Z','#a9cd8f',5)+
 P('M560 330 L560 270 L580 270 L580 255 L600 255 L600 270 L640 270 L640 255 L660 255 L660 270 L680 270 L680 330Z','#b9b2a6',4)+P('M610 330 L610 305 Q620 292 630 305 L630 330Z','#6e5a48',3)+
 P('M-20 560 Q300 500 640 545 Q980 590 1300 530 L1300 720 L-20 720Z','#8fbf6e',5)+
 [80,1180].map(x=>P(`M${x-8} 560 L${x-8} 470 L${x+8} 470 L${x+8} 560Z`,'#7a5238',4)+E(x,440,52,56,'#5f9a55',5)).join('')+
 Array.from({length:22},(_,i)=>`<path d="M${30+i*58} ${640+(i%3)*22} l6 -14 l6 14" fill="none" stroke="#6fa257" stroke-width="3"/>`).join('');
backgrounds.museum=()=>rect(0,0,1280,720,'#ece2cf')+rect(0,0,1280,30,'#d9ccb4')+R(-10,420,1300,24,'#c9b593',4)+rect(0,444,1280,131,'#dccbb0')+
 [140,880].map(x=>R(x,110,260,190,'#8a6a3e',8,4)+R(x+18,128,224,154,'#cfe3ea',4)+P(`M${x+18} 282 L${x+90} 200 L${x+140} 250 L${x+180} 215 L${x+242} 282Z`,'#8fb77a',4)+E(x+190,165,18,18,'#f4e3a2',3)+R(x+95,310,70,18,'#f6efe0',3,3)).join('')+
 [320,960].map(x=>`<path d="M${x-60} 0 L${x+60} 0 L${x+150} 575 L${x-150} 575Z" fill="#fff7d6" opacity=".25"/>`).join('')+
 rect(0,575,1280,145,'#b98a5e')+`<path d="M0 575 L1280 575" stroke="${INK}" stroke-width="5"/>`+[0,1,2,3,4,5,6,7,8].map(i=>`<path d="M${i*160} 575 L${i*160} 720" stroke="#9c714a" stroke-width="3"/>`).join('');
props.bucket=()=>P('M-34 -66 Q0 -118 34 -66','none',6)+P('M-34 -66 L34 -66 L27 0 L-27 0Z','#b07a42',6)+P('M-32 -48 L32 -48 M-29 -18 L29 -18','none',5)+`<path d="M-12 -62 L-10 -4 M12 -62 L10 -4" stroke="#8a5a30" stroke-width="3"/>`+E(0,-66,34,8,'#7a5230',5);
props.well=()=>R(-14,-260,14,170,'#7a5238',5)+R(110,-260,14,170,'#7a5238',5)+P('M-40 -250 L55 -320 L150 -250Z','#9c3d33',6)+P('M0 -205 L110 -205','none',6)+P('M55 -205 L55 -140','none',3)+
 R(-30,-120,170,120,'#b9b2a6',6,4)+R(-38,-130,186,20,'#a49c90',5,6)+[0,1].map(r=>[0,1,2,3].map(i=>`<path d="M${-30+i*42+(r?21:0)} ${-110+r*36} l0 36" stroke="${INK}" stroke-width="3"/>`).join('')+`<path d="M-30 ${-74+r*36} L140 ${-74+r*36}" stroke="${INK}" stroke-width="3"/>`).join('');
props.display_case=()=>R(-120,-150,240,150,'#e8dcc4',6,4)+R(-130,-170,260,22,'#c9b593',5,4)+props.bucket().replace('','')+'' ;
props.display_case=()=>R(-120,-140,240,140,'#e8dcc4',6,4)+R(-132,-160,264,22,'#c9b593',5,4)+`<g transform="translate(0 -160) scale(1.25)">${props.bucket()}</g>`+R(-110,-340,220,180,'#cfeaf5',5,4).replace('fill="#cfeaf5"','fill="#cfeaf5" fill-opacity=".35"')+`<path d="M-90 -320 L-60 -180" stroke="#ffffff" stroke-width="8" opacity=".7"/>`+R(-70,-128,140,26,'#2a2a30',3,3);
props.rope_barrier=()=>[-200,200].map(x=>R(x-8,-110,16,110,'#c9a13b',4,4)+E(x,-114,14,10,'#c9a13b',4)).join('')+P('M-192 -100 Q0 -40 192 -100','none',9).replace(`stroke="${INK}"`,'stroke="#a02a2a"');

// ---- V3.3: emu, súng máy, cánh đồng lúa mì nước Úc ----
const LN=(d,c,w)=>`<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const ink2=(d,c,w)=>LN(d,INK,w+10)+LN(d,c,w);
// emu: gốc = điểm chân chạm đất, mặt quay TRÁI. p.mode: run | peck | stand
props.emu=(t=0,p={})=>{const mode=p.mode||'stand';const w=mode==='run'?14:0;const s1=Math.sin(t*w),s2=Math.sin(t*w+Math.PI);
const bob=mode==='run'?-Math.abs(Math.sin(t*w))*10:0;
const leg=(sw)=>{const fx=-sw*42,lift=mode==='run'?Math.max(0,sw)*26:0;return ink2(`M0 ${-140+bob} L${16+sw*10} ${-70+bob} L${fx} ${-lift}`,'#8c8070',8)+LN(`M${fx} ${-lift} L${fx-20} ${-lift+2} M${fx} ${-lift} L${fx-10} ${-lift+8}`,INK,6);};
let s=leg(s2);
const by=-185+bob;
s+=P(`M-80 ${by} Q-85 ${by-60} 0 ${by-62} Q85 ${by-62} 95 ${by-5} L82 ${by+20} L72 ${by+8} L60 ${by+32} L46 ${by+14} L30 ${by+40} L16 ${by+18} L0 ${by+44} L-14 ${by+20} L-30 ${by+42} L-42 ${by+18} L-58 ${by+34} L-66 ${by+12} Q-80 ${by+12} -80 ${by}Z`,'#6b5a4a',6);
s+=`<path d="M-40 ${by-30} Q0 ${by-44} 50 ${by-28} M-30 ${by-6} Q10 ${by-18} 60 ${by-4}" stroke="#4f4236" stroke-width="4" fill="none" stroke-linecap="round"/>`;
s+=leg(s1);
let hx,hy;if(mode==='peck'){const k=(Math.sin(t*5)+1)/2;hx=-130-k*10;hy=-60+k*45+bob;}else{hx=-92;hy=-322+bob+(mode==='run'?Math.sin(t*w*2)*4:Math.sin(t*2)*3);}
const nx=-62,ny=by-30;s+=ink2(`M${nx} ${ny} Q${(nx+hx)/2-12} ${(ny+hy)/2} ${hx+8} ${hy+8}`,'#5d6f86',20);
s+=E(hx,hy,22,17,'#5d6f86',6)+P(`M${hx-18} ${hy-4} L${hx-44} ${hy+2} L${hx-18} ${hy+8}Z`,'#3a3230',4)+E(hx-2,hy-4,6,6,'#fff',2)+E(hx-4,hy-4,3,3,INK,0)+`<path d="M${hx+4} ${hy-15} l6 -10 M${hx+12} ${hy-12} l8 -8" stroke="#4f4236" stroke-width="4" stroke-linecap="round"/>`;
return s;};
// súng máy Lewis trên giá 2 chân, nòng hướng PHẢI. p.mode='fire' => chớp lửa
props.machine_gun=(t=0,p={})=>LN('M60 -44 L36 0 M60 -44 L86 0',INK,7)+R(-120,-52,90,24,'#7a5238',5,6)+R(-40,-62,170,26,'#4a4f44',6,4)+[0,1,2,3,4].map(i=>`<path d="M${-30+i*30} -62 l0 26" stroke="#2f322b" stroke-width="3"/>`).join('')+R(130,-56,34,12,'#3a3d36',4,2)+E(10,-72,40,11,'#3a3d36',5)+E(10,-74,12,4,'#6a6f66',0)+
 (p.mode==='fire'&&Math.floor(t*14)%2===0?P('M168 -50 L198 -70 L192 -54 L222 -52 L192 -46 L198 -30Z','#ffd23f',4)+E(172,-50,8,8,'#fff6c8',0):'');
const wheatRows=(y0,c1,c2)=>{let s='';for(let r=0;r<6;r++){const y=y0+r*42+20,h=34+r*6;for(let i=-1;i<48;i++){const x=i*28+(r%2?14:0);s+=`<path d="M${x} ${y} L${x+3} ${y-h}" stroke="${c2}" stroke-width="3"/><ellipse cx="${x+3}" cy="${y-h}" rx="5" ry="11" fill="${c1}" stroke="${c2}" stroke-width="2.5"/>`;}}return s;};
const gum=(x,y,k=1)=>P(`M${x-8*k} ${y} Q${x-4*k} ${y-90*k} ${x-30*k} ${y-150*k} M${x+8*k} ${y} Q${x+6*k} ${y-100*k} ${x+30*k} ${y-170*k}`,'none',6)+LN(`M${x} ${y} Q${x+2*k} ${y-90*k} ${x-28*k} ${y-150*k} M${x} ${y-80*k} Q${x+10*k} ${y-120*k} ${x+30*k} ${y-170*k}`,'#e9e2d4',10*k)+E(x-40*k,y-165*k,60*k,30*k,'#7f9b6a',5)+E(x+40*k,y-185*k,55*k,28*k,'#8aa877',5);
backgrounds.wheat_field=()=>rect(0,0,1280,720,'#bfe3f2')+E(1080,110,50,50,'#fff1b8',4)+E(300,90,70,20,'#fff',0)+E(360,80,46,18,'#fff',0)+
 rect(0,380,1280,120,'#dcb27a')+`<path d="M0 380 L1280 380" stroke="${INK}" stroke-width="4"/>`+gum(140,430,0.9)+gum(1160,420,1.0)+
 R(780,300,150,90,'#e8dcc4',5,2)+P('M765 302 L855 250 L945 302Z','#9c3d33',5)+R(830,340,30,50,'#7a5238',4)+R(795,320,26,24,'#9fc3cf',3)+R(880,320,26,24,'#9fc3cf',3)+
 LN('M1010 390 L1030 230 M1050 390 L1030 230',INK,6)+P('M1030 230 l-34 -8 l0 16Z M1030 230 l34 -8 l0 16Z M1030 230 l-8 -34 l16 0Z M1030 230 l-8 34 l16 0Z','#c9ced4',3)+E(1030,230,8,8,'#7d848c',3)+
 rect(0,470,1280,250,'#e7c35c')+`<path d="M0 470 Q640 455 1280 470" stroke="${INK}" stroke-width="5" fill="none"/>`+wheatRows(470,'#f2d46e','#b8902e');
backgrounds.wheat_field_ruined=()=>backgrounds.wheat_field()+[[120,600,130,40],[420,660,170,46],[760,610,150,38],[1080,665,160,44],[330,530,90,22],[960,540,110,26]].map(([x,y,rx,ry])=>E(x,y,rx,ry,'#c49a52',4)+[0,1,2,3,4].map(i=>`<path d="M${x-rx*0.6+i*rx*0.3} ${y} l${14-i*7} -10" stroke="#9c7430" stroke-width="3"/>`).join('')).join('');
