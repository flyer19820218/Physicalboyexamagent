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
    def oval(x,y,w,h,bg='#fff',c=ink):
        add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{bg}" stroke="{c}" stroke-width="1.5"/>')
    def arrow(x,y,u,v,c=ink):
        import math
        a=math.atan2(v-y,u-x)
        X,Y=math.cos(a),math.sin(a)
        line(x,y,u-4*X,v-4*Y,c)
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
    elif kind=='filter':
        label(171,19,'粗鹽加水攪拌後過濾',green,15)
        path('M104 31H236L179 92V127H161V92Z',blue,2,soft)
        path('M113 34L170 89L227 34',ink,2,'#fff')
        for x,y in [(166,77),(174,77),(159,70),(169,69),(179,70),(189,60),(154,62)]:dot(x,y,gold,4)
        path('M113 111V187H227V111',ink,2)
        path('M114 151H226V186H114Z',blue,1.5,soft)
        path('M170 131q-8 13 0 13q8 0 0 -13Z',blue,1.5,blue)
        for x,y,t,u,v in [(47,53,'濾紙',127,47),(281,74,'沙粒',185,67),(275,168,'食鹽水',200,168)]:
            label(x,y,t);line(x+(24 if x<170 else -24),y-4,u,v)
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
    elif kind=='periodic':
        cols=[(1,['1 H','3 Li','11 Na','19 K']),(2,['','4 Be','12 Mg','20 Ca']),(17,['','9 F','17 Cl','35 Br']),(18,['2 He','10 Ne','18 Ar','36 Kr'])]
        for j in range(4):
            label(20,62+35*j,f'{j+1}',ink,14)
        label(20,19,'週期',ink,12)
        for j,(num,cells) in enumerate(cols):
            x=[38,98,205,265][j]
            label(x+28,19,f'第 {num} 族',ink,12)
            for i,el in enumerate(cells):
                if not el:continue
                y=39+35*i;alt=j%2
                rect(x,y,56,32,soft if alt else light,blue if alt else green,3)
                label(x+28,y+21,el,ink,14)
        for y in (95,130,165):label(180,y,'⋯',ink,20)
        label(171,192,'格內數字為原子序',green,12)
    else: raise ValueError(kind)
    return '<svg viewBox="0 0 340 196" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'
