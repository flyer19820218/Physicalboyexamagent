"""精確示意圖，圖中文字與線條在 PDF 中保持向量格式。"""
def render(kind,mode,theme):
    ink,green,blue,gold,light,soft = '#162f3c','#087053','#20659a','#a7580b','#e0f2e9','#edf4fa'
    if theme=='phys':
        green,blue,light,soft='#383aa2','#096686','#edecff','#e2f3f9'
    if mode=='student':
        green,blue,gold,light,soft='#141414','#535353','#333333','#ededed','#fafafa'
    out=[]
    add=out.append
    def label(x,y,s,c=ink,size=13,b=650):
        add(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{b}" fill="{c}">{s}</text>')
    def path(d,c=ink,width=1.7,fill='none',extra=''):
        add(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
    def line(x,y,u,v,c=ink,width=1.6):
        path(f'M{x} {y}L{u} {v}',c,width)
    def rect(x,y,w,h,bg=light,c=green,r=5):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{bg}" stroke="{c}" stroke-width="1.3"/>')
    def oval(x,y,w,h,bg='#fff',c=ink,width=1.5):
        add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{bg}" stroke="{c}" stroke-width="{width}"/>')
    def arrow(x,y,u,v,c=ink,width=1.7):
        import math
        a=math.atan2(v-y,u-x)
        X,Y=math.cos(a),math.sin(a)
        line(x,y,u-4*X,v-4*Y,c,width)
        path(f'M{u} {v}l{-8*X-3*Y} {-8*Y+3*X}l{6*Y} {-6*X}Z',c,.5,c)
    def box(x,y,w,t,alt=False):
        rect(x,y,w,30,soft if alt else light,blue if alt else green)
        label(x+w/2,y+20,t)
    def node(x,y):
        oval(x,y,3.3,3.3,green,green)
    def dash(x,y,u,v,c=ink):
        path(f'M{x} {y}L{u} {v}',c,1.15,extra='stroke-dasharray="4 3"')
    def dot(x,y,c=green,r=3):
        oval(x,y,r,r,c,c)
    def axes(x,y,rx,ty):
        arrow(x,y,rx,y);arrow(x,y,x,ty)
    def curve(pts,c=green,width=2.5):
        path('M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts),c,width)
    if kind=='ruler':
        label(170,20,'刻度尺局部放大（cm）',green,15)
        rect(16,103,309,66,light,green,2)
        for i in range(51):
            x=20+6*i
            line(x,103,x,103+(27 if i%10==0 else 20 if i%5==0 else 11),ink,1.1)
            if i%10==0:label(x,150,i//10)
        rect(92,65,204,31,soft,blue,2)
        for x,t in [(92,'1.20'),(296,'4.60')]:
            dash(x,53,x,117,gold);label(x,48,t,gold,14)
        label(194,86,'待測物',blue)
    elif kind in ('water','sinker'):
        iswood=kind=='sinker'
        for j,(x,n) in enumerate(zip([80,243],[32,50] if iswood else [30,42])):
            y=159-n*2.45
            path(f'M{x-32} {y-5}Q{x} {y+5} {x+32} {y-5} V159H{x-32}Z',blue,1.3,soft)
            path(f'M{x-37} 19h5V159h64V19h5',ink,2)
            rect(x-41,159,82,6,light,ink,2)
            for m in range(10,56,2):
                yy=159-m*2.45
                line(x-32,yy,x-(19 if m%10==0 else 26),yy,ink,1)
                if m%10==0:label(x-48,yy+4,m,ink,11)
            dash(x-20,y,x+48,y,gold);label(x+62,y+4,str(n),gold)
            if iswood:
                if j:
                    rect(x-15,64,32,46,light,green,2)
                    line(x,110,x,129);line(x-15,87,x+17,87)
                    label(x,81,'木',green)
                else:path(f'M{x} 130q-18 -26 4 -26q13 0 2 26',ink,1.45)
                oval(x,142,14,13,'#657784',ink)
            elif j:path(f'M{x-15} 128l19 -17 17 8 1 25 -13 13 -21 -5Z',ink,2,'#afc1cf')
            label(x,184,f'{n}.0 mL',blue,14)
        arrow(147,108,178,108,green)
    elif kind=='density':
        label(67,15,'質量 M（g）',green)
        axes(42,155,313,22);label(248,190,'體積 V（cm³）',blue)
        for i in range(1,6):
            x=42+i*46;dash(x,155,x,30,'#c8cfda');label(x,171,i)
        for i in range(1,4):
            y=155-40*i;dash(42,y,290,y,'#c8cfda');label(25,y+4,4*i)
        label(28,170,0)
        for y,c,t in [(35,green,'甲'),(75,blue,'乙')]:
            line(42,155,226,y,c,2.8);dot(226,y,c);label(259,y+5,t,c,15)
    elif kind=='particles':
        for j,(t,pos) in enumerate([('氧氣',0),('純水',1),('混合物',2)]):
            x=58+j*111
            rect(x-50,27,100,127,soft,blue,8)
            for k in range(4):
                u=x-22+(k%2)*44;z=63+57*(k//2)
                if pos==0 or (pos==2 and k%3==0):
                    oval(u-9,z,9,9,green,ink);oval(u+9,z,9,9,green,ink)
                else:
                    oval(u,z-5,10,10,green,ink)
                    for e in [-1,1]:oval(u+10*e,z+5,6,6,'#fff',ink)
            label(x,176,t,green,14)
        label(170,16,'深色大球代表氧，白色小球代表氫',ink,12)
    elif kind=='salt':
        # 與原講稿第 66 頁及 concerntration_1 第四分頁的實驗次序對應。
        rim,water,sand,glass='#285873','#c4e8f8','#986338','#eaf5fc'
        def leader(x,y,u,v):
            line(x,y,u,v,ink,1.25)
        def rod(x,y,u,v):
            line(x,y,u,v,rim,6)
            line(x,y,u,v,'#e8f6ff',3)
        def grains(x,y,scale=1):
            for dx,dy in [(-13,0),(-7,0),(-1,0),(5,0),(11,0),(-9,-5),(-3,-5),(3,-5),(8,-5),(-2,-10),(4,-10)]:
                oval(x+dx*scale,y+dy*scale,2.6*scale,2.2*scale,sand,'#694428',.75)
        # 濾紙準備。只撕去外層一角，展開後一側一層、另一側三層。
        rect(1,1,998,54,soft,'#b6ced5',6)
        label(54,34,'摺濾紙',green,18,750)
        line(103,10,103,45,'#abc3cc',1.25)
        oval(142,28,19,19,'#ffffff',rim)
        dash(123,28,161,28,blue)
        label(191,34,'對摺',ink,16)
        path('M258 15H302 A22 22 0 0 1 258 15Z',rim,1.8,'#ffffff')
        dash(280,15,280,37,blue)
        label(342,34,'再對摺',ink,16)
        path('M424 12H455 A31 31 0 0 1 424 43Z',rim,1.6,'#ffffff')
        path('M424 12H449L448 17L452 21A31 31 0 0 1 424 43Z',rim,1.3,'#f6fcff')
        path('M458 13L465 12L463 20Z',gold,1.2,'#f9ddad')
        label(519,34,'撕單層一角',ink,16)
        path('M619 16L641 46L663 16Z',rim,1.8,'#ffffff')
        oval(641,16,22,7,'#ffffff',rim)
        path('M621 18L639 41L628 21Z',rim,1.3,water)
        label(729,24,'撐成圓錐',ink,16)
        label(729,43,'一層與三層',green,15)
        path('M829 11H883L859 35V47H853V35Z',rim,1.6,glass)
        path('M836 15L856 34L876 15Z',green,1.4,'#ffffff')
        label(936,24,'放入漏斗',ink,16)
        label(936,43,'潤濕貼合',green,15)
        for a in [220,383,573,789]:
            arrow(a,28,a+24,28,green)
        for x in (205,534,796):
            line(x,103,x,249,'#bdcfd5',1.2)
            arrow(x-13,77,x+13,77,green,2.1)
        for x,title in [(102,'1　加水溶解'),(370,'2　沿棒過濾'),(665,'3　加熱蒸發'),(898,'4　冷卻收集')]:
            label(x,83,title,green,19,750)

        # 溶解後靜置。玻璃棒下端浸入水中，未溶的細砂留在底部。
        path('M47 132L56 140V236Q56 243 64 243H142Q150 243 150 235V132Z',rim,2,glass)
        path('M57 168H149V235Q149 242 142 242H64Q57 242 57 235Z',blue,1.4,water)
        for y in [148,161,174,187]:
            line(57,y,65,y,rim,1.2)
        rod(83,222,125,102)
        path('M81 149Q105 165 133 148',green,1.8)
        path('M122 148L134 147L129 155Z',green,1,green)
        label(59,112,'玻璃棒',ink,15)
        leader(85,109,119,113)
        for x in [74,104,134]:
            grains(x,238,.95)
        label(120,205,'食鹽水',blue,15)
        label(25,223,'細砂',sand,15)
        leader(43,221,71,234)

        # 漏斗由鐵環支撐。下管斜口最長端貼在接收燒杯左側內壁，下方才是液面。
        line(475,102,475,246,'#526573',4)
        rect(450,243,60,6,'#869bac',ink,2)
        line(404,167,475,167,ink,3.8)
        rect(469,162,12,10,'#aec1c9',ink,2)
        path('M374 195V240Q374 247 381 247H436Q443 247 443 240V199L450 195',rim,2,glass)
        path('M375 220H442V241Q442 246 436 246H381Q375 246 375 241Z',blue,1.4,water)
        line(376.5,208,376.5,220,blue,2.5)
        label(409,239,'濾液',ink,15)
        path('M333 146H427L385 187V203L375 210V187Z',rim,1.9,glass)
        path('M342 151L380 185L418 151Z',green,1.6,'#ffffff')
        path('M344 151L380 183L348 151Z',green,1.1,light)
        path('M355 160H405L380 183Z',blue,1.1,water)
        grains(380,176,.52)
        path('M354 166Q380 172 406 166',ink,2.1)
        # 傾倒杯的杯嘴與玻璃棒接觸於 (343,135)，液面水平，液流由嘴沿棒至三層側。
        path('M350 110L297 88L282 122L334 144L343 135Z',rim,1.9,glass)
        path('M312.8 135H343L334 144Z',blue,1.2,water)
        rod(324,105,366,171.3)
        line(341,136,361,167,blue,2.5)
        label(405,111,'玻璃棒',ink,15)
        leader(378,108,333,119)
        label(256,113,'杯嘴',ink,14)
        leader(264,118,278,146)
        line(278,146,342,135,ink,1.15)
        label(274,166,'濾紙',ink,15)
        leader(295,161,345,153)
        label(293,206,'漏斗頸貼內壁',ink,15)
        leader(342,202,374,210)
        label(301,236,'液面低於紙緣',ink,15)

        # 倒置漏斗上端開口，蒸發皿置於網上，熱源位於正下方。
        for x,offset in [(594,-15),(688,15),(641,0)]:
            line(x,172,x+offset,245,'#465561',3.5)
        rect(578,169,127,6,'#adbcc4',ink,1.5)
        for x in range(580,701,6):
            line(x,174,x+4,170,ink,.8)
        path('M586 137H694Q683 168 649 169H631Q597 168 586 137Z',ink,2,'#ffffff')
        path('M594 148H686Q674 167 641 167Q608 167 594 148Z',blue,1.4,water)
        path('M601 136L635 109V94M645 94V109L679 136',rim,2)
        line(601,136,679,136,rim,1.8)
        for x in [630,650]:
            path(f'M{x} 131q-6 -6 0 -11',blue,1.4)
        path('M641 106Q637 102 642 98Q645 94 643 91',blue,1.6)
        label(739,110,'倒置漏斗',ink,15)
        leader(702,106,650,114)
        label(747,151,'蒸發皿',ink,15)
        leader(718,148,688,149)
        label(744,192,'陶瓷纖維網',ink,14.3)
        leader(702,186,688,173)
        path('M633 209L619 220Q610 230 621 244H661Q672 230 663 220L649 209Z',rim,1.9,'#ffffff')
        path('M618 227H664Q666 235 660 242H622Q616 235 618 227Z',blue,1.2,water)
        rect(632,203,18,8,light,ink,2)
        line(641,204,641,197,ink,3)
        path('M641 202Q626 196 642 177Q640 185 648 191Q652 199 641 202Z',gold,1.4,'#ffca64')
        label(744,234,'酒精燈',ink,15)
        leader(717,230,665,230)
        # 對照濾紙與蒸發皿兩處固體，方形鹽晶在皿底。
        oval(847,130,42,28,'#ffffff',rim,1.8)
        path('M808 129L835 136L853 104',rim,1.2)
        grains(846,139,1.3)
        label(943,125,'濾紙上',ink,15)
        label(943,146,'細砂',sand,16)
        path('M827 180H973Q959 215 909 215H891Q841 215 827 180Z',ink,2,'#ffffff')
        for x,y in [(855,185),(867,191),(875,183),(878,198),(889,191),(902,194),(910,184),(924,191),(937,184),(898,184),(913,198),(888,201)]:
            rect(x,y,9,8,'#e7eff7',rim,1)
        label(900,239,'蒸發皿中的食鹽',blue,16)
        return '<svg class="salt-flow" viewBox="0 0 1000 255" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'
    elif kind=='solubility':
        axes(44,153,310,28);label(136,16,'溶解度（g／100 g 水）',green)
        for n in [20,40,60,80]:
            x=44+3*n;label(x,169,n);dash(x,153,x,37,'#c9cfd5')
        for n in [10,20,30,40,50]:
            y=153-n*2.3;label(26,y+4,n);dash(44,y,290,y,'#c9cfd5')
        curve([(44,130),(104,107),(164,84),(224,61),(284,38)])
        for x,y in [(104,107),(224,61)]:
            dash(44,y,x,y,blue);dash(x,y,x,153,blue);dot(x,y,gold,3.3)
        label(291,31,'甲',green);label(243,190,'溫度（℃）')
    elif kind in ('types','waveaxes','tones'):
        import math
        def sine(x,y,w,a,n,c=green,overtone=False):
            pts=[]
            for i in range(201):
                z=i/200*2*math.pi*n
                h=math.sin(z)
                if overtone:h=(h+.46*math.sin(3*z))/.99
                pts.append((x+w*i/200,y-a*h))
            curve(pts,c,2)
        if kind=='types':
            label(73,18,'橫波｜上下振動',green)
            label(73,114,'縱波｜左右振動',blue)
            for y in (17,112):
                arrow(187,y-4,316,y-4)
                label(253,y-10+3,'傳播方向',ink,11)
            dash(22,61,318,61);sine(22,61,296,26,2.5)
            dot(140.4,61,gold,3.5);arrow(140.4,61,140.4,29,gold);arrow(140.4,61,140.4,93,gold)
            for i in range(57):
                x=23+5.2*i-11*math.sin(i*math.pi/10)
                line(x,134,x,161,blue,1.7)
            arrow(127,175,98,175,gold);arrow(127,175,156,175,gold)
            label(23,182,'密部');label(75,182,'疏部')
        elif kind=='waveaxes':
            for y,t,c,z in [(60,'位置（m）',green,'4 m'),(155,'時間（s）',blue,'0.5 s')]:
                arrow(28,y,327,y);sine(30,y,272,24,2,c)
                label(52,y-38,'位移（cm）',c,12)
                for h in [-2,0,2]:
                    label(14,y-h*12+4,h,ink,11)
                    line(25,y-h*12,31,y-h*12)
                line(28,y-29,28,y+26)
                for x in (64,200):dash(x,y-34,x,y)
                arrow(108,y-31,64,y-31,c);arrow(158,y-31,200,y-31,c);label(133,y-28,z,c)
                label(284,y-13,t,c,12)
                if c==green:
                    dash(64,y-24,106,y-24,gold)
                    arrow(102,y,102,y-24,gold);label(114,y-11,'A',gold,12)
        else:
            for i,t in enumerate('甲乙丙丁'):
                y=24+42*i;label(19,y+5,t,ink,15)
                dash(44,y,319,y);sine(44,y,271,17 if i==1 else 10,6 if i==2 else 3,green if i%2==0 else blue,i==3)
            arrow(43,182,218,182);label(277,187,'相同時間',blue)
    elif kind=='echo':
        rect(8,49,324,125,soft,soft)
        line(8,49,332,49,blue,2)
        path('M119 36H220L205 59H134Z',ink,2,light)
        rect(146,14,44,22,'#fff',ink,2)
        for x in [152,167,182]:rect(x,19,5,9,blue,blue,0)
        line(10,174,331,174,ink,4)
        for x in range(21,331,13):line(x,176,x-8,184,ink,1)
        arrow(163,61,163,171,green);arrow(175,171,175,61,blue)
        label(102,112,'去程 0.20 s',green);label(241,112,'回程 0.20 s',blue)
        label(47,161,'海床');label(264,36,'測深船')
    elif kind=='pin':
        # 物距 180、像距 120，倍率 2/3
        line(200,16,200,95,ink,5);line(200,101,200,180,ink,5)
        line(320,20,320,177,blue,4)
        for a,b,c in [(38,138,green),(158,58,gold)]:
            arrow(20,a,110,(98+a)/2,c);line(110,(98+a)/2,260,(98+b)/2,c)
            arrow(260,(98+b)/2,320,b,c)
        arrow(20,158,20,38,ink);arrow(320,58,320,138,ink)
        label(39,187,'物體');label(157,21,'小孔');label(266,187,'倒立實像',blue)
        label(71,33,'上端',green);label(271,159,'上端的像',green)
    elif kind=='mirror':
        line(13,143,326,143,blue,4)
        for x in range(27,326,13):line(x,146,x-7,154,blue,1)
        dash(170,15,170,143);label(170,12,'法線',ink,12)
        arrow(19,55.82,170,143,green);arrow(170,143,321,55.82,gold)
        path('M126.7 118A50 50 0 0 1 170 93',green)
        path('M170 93A50 50 0 0 1 213.3 118',gold)
        label(130,84,'60°',green);label(207,84,'60°',gold)
        label(60,44,'入射光',green);label(275,44,'反射光',gold)
        label(66,131,'30°');label(170,179,'入射點');label(288,179,'平面鏡',blue)
    elif kind=='refract':
        rect(8,93,324,98,soft,soft)
        line(8,93,332,93,blue,2);dash(162,14,162,187);label(187,20,'法線')
        # 入射角約 53.1 度，折射角約 36.9 度，sin(i)/sin(r) = 4/3。
        arrow(62,18,162,93,green);arrow(162,93,231,185,gold)
        dash(162,93,282,183)
        path('M130 69A40 40 0 0 1 162 53',green)
        path('M186 125A40 40 0 0 1 162 133',gold)
        label(129,40,'入射角',green,12);label(184,160,'折射角',gold,12)
        label(39,80,'空氣');label(39,118,'水');label(291,112,'原方向',ink,12);line(289,118,256,161)
    elif kind=='lens':
        # 焦距 50，物距 140，像距 700/9，物高 63，倒像高 35。
        x=165;z=x+700/9
        line(8,108,333,108)
        path('M165 12Q132 101 165 190Q198 101 165 12Z',blue,1.8,soft)
        for a,t in [(65,'2F'),(115,'F'),(215,'F'),(265,'2F')]:
            dot(a,108,ink,2.2);label(a,126 if a<165 else 100,t,ink,12)
        arrow(25,108,25,45,ink);arrow(z,108,z,143,ink)
        line(25,45,x,45,green,2);arrow(54,45,99,45,green)
        line(x,45,z+22,143+22*1.26,green,2);arrow(x,45,195,82.8,green)
        line(25,45,z+44,143+44*.45,gold,1.9);arrow(52,57.15,98,77.85,gold)
        arrow(178,113.85,209,127.8,gold)
        label(30,30,'物體');label(225,185,'倒立實像',green)
        label(262,25,'凸透鏡',blue);line(235,23,174,28,blue)
    elif kind=='concave':
        # 薄凹透鏡中心 (183,112)。|f|=75、u=150、物高 60，虛像距 50、高 20。
        # 平行光反向延長通過近焦點，瞄準遠焦點的光折射後平行主軸。
        cx,cy,f,u,h = 183,112,75,150,60
        obj,top = cx-u,cy-h
        ix,iy = cx-u*f/(u+f),cy-h*f/(u+f)
        line(8,cy,332,cy,ink,1.5)
        path('M166 34 H200 Q174 112 200 190 H166 Q192 112 166 34 Z',blue,1.6,soft)
        for a in (cx-f,cx+f):
            dot(a,cy,ink,2.4)
            label(a,cy+16,'F',ink,13)
        label(307,cy+16,'主軸',ink,12)
        # 在右側焦點前的短點線只表示第二道入射光瞄準的方向。
        path(f'M{cx} {iy} L{cx+f} {cy}','#667987',1.2,extra='stroke-dasharray="1 3"')
        path(f'M{cx} {top}L{cx-f} {cy}',green,1.8,extra='stroke-dasharray="5 3"')
        path(f'M{cx} {iy}H{ix-15}',gold,1.8,extra='stroke-dasharray="5 3"')
        line(obj,top,cx,top,green,2)
        arrow(67,top,104,top,green,2)
        arrow(cx,top,cx+52,top-h*52/f,green,2)
        line(obj,top,cx,iy,gold,2)
        arrow(obj+36,top+36*h/(u+f),obj+81,top+81*h/(u+f),gold,2)
        arrow(cx,iy,323,iy,gold,2)
        arrow(obj,cy,obj,top,ink,2.5)
        label(34,37,'物體',ink,14)
        arrow(ix,cy,ix,iy,green,2.7)
        dot(ix,iy,green,2.3)
        line(ix,cy+5,ix,141,green,1.1)
        label(124,157,'正立縮小虛像',green,14)
        label(112,25,'凹透鏡',blue,14)
        line(137,22,166,34,blue,1.2)
        label(281,78,'折射光',gold,13)
        label(276,157,'物體同側',ink,13)
        label(276,175,'焦點與透鏡之間',ink,12)
    elif kind=='scales':
        label(166,16,'同一溫度，對照兩種刻度',green,14)
        for x,unit,ns in [(97,'℃',[0,30,100]),(243,'℉',[32,86,212])]:
            rect(x-7,29,14,131,soft,ink,7)
            line(x,119,x,166,gold,6)
            oval(x,166,11,11,gold,ink)
            for j in range(11):
                y=155-12*j
                line(x-7,y,x-15,y)
                if j in (0,3,10):
                    label(x-45 if x<170 else x+47,y+5,str(ns[[0,3,10].index(j)])+unit,ink,13)
        for y,t in [(35,'沸點'),(119,'測量值'),(155,'冰點')]:
            dash(108,y,224,y,blue);label(166,y-5,t,blue,12)
    elif kind=='flask':
        path('M109 43V152Q109 179 136 179H202Q230 179 230 152V43Z',ink,2,light)
        path('M128 40V144Q128 159 143 159H195Q211 159 211 144V40Z',blue,3,'#fff')
        path('M130 78V144Q130 157 143 157H195Q209 157 209 144V78Z',gold,1.3,'#fff2d3')
        rect(101,17,137,26,soft,ink,7)
        for x,y,t,u,v in [(48,33,'隔熱瓶蓋',115,30),(280,77,'真空夾層',219,72),(279,138,'反光層',211,137),(51,117,'雙層瓶壁',109,115)]:
            label(x,y,t);line(x+(30 if x<170 else -30),y-4,u,v)
            dot(u,v,green,2)
        label(169,122,'熱水',gold,15)
    elif kind=='specific':
        axes(49,155,316,24);label(57,15,'溫度（℃）')
        for j in range(6):
            y=155-23*j
            label(30,y+5,j*10)
            if j>0:dash(50,y,271,y,'#ced6e0')
        dash(271,40,271,155)
        for y,c,t in [(40,green,'甲'),(74.5,blue,'乙')]:
            line(49,109,271,y,c,3);dot(271,y,c);label(295,y+5,t,c,15)
        dash(49,74.5,271,74.5,blue);label(30,79,35,blue,11)
        label(271,171,'600');label(226,190,'吸熱量 H（cal）',ink)
    elif kind=='phase':
        axes(41,154,323,21);label(60,14,'溫度（℃）')
        for y,n in [(130,0),(43,100)]:
            dash(41,y,305,y,'#929db5');label(23,y+4,n)
        pts=[(41,149),(72,130),(120,130),(193,43),(269,43),(305,20)]
        for i,(x,y) in enumerate(pts[:-1]):
            u,v=pts[i+1];c=green if i%2==0 else gold
            line(x,y,u,v,c,3);label((x+u)/2-6*(i%2==0)+(7 if i==0 else 0),(y+v)/2-(17 if i==0 else 9),'甲乙丙丁戊'[i],c,14)
            if i:dash(x,y+3,x,152,blue)
        label(170,175,'加熱時間 →',blue,13)
        label(170,192,'示意圖，各段時間未按比例繪製',ink,11.5)
    elif kind=='scatter':
        label(164,18,'帶正電的粒子射向薄金箔',green,14)
        rect(166,30,9,131,'#ffedc8',gold,1)
        for y in [38,55,113,135,154]:
            arrow(17,y,318,y,blue)
        arrow(17,78,161,78,gold)
        path('M161 78Q175 77 153 66',gold,2)
        arrow(153,66,107,29,gold)
        arrow(17,96,154,96,gold);path('M154 96 Q176 96 186 106',gold,2)
        arrow(186,106,247,160,gold)
        label(170,181,'多數直行，少數大幅偏轉（示意）',ink,13)
    elif kind=='atom':
        rect(86,28,161,127,soft,green,14)
        label(114,74,'23',gold,25);label(114,123,'11',blue,25)
        label(185,117,'Na',green,68,660)
        label(40,54,'質量數',gold);arrow(47,65,94,65,gold)
        label(39,133,'原子序',blue);arrow(44,115,94,115,blue)
        label(289,76,'元素符號',green);arrow(294,92,229,92,green)
        label(165,181,'鈉原子的表示法',ink,14)
    else: raise ValueError(kind)
    return '<svg viewBox="0 0 340 196" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'


# 依原子序編排。名稱採臺灣用字，鑭系和錒系由主表第六、第七週期展開。
PERIODS = (
    'H氫 He氦',
    'Li鋰 Be鈹 B硼 C碳 N氮 O氧 F氟 Ne氖',
    'Na鈉 Mg鎂 Al鋁 Si矽 P磷 S硫 Cl氯 Ar氬',
    'K鉀 Ca鈣 Sc鈧 Ti鈦 V釩 Cr鉻 Mn錳 Fe鐵 Co鈷 Ni鎳 Cu銅 Zn鋅 Ga鎵 Ge鍺 As砷 Se硒 Br溴 Kr氪',
    'Rb銣 Sr鍶 Y釔 Zr鋯 Nb鈮 Mo鉬 Tc鎝 Ru釕 Rh銠 Pd鈀 Ag銀 Cd鎘 In銦 Sn錫 Sb銻 Te碲 I碘 Xe氙',
    'Cs銫 Ba鋇 La鑭 Ce鈰 Pr鐠 Nd釹 Pm鉕 Sm釤 Eu銪 Gd釓 Tb鋱 Dy鏑 Ho鈥 Er鉺 Tm銩 Yb鐿 Lu鎦 '
    'Hf鉿 Ta鉭 W鎢 Re錸 Os鋨 Ir銥 Pt鉑 Au金 Hg汞 Tl鉈 Pb鉛 Bi鉍 Po釙 At砈 Rn氡',
    'Fr鍅 Ra鐳 Ac錒 Th釷 Pa鏷 U鈾 Np錼 Pu鈽 Am鋂 Cm鋦 Bk鉳 Cf鉲 Es鑀 Fm鐨 Md鍆 No鍩 Lr鐒 '
    'Rf鑪 Db𨧀 Sg𨭎 Bh𨨏 Hs𨭆 Mt䥑 Ds鐽 Rg錀 Cn鎶 Nh鉨 Fl鈇 Mc鏌 Lv鉝 Ts鿬 Og鿫',
)


def periodic_table(mode, poster=False):
    """主表 18 族、7 週期。格內左上原子序、左下符號、右側中文名。"""
    ink, secondary, border = '#102b38', '#395667', '#90a6b0'
    colors = {1:('#00654f','#d7f4e8'), 2:('#14558b','#dfedfc'),
              17:('#99440d','#ffecd1'), 18:('#604291','#eee8fb')}
    if mode == 'student':
        ink, secondary, border = '#111111', '#232323', '#737373'
        colors = {g:('#202020', '#efefef') for g in colors}
    white = '#ffffff'
    light = '#eff5f7' if mode == 'teacher' else '#f8f8f8'
    step = 49 if poster else 35
    first = 28 if poster else 22
    gap = 15 if poster else 9
    height = first + 9*step + gap + 1
    out = [f'<svg class="periodic-chart" role="img" aria-label="元素週期表，原子序 1 至 118" viewBox="0 0 934 {height}" xmlns="http://www.w3.org/2000/svg">']
    def txt(x, y, value, size, color=ink, weight=650, align="middle", latin=False):
        font = ' font-family="Arial, Helvetica, sans-serif"' if latin else ''
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}"{font}>{value}</text>')
    def box(x,y,w,h,fill,stroke,width=1):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2.6" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')
    def xpos(group):
        return 34+50*(group-1)
    def ypos(period):
        return first+(period-1)*step+(gap if period>7 else 0)
    txt(16,first-6,'週期',13,secondary)
    for g in range(1,19):
        fg=colors.get(g,(secondary,))[0]
        txt(xpos(g)+24,first-6,str(g),17 if poster else 15,fg,700,latin=True)
    for p in range(1,8):
        txt(16,ypos(p)+step/2+5,str(p),18 if poster else 16,secondary,700,latin=True)

    # 第一至三週期中間的空位用來示範讀法及常見離子，不遮住任何元素。
    y=first+step/2+5
    txt(110,y,'讀表',17 if poster else 15,secondary,750)
    txt(145,y,'上方數字是族別，左側數字是週期。格內左上是原子序，左下是符號。',14.8 if poster else 14.6,ink,600,'start')
    txt(748,y,'氫在第 1 族，屬於非金屬。',15.8 if poster else 14.3,colors[1][0],700)
    groups = [(1,'鹼金屬','Li⁺、Na⁺、K⁺'), (17,'鹵素','F⁻、Cl⁻、Br⁻'),
              (2,'鹼土金屬','Mg²⁺、Ca²⁺'), (18,'鈍氣','He、Ne、Ar')]
    for k,(group,name,examples) in enumerate(groups):
        x=145+(k%2)*243
        y=ypos(2+k//2)+(step-26)/2
        fg,bg=colors[group]
        box(x,y,59,24,bg,fg,1.1)
        txt(x+29.5,y+17,f'{group} 族',15,fg,700)
        txt(x+67,y+17,name,15.8 if poster else 14.6,fg,700,'start')
        txt(x+138,y+17,examples,15.5 if poster else 14.5,ink,600,'start')

    for i,(name,period,start) in enumerate([('鑭系',6,57),('錒系',7,89)]):
        y=ypos(period)
        x=xpos(3)
        box(x,y,47.7,step-2.4,light,secondary)
        txt(x+24,y+step*.45,name,15 if poster else 13.5,secondary)
        txt(x+24,y+step*.86,f'{start}–{start+14}',13.2 if poster else 12,secondary,650,latin=True)
        y=ypos(8+i)
        box(2,y,179,step-2.4,light,border)
        txt(92,y+step/2+4.5,f'{name}元素　　第 {period} 週期',16 if poster else 14.6,secondary)

    z=0
    for period,row in enumerate(PERIODS,1):
        atoms=row.split()
        assert len(atoms)==(2,8,8,18,18,32,32)[period-1]
        for slot,atom in enumerate(atoms,1):
            z+=1
            display=period
            group=slot
            if period==1 and slot==2:
                group=18
            elif period in (2,3) and slot>2:
                group=slot+10
            elif period>=6:
                if 3<=slot<=17:
                    display=period+2
                    group=slot+1
                elif slot>17:
                    group=slot-14
            special=group in colors and display<=7 and z!=1
            fg,bg=colors[group] if special else (border,light if display>7 else white)
            x,y=xpos(group),ypos(display)
            out.append(f'<g data-z="{z}" data-period="{period}" data-column="{group}">')
            box(x,y,47.7,step-2.4,bg,fg,1.4 if special else 1.05)
            txt(x+12,y+(17 if poster else 12.9),z,15.3 if poster else 13,fg if special else secondary,600,latin=True)
            txt(x+12,y+(37 if poster else 28.8),atom[:-1],16.8 if poster else 15.4,ink,700,latin=True)
            txt(x+35.2,y+(31 if poster else 23.6),atom[-1],22.2 if poster else 20.4,ink,600)
            out.append('</g>')
    assert z==118
    return ''.join(out)+'</svg>'


def lens_practice(concave):
    """兩張圖同尺度，實物都放在 3f，供學生用直尺作圖。"""
    title = '凹透鏡' if concave else '凸透鏡'
    seq = '乙' if concave else '甲'
    lens = ('M336 12 H376 Q344 98 376 184 H336 Q368 98 336 12 Z' if concave
            else 'M356 12 Q316 98 356 184 Q396 98 356 12 Z')
    points = ''.join(
        f'<circle cx="{356+92*i}" cy="98" r="2.8" fill="#1d2832"/>'
        f'<text x="{356+92*i}" y="117" text-anchor="middle" font-size="14" font-weight="650">{name}</text>'
        for i,name in [(-2,'2F'),(-1,'F'),(1,'F'),(2,'2F')])
    tip = ('先畫平行主軸及瞄準右焦點的兩條入射光。用虛線將折射光向左延長，找出像的位置。'
           if concave else '從物體頂端畫兩條光線，一條平行主軸，另一條通過透鏡中心。補上折射光、箭頭和像。')
    prompt = ('兩圖的物距相同。換成凹透鏡後，像與物在同側或異側？紙屏能接到清晰的像嗎？'
              if concave else '像在透鏡的哪一側？請寫出像的正倒、大小及虛實，並標出像的位置。')
    return f"""<div class="slide bio-lesson lens-practice">
        <div class="slide-hdr"><div class="slide-hdr-left"><span class="slide-num">{seq}</span>
        <span class="slide-title">{title}作圖練習</span></div><span class="badge-tag">物距為焦距大小的 3 倍</span></div>
        <div class="slide-content"><div class="lead-line">{tip}</div>
        <svg viewBox="0 0 714 192" width="100%" aria-label="{title}空白作圖練習" xmlns="http://www.w3.org/2000/svg">
        <path d="M12 98 H702" stroke="#29333d" stroke-width="1.5"/>
        <path d="{lens}" stroke="#3d4651" stroke-width="1.8" fill="#edf0f3" fill-opacity=".68"/>
        <path d="M80 98V47" stroke="#162633" stroke-width="3"/>
        <path d="M80 39L74 51H86Z" fill="#162633"/>
        <text x="80" y="29" text-anchor="middle" font-size="14" font-weight="650">物體</text>
        <circle cx="356" cy="98" r="2.8" fill="#172333"/>{points}
        <text x="677" y="117" text-anchor="middle" font-size="14">主軸</text>
        </svg>
        <div class="think-box"><div class="think-label">判讀</div>
        <div class="think-body"><div class="think-q">{prompt}</div><div class="think-write-line"></div></div></div>
        </div></div>"""


def periodic_sheet():
    """可單獨列印的橫式 A4 週期表，與 C02 第六張共用資料。"""
    return ('''<!doctype html><html lang="zh-Hant"><meta charset="UTF-8"><title>元素週期表｜物理男孩・自然第三冊</title><style>
@page { size:A4 landscape; margin:0}
* {box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body {margin:0;font-family:"PingFang TC","Noto Sans TC",sans-serif;color:#102b38}
main {width:297mm;height:209.6mm;padding:8.5mm 9mm 8mm;display:flex;flex-direction:column}
header {display:flex;justify-content:space-between;align-items:center;border-bottom:2.5px solid #126553;padding:0 3px 10px}
h1 {letter-spacing:.09em;font-size:35px;line-height:1.2;margin:0}
h2 {font-size:14px;letter-spacing:.06em;color:#136355;margin:0 0 5px}
.head b {font-size:20px;color:#086152;}
.head {text-align:right;font-size:16px;line-height:1.65;font-weight:550}
svg{margin:9px 0 13px;display:block;flex:none;width:100%}
footer{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:auto;padding:10px 2px 0;border-top:1.5px solid #89a6ad}
article {font-size:16px;font-weight:500;line-height:1.65}
article strong {padding-right:12px;color:#096553;font-size:17px;}
</style>
<main><header><div><h2>物理男孩　／　自然第三冊　 C02</h2><h1>元素週期表</h1></div>
<div class="head"><b>橫列是週期，直行是族</b><br>118 種元素依原子序排列。同族元素的化學性質通常相似。</div></header>'''
+periodic_table('teacher',poster=True)+'''
<footer><article><strong>從符號找元素</strong>Na 是鈉，原子序 11，位於第 3 週期、第 1 族。鈉原子有 11 個質子，形成 Na⁺ 時，質子數不變。</article>
<article><strong>從位置找元素</strong>沿氯所在的第 17 族往下找，與銣所在的第 5 週期交會的是碘（I），原子序為 53。</article></footer></main></html>''')
