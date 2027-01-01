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
    def node(x,y):
        oval(x,y,3.3,3.3,green,green)
    if kind=='division':
        # 圈記著絲點所在的區域。姊妹染色分體尚未分離時，用同一個圈表示相連處。
        mark_fill = '#fff' if mode=='student' else '#ffcd45'
        def marker(x,y,r):
            oval(x,y,r,r,mark_fill,ink)
        def cell(x,y,count):
            oval(x,y,22.5,22.5,soft,blue)
            for j in range(count):
                cx=x+(j-(count-1)/2)*(9 if count==4 else 13)
                length=11.5 if j<count/2 else 7.2
                line(cx,y-length,cx,y+length,green if j%2==0 else blue,4.6)
                marker(cx,y-1.5,2.85)

        # 上排追蹤單一染色體。複製前後及分離後均使用同色，避免誤認為同源染色體。
        rect(1,1,338,67,'#fff',blue,7)
        line(30,11,30,43,green,7)
        marker(30,24,5)
        line(36,24,50,24,ink,1.5)
        if mode=='teacher':
            label(74,29,'著絲點',ink,14)
        else:
            line(53,31,97,31,ink,1.2)
        arrow(108,26,133,26)
        for sign in (-1,1):
            path(f'M{166+sign*10} 11 Q{166+sign*7} 21 166 24 Q{166+sign*7} 29 {166+sign*12} 43',green,7)
        marker(166,24,5.4)
        arrow(207,26,240,26)
        for x in (269,299):
            line(x,11,x,43,green,7)
            marker(x,24,5)
        for x,s in [(56,'複製前 1 條'),(166,'複製後仍是 1 條'),(284,'分離後共 2 條')]:
            label(x,61,s,ink,13)
        label(170,85,'以分裂前有兩對染色體的細胞為例',green,13)
        for y,txt,n in [(114,'細胞分裂',2),(169,'減數分裂',4)]:
            label(34,y+5,txt,ink,14)
            cell(90,y,4)
            arrow(117,y,143 if n==4 else 190,y)
            for j in range(n):
                cell(241+(j-(n-1)/2)*49,y,4 if n==2 else 2)
    elif kind=='flower':
        # 同一張圖由左到右，從花、子房縱剖放大至典型胚囊。核以實心圓表示。
        seed,cream,violet,rose,nuc = ('#f9e8ba','#fff8e3','#6c4699','#f4ebfa','#45256b') if mode=='teacher' else ('#ededed','#f9f9f9','#383838','#eee','#111')
        def pointer(d):
            path(d,ink,1.25)
        def nucleus(x,y):
            add(f'<circle class="sac-nucleus" cx="{x}" cy="{y}" r="4" fill="{nuc}"/>')

        # 花的縱剖。花粉管由柱頭沿花柱伸向胚珠的珠孔。
        add('<g id="flower-section">')
        label(116,16,'花粉管通往胚珠',green,15,750)
        for dx in (-1,1):
            add(f'<g transform="translate(114 0) scale({dx} 1)">')
            path('M0 164 Q-65 137 -60 66 Q-27 72 0 164Z',blue,1.5,soft)
            path('M-5 169 Q-33 150 -66 149 Q-38 173 -5 169Z',green,1.5,light)
            path('M-17 158 Q-37 121 -38 77',green,2.2)
            oval(-38,68,7.7,15,seed,gold)
            add('</g>')
        path('M107 187 V166 H121 V187',green,1.7,light)
        path('M107 42 C108 120 92 90 90 137 C88 176 141 176 138 137 C136 90 120 120 121 42Z',green,1.9,light)
        oval(114,40,17,6,light,green)
        for x,y in [(103,31),(114,28),(125,31)]:oval(x,y,4.5,4.5,seed,gold)
        oval(114,137,15,22,'#fff',green)
        path('M136 149 Q126 152 122 145',green,3)
        path('M111 125 C99 129 101 151 114 151 C127 151 128 129 117 125',gold,2.2,cream)
        path('M114 33 C114 87 108 92 107 102 Q107 110 114 117 V131',gold,3)
        if mode=='teacher':label(25,41,'柱頭',ink,14)
        else:line(3,44,45,44,ink,1)
        for x,y,s in [(25,75,'花藥'),(25,134,'子房'),(197,41,'花粉'),(199,94,'花粉管'),(198,142,'胚珠')]:
            label(x,y,s,ink,14)
        for d in ['M46 37 L98 40','M45 71 L68 69','M45 130 H90','M177 37 L130 31','M174 90 H110','M178 138 H126']:pointer(d)
        add('</g>')
        line(231,4,231,186,'#b6c9c2',1.2)

        # 長形的單室子房。六顆胚珠均以珠柄連至同一側的胎座。
        add('<g id="ovary-section" transform="translate(239 0)">')
        label(132,16,'一個子房內有多顆胚珠',green,15,750)
        path('M4 103 Q24 102 36 83 C53 52 207 49 230 75 Q243 90 256 87 L258 97 Q240 99 234 123 C218 163 69 168 35 127 Q25 114 4 116Z',green,2.1,light)
        path('M26 109 Q39 104 49 88 C71 66 198 62 217 80 Q233 96 222 119 C205 150 76 153 46 121 Q38 112 26 109Z',green,1.5,'#fff')
        path('M49 88 C68 65 198 61 217 80 C196 76 80 77 49 88Z',green,1.25,light)
        for x,y in [(60,106),(89,103),(118,101),(147,100),(176,99),(205,99)]:
            add(f'<g class="ovule" transform="translate({x} {y})">')
            path('M-6 -24 C-11 -18 -11 -10 -7 -6',green,3.2)
            path('M-4 -13 C-1 -15 9 -14 11 -2 C15 22 -10 24 -11 5 Q-11 -7 -4 -13Z',gold,1.5,cream)
            oval(1,2,6,9,seed,gold)
            add('</g>')
        label(58,43,'子房壁',ink,14);pointer('M58 47 L71 65')
        label(188,43,'胎座',ink,14);pointer('M188 47 L173 73')
        label(131,179,'胚珠',ink,14)
        pointer('M130 161 L118 119');pointer('M137 161 L147 118')
        add('</g>')
        line(505,4,505,186,'#b6c9c2',1.2)

        # 典型蓼型胚囊的兩個極核尚未融合。珠孔在上，卵細胞與兩個助細胞位於珠孔端。
        add('<g id="ovule-section" transform="translate(511 0)">')
        label(181,16,'補充｜胚珠內的典型胚囊（7 個細胞、8 個核）',green,15,750)
        path('M174 30 C94 28 96 184 181 184 C266 184 268 28 188 30 L188 40 C247 36 247 173 181 173 C115 173 115 36 174 40Z',green,1.7,light)
        path('M175 40 C115 38 116 173 181 173 C246 173 247 38 187 40 Q181 50 175 40Z',gold,1.3,cream)
        # 中央細胞及周圍六個細胞。
        path('M181 48 C128 48 130 164 181 164 C232 164 234 48 181 48Z',blue,1.6,soft)
        for dx in (-1,1):
            add(f'<g transform="translate(181 0) scale({dx} 1)">')
            path('M9 51 C17 50 32 71 25 82 Q19 91 12 81 Q7 72 9 51Z',green,1.45,light)
            nucleus(16,65)
            add('</g>')
        path('M181 48 C172 49 166 81 176 88 Q181 92 186 88 C196 81 190 49 181 48Z',violet,1.45,rose)
        nucleus(181,77)
        for x in (172,190):nucleus(x,111)
        for x,y in [(163,143),(181,152),(199,143)]:
            oval(x,y,9,10,light,green);nucleus(x,y)
        for x,y,s in [(52,39,'珠孔'),(52,71,'2 個助細胞'),(52,109,'中央細胞'),(52,151,'3 個反足細胞'),
                      (306,46,'珠被'),(306,81,'卵細胞'),(306,116,'2 個極核'),(306,152,'胚囊')]:
            label(x,y,s,ink,14)
        for d in ['M75 34 H181 V41','M95 66 H157','M89 104 H147 L157 98','M102 146 H154',
                  'M280 41 H237 L218 44','M276 76 H215 L205 90 H193 L187 82','M271 111 H196',
                  'M280 147 H229 L215 131']:pointer(d)
        add('</g>')
        return '<svg viewBox="0 0 880 192" xmlns="http://www.w3.org/2000/svg">'+''.join(out)+'</svg>'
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
        # 骨架以主要骨骼重建外形，省略細小骨片。骨骼不代表化石出土時的排列。
        label(155,14,'沉積連續，岩層未倒轉',green,14)
        for y,dy,name,rock,fg in [(20,58,'丙',soft,blue),(78,58,'乙','#fff',gold),(136,40,'甲',light,green)]:
            rect(3,y,300,dy,rock,ink,0)
            label(21,y+dy/2+5,name,ink,15)
        label(247,45,'大型哺乳類',ink,14);label(247,64,'猛獁象骨骼',blue,13)
        label(247,103,'恐龍',ink,14);label(247,122,'暴龍骨骼',gold,13)
        label(247,161,'三葉蟲',ink,14)
        arrow(321,151,321,43);label(321,34,'新',ink,14);label(321,170,'老',ink,14)
        label(155,192,'骨架為復原示意，岩層厚度不代表年代長短',blue,12)
        # 同色系深淺區分近側與遠側肢骨，軸骨以窄線相連。
        near,far,bg=('#163e59','#527087',soft) if mode=='teacher' else ('#151515','#565656',soft)
        def bone(x,y,u,v,w=5,c=None):
            colour=c or near
            line(x,y,u,v,colour,w)
            for a,b in ((x,y),(u,v)):
                add(f'<circle cx="{a}" cy="{b}" r="{w*.67}" fill="{colour}"/>')
        def plate(d,c=None):
            path(d,c or near,1,c or near)
        def hole(x,y,w,h):
            add(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{bg}"/>')
        def foot(x,y,c):
            for dx in (-8,-4,0,4):
                bone(x+dx*.50,y,x+dx,y+6,2.3,c)
                line(x+dx-1,y+7,x+dx+1,y+7,c,2.3)
        add('<g id="mammoth" transform="translate(64 22) scale(.53)">')
        # 猛獁象的頭骨高隆，門齒從上顎伸出，長鼻無骨。
        for hip,knee,ankle in [((91,42),(91,66),(103,88)),((155,39),(151,64),(170,88))]:
            bone(*hip,*knee,5,far);bone(*knee,*ankle,4.5,far);foot(*ankle,far)
        path('M61 34 C80 23 89 14 112 18 S153 24 170 33',near,5)
        for j in range(12):
            x=86+j*5.5;y=16+abs(j-3)*1.0
            line(x,y+1,x+1.6,y-(10 if j<4 else 9-(j-4)*.7),near,2.5)
        for j in range(10):
            x=92+j*5.1;y=18+max(0,j-3)*.95
            end=55-max(0,j-5)**1.6
            path(f'M{x} {y} Q{x+12} {y+18} {x+1} {end}',near,2.7)
        path('M85 49 Q107 63 137 49',near,2.7)
        plate('M77 24 L99 16 Q104 26 89 42 L83 46Z')
        line(83,26,87,39,bg,1.8)
        plate('M143 19 Q160 12 172 29 L163 44 Q153 50 145 38Z')
        hole(158,34,5,4)
        path('M168 32 Q181 41 180 61',near,2.6)
        bone(84,45,92,65,6);bone(91,66,84,88,5);line(95,64,88,85,near,2.3);foot(84,88,near)
        bone(155,40,142,63,6.5);bone(142,64,148,88,5.2);line(146,64,152,84,near,2.3);foot(148,88,near)
        plate('M37 31 Q39 5 56 5 Q73 4 75 22 Q76 34 65 38 L59 42 L49 39 L42 50 L32 47 L39 38Z')
        hole(47,30,4,3.5);hole(62,23,6.2,8.5)
        plate('M43 48 Q58 49 67 34 L70 40 Q67 52 48 54Z')
        plate('M43 45 C9 92 -8 57 8 35 C-2 59 17 77 36 44Z',far)
        plate('M42 45 C25 81 -7 81 1 42 C2 73 24 72 34 45Z')
        add('</g>')

        # 暴龍側視，雙足承重、短前肢、水平軀幹與長尾。
        near,far,bg=('#713c13','#a47038','#fff') if mode=='teacher' else ('#141414','#626262','#fff')
        add('<g id="tyrannosaurus" transform="translate(40 81) scale(.529)">')
        bone(128,32,139,60,6,far);bone(139,60,162,76,4.4,far)
        bone(162,76,156,92,3.6,far);path('M159 94 H139 L136 96',far,3.4)
        bone(81,39,86,51,3,far);bone(86,51,74,55,2.5,far);path('M74 55 L71 59 M75 55 L76 59',far,1.7)
        # 顱骨、下顎、顳孔與牙齒。
        plate('M2 24 L6 16 Q9 13 24 12 L36 5 L51 6 L57 15 L53 31 L45 34 L39 27 L15 25 L2 28Z')
        hole(12,19,3.4,1.8);hole(26,19,6,4);hole(39,15,4.1,5);hole(49,18,3.2,5.7)
        plate('M5 40 Q24 39 42 31 L50 32 L44 37 Q25 46 8 45Z')
        for k in range(8):
            x=5+k*4.5
            plate(f'M{x} 25 l1.5 5 l2 -5Z')
            if k<7:
                y=41-k*.94
                plate(f'M{x+2} {y} l1 -3 l2 3Z')
        path('M53 16 C67 12 66 32 77 25 Q98 11 123 18 L145 20',near,6)
        plate('M130 16 C189 18 219 51 284 33 Q237 53 180 36 Q152 28 130 28Z')
        for j in range(17):
            x=151+j*6.9;y=20.5+.298*(x-151)-.00255*max(0,x-183)**2
            line(x,y+3,x+2,y-(5-.19*j),near,1.9 if j<13 else 1.3)
        for j in range(12):
            x=73+j*5;y=17.8+max(0,6-j)**1.48*.51
            line(x,y,x-1,y-6,near,2.6)
            if j<9:
                path(f'M{x} {y+2} Q{x+12} {y+15} {x+3} {47-abs(j-4)*.9}',near,2.55)
        path('M77 40 Q94 54 119 42',near,2.8)
        path('M95 28 L78 40 L84 51 L69 53 L65 58 M69 53 L70 58',near,3.2)
        plate('M107 21 Q122 12 147 21 L132 31 L120 36Z')
        hole(124,26,4.4,3.2)
        bone(125,32,109,60,7);bone(109,60,136,74,5)
        line(111,55,139,71,near,2.3);bone(136,74,130,92,4.1)
        path('M131 94 H109 L105 96 M130 94 L116 90 L111 91 M130 94 L116 97',near,3)
        path('M134 30 L119 54 M133 32 L137 47',near,3.2)
        add('</g>')
        # 三葉蟲的頭、胸、尾及中央軸葉。
        add('<g transform="translate(114 156)">')
        path('M-13 -6 Q-13 -18 0 -18 Q13 -18 13 -6 Q11 18 0 18 Q-11 18 -13 -6Z',green,1.5,light)
        for j in range(7):
            y=-7+j*3
            x=12-max(0,j-2)*1.15
            path(f'M{-x} {y+1} Q0 {y-3} {x} {y+1}',green,1.25)
        path('M-4 -7 Q-5 -15 0 -16 Q5 -15 4 -7 L2 12 L0 16 L-2 12Z',green,1.25,soft)
        for y in range(-6,12,3):line(-2.6,y,2.6,y,green,1)
        for x in [-7.5,7.5]:oval(x,-10,1.2,1.7,green,green)
        add('</g>')
    elif kind=='tree':
        label(165,18,'比較分支點，找最近共同祖先',green,14)
        for x,y,u,v in [(26,101,82,101),(82,51,82,148),(82,148,277,148),(82,51,169,51),(169,32,169,75),(169,32,277,32),(169,75,277,75)]:
            line(x,y,u,v,green,2.8)
        for x,y in [(82,101),(169,51)]:node(x,y)
        for y,t in [(32,'甲'),(75,'乙'),(148,'丙')]:label(296,y+5,t)
        label(107,91,'分支一',blue,12);label(202,56,'分支二',blue,12)
        arrow(36,172,303,172,blue);label(58,189,'過去');label(283,189,'現在')
    elif kind=='berries':
        label(170,17,'親本的果實特徵',green,15)
        for x,scale,name,trait in [(82,1.04,'甲株','果實大、甜度低'),(258,.72,'乙株','果實小、甜度高')]:
            add(f'<g transform="translate({x} {86+27*(1-scale)}) scale({scale})">')
            fruit,edge,spot=('#fdb8a6','#993621','#8b3b1d') if mode=='teacher' else ('#e0e0e0','#323232','#333333')
            path('M0 -25 C-30 -42 -47 -24 -37 1 Q-23 35 -3 44 Q0 46 4 44 C31 31 54 -16 30 -26 Q16 -34 0 -25Z',edge,2,fruit)
            for y,n in [(-12,5),(0,6),(12,5),(24,3),(35,1)]:
                for k in range(n):
                    oval((k-(n-1)/2)*11,y,1.1,2.1,spot,spot)
            path('M0 -25 Q-2 -39 6 -48',green,4)
            path('M0 -29 Q-10 -43 -26 -38 L-14 -30 L-31 -20 L-6 -23 L-1 -13 L6 -24 L29 -19 L15 -29 L25 -38 Q12 -38 0 -29Z',green,1.7,light)
            add('</g>')
            label(x,154,name,ink,15);label(x,178,trait,blue,14)
        label(170,96,'×',green,28)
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
