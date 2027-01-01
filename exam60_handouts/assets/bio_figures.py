"""精確示意圖，圖中文字與線條在 PDF 中保持向量格式。"""
def render(kind,mode):
    ink,green,blue,gold,light,soft = '#162f3c','#087053','#20659a','#a7580b','#e0f2e9','#edf4fa'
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
    def cell(x,y,count):
        oval(x,y,23,23,soft,blue)
        for j in range(count):
            dx=x+(j-(count-1)/2)*8
            h=11 if j<count/2 else 6
            line(dx,y-h,dx,y+h,green if j%2==0 else blue,4)
    def node(x,y):
        oval(x,y,3.3,3.3,green,green)
    if kind=='division':
        label(170,17,'以體細胞有兩對染色體為例',green,14)
        for y,txt,n in [(58,'細胞分裂',2),(144,'減數分裂',4)]:
            label(38,y+4,txt);cell(101,y,4);arrow(128,y,141 if n==4 else 186,y)
            for j in range(n):cell(240+(j-(n-1)/2)*49,y,4 if n==2 else 2)
        label(240,100,'每個細胞仍有兩對',blue,12)
        label(245,186,'各有一長、一短',blue,12)
    elif kind=='flower':
        # 胚珠在子房內。花粉管從柱頭沿花柱進入胚珠。
        for dx in (-1,1):
            add(f'<g transform="translate(166 0) scale({dx} 1)">')
            path('M0 159 Q-76 133 -70 61 Q-29 71 0 153Z',blue,1.4,soft)
            path('M-8 164 Q-56 171 -77 142 Q-41 143 -8 164',green,1.6,light)
            path('M-20 146 Q-44 116 -42 76',green,2.6)
            oval(-42,69,8,16,'#fbe6b0',gold);add('</g>')
        path('M159 184 V156 H173 V184',green,2,light)
        path('M160 46 C161 100 158 97 145 117 C124 171 207 171 187 117 C174 97 171 100 172 46Z',green,2,light)
        oval(166,44,18,6,light,green)
        oval(166,134,12,15,'#fff',green)
        for x in [155,165,175]:oval(x,34,4,4,'#ffe8a3',gold)
        path('M165 38Q169 70 165 103Q143 121 160 134',gold,2.4)
        for x,y,u,v,s in [(83,30,150,43,'柱頭'),(81,75,113,68,'花藥'),(81,127,139,127,'子房'),(250,47,180,34,'花粉'),(250,82,171,82,'花粉管'),(250,134,180,134,'胚珠')]:
            line(x,y,u,v);label(x-21 if x<100 else x+24,y+4,s)
    elif kind=='punnett':
        label(170,20,'Aa × Aa　配子隨機組合',green,15)
        for j,t in enumerate('Aa'):
            label(151+j*77,46,t,blue,17);label(85,86+j*60,t,blue,17)
        for j,t in enumerate(['AA','Aa','Aa','aa']):
            x=115+j%2*77;y=54+(j//2)*60
            rect(x,y,71,55,light if j<3 else '#fff',green if j<3 else blue)
            label(x+36,y+24,t,ink,18)
            label(x+36,y+44,'顯性' if j<3 else '隱性',ink,12)
        label(170,189,'每一格的機率相同',blue,12)
    elif kind=='family':
        label(170,22,'空白為顯性，實心為隱性',green,14)
        rect(80,41,32,32,'white',ink,0);oval(244,57,17,17)
        line(112,57,227,57);line(170,57,170,98);line(96,98,244,98)
        for x in [96,244]:line(x,98,x,121)
        oval(96,138,17,17,ink);rect(228,122,32,32,'white',ink,0)
        label(96,179,'女兒',blue);label(244,179,'兒子',blue)
    elif kind=='strata':
        label(170,19,'沉積連續，岩層未倒轉',green,14)
        for i,(s,t) in enumerate([('丙','哺乳類足跡'),('乙','恐龍骨骼'),('甲','三葉蟲')]):
            y=34+i*46
            rect(44,y,231,45,[soft,'#fff',light][i],ink,0)
            label(65,y+27,s);label(202,y+27,t)
            if i==0:
                oval(111,63,9,6,blue,blue)
                for a,b in [(99,53),(107,48),(115,48),(122,54)]:oval(a,b,2.5,3,blue,blue)
            elif i==1:
                path('M91 97 Q83 86 94 88 Q101 84 101 97 L122 102 Q131 94 134 103 Q139 115 124 112 L96 104 Q83 110 91 97Z',gold,1.5,'#fff4cf')
            else:
                oval(111,148,13,19,light,green)
                for j in range(5):path(f'M100 {141+j*4}q11 5 22 0',green,1)
                oval(111,148,4,16,'none',green)
        arrow(298,154,298,49);label(298,35,'新');label(298,176,'老')
        label(159,189,'示意圖，厚度不代表年代長短',blue,11)
    elif kind=='tree':
        label(165,18,'比較分支點，找最近共同祖先',green,14)
        for x,y,u,v in [(26,101,82,101),(82,51,82,148),(82,148,277,148),(82,51,169,51),(169,32,169,75),(169,32,277,32),(169,75,277,75)]:
            line(x,y,u,v,green,2.8)
        for x,y in [(82,101),(169,51)]:node(x,y)
        for y,t in [(32,'甲'),(75,'乙'),(148,'丙')]:label(296,y+5,t)
        label(107,91,'分支一',blue,12);label(202,56,'分支二',blue,12)
        arrow(36,172,303,172,blue);label(58,189,'過去');label(283,189,'現在')
    elif kind=='selection':
        label(170,18,'同一地區，三次抽樣各 10 隻',green,14)
        for i,t in enumerate(['噴藥前','存活者繁殖後','多代以後']):
            x=15+i*111
            rect(x,43,88,97,soft,blue)
            for j in range(10):
                oval(x+14+(j%3)*29,58+(j//3)*22,7,7,ink if j<[1,4,8][i] else 'white')
            label(x+44,158,t,ink,12)
            if i<2:arrow(x+90,91,x+110,91)
        label(170,185,'實心為有抗性個體，空心為無抗性個體',blue,12)
    elif kind=='key':
        label(170,18,'植物檢索　沿分支逐一排除',green,14)
        for i,(s,t) in enumerate([('維管束','蘚苔植物'),('種子','蕨類植物'),('果實','裸子植物')]):
            y=31+i*44;box(37,y,105,'有'+s+'？')
            arrow(143,y+15,223,y+15);label(180,y+10,'無',blue,12)
            box(227,y,92,t,True)
            if i<2:arrow(90,y+30,90,y+44);label(114,y+41,'有',green,11)
        path('M90 149 V176 H215');arrow(210,176,223,176)
        label(180,170,'有',green);box(227,161,92,'被子植物')
    elif kind=='leaves':
        for i in range(2):
            x=84+170*i
            label(x,18,['單子葉植物','雙子葉植物'][i],green,14)
            path(f'M{x} 151V174',green,3)
            if not i:
                for n in [42,28,14,0]:
                    path(f'M{x} 151 Q{x-n} 94 {x} 33 Q{x+n} 94 {x} 151',green,1.3,light if n==42 else 'none')
            else:
                path('M254 151 Q169 119 254 33 Q339 119 254 151Z',green,1.8,light)
                line(x,38,x,158,green)
                for j in range(4):
                    y=82+j*19;dx=[19,31,37,30][j]
                    for d in (-1,1):
                        line(x,y,x+dx*d,y-20,green,1.3)
                        line(x+dx*d*.55,y-11,x+dx*d*.65,y-22,green,1)
            label(x,190,['常見平行脈','常見網狀脈'][i],blue,12)
    elif kind=='web':
        label(170,18,'箭頭由食物指向取食者',green,14)
        for x,y,t in [(11,79,'草'),(103,39,'蝗蟲'),(103,130,'田鼠'),(200,39,'蛙'),(265,130,'蛇')]:
            box(x,y,60,t,x>20)
        for points in [(72,87,102,57),(72,101,102,144),(164,54,199,54),(164,145,264,145),(235,70,293,129)]:arrow(*points)
        label(170,187,'同一種生物可出現在不同食物鏈中',blue,12)
    elif kind=='pyramid':
        label(170,19,'每次約傳遞 10% 的例子',green,14)
        for i,(s,t) in enumerate([('鷹','10'),('蛇','100'),('鼠','1,000'),('稻','10,000')]):
            y=33+34*i;r=24+i*28
            rect(133-r,y,2*r,30,light if i%2 else soft,green,0)
            label(133,y+20,s);label(281,y+20,t,ink,14)
        label(134,187,'營養階層');label(281,187,'能量單位',blue,12)
    elif kind=='carbon':
        box(106,10,124,'空氣中二氧化碳',True)
        box(15,96,83,'植物');box(242,96,83,'動物');box(128,156,82,'分解者')
        arrow(105,25,44,95,green);label(41,52,'光合作用',green,12)
        arrow(88,94,140,42,blue);arrow(280,95,222,42,blue)
        path('M170 154 V120 H220 V62',blue);arrow(220,62,194,42,blue)
        label(169,77,'呼吸作用',blue,12);line(214,110,226,110,'#fff',6);arrow(99,110,240,110);label(168,104,'攝食',ink,12)
        arrow(52,127,126,169);arrow(290,127,212,169)
        label(57,169,'遺體',ink,12);label(284,169,'遺體、排遺',ink,12)
    elif kind=='risk':
        label(170,19,'受脅程度由低到高',green,14)
        for i,(code,t) in enumerate([('LC','無危'),('NT','近危'),('VU','易危'),('EN','瀕危'),('CR','極危')]):
            x=8+66*i
            rect(x,53,57,67,light if i<2 else soft,green if i<2 else blue)
            label(x+28,79,code,ink,16);label(x+28,104,t)
        arrow(17,36,324,36)
        path('M140 127 V140 H329 V127',blue)
        label(234,161,'生存受脅物種',blue,14)
        label(170,185,'僅列出本圖要比較的五個等級',ink,12)
    elif kind=='ddt':
        label(170,19,'同一條食物鏈中的濃度示例',green,14)
        for i,(s,t) in enumerate([('藻類','0.1'),('浮游動物','1'),('小魚','5'),('大型魚','20')]):
            y=145-i*34
            label(39,y+5,s)
            rect(93,y-12,float(t)*9,23,light,green,2)
            label(123+float(t)*9,y+5,t)
        arrow(78,150,78,35);label(172,186,'單位為 ppm，橫條長度與濃度成正比',blue,12)
    else: raise ValueError(kind)
    return '<svg viewBox="0 0 340 196" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'
