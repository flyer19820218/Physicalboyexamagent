"""C01 的講義原圖與製氧裝置，與教師、學生版共用同一組操作說明。"""
from pathlib import Path

INK, GLASS, TINT, BLUE = '#173749', '#205673', '#ecf7fb', '#176896'
WATER, GREEN, ORANGE = '#b7e3f6', '#006c57', '#9e4e0a'


def original(box, alt, mode):
    # 原稿以 viewBox 指定插圖位置。四張圖都取自同一份講義，保留紙張、手勢與器材。
    uri = Path(__file__).with_name('C01_salt_lab.webp').as_uri()
    gray = ' style="filter:grayscale(1)"' if mode == 'student' else ''
    return f'''<svg class="lab-art" viewBox="{box}" role="img" aria-label="{alt}"{gray}>
    <image href="{uri}" width="2022" height="1016"/></svg>'''


def path(d, stroke=GLASS, fill='none', w=2):
    return f'<path d="{d}" stroke="{stroke}" fill="{fill}" stroke-width="{w}"/>'


def label(x, y, s, color=INK, size=16, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="650" fill="{color}" text-anchor="{anchor}">{s}</text>'


def disc(x, y, r, color='#ffffff', edge=BLUE):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{edge}" stroke-width="1.3"/>'


def tubing(d):
    return '<g stroke-linecap="butt">' + path(d, GLASS, w=10) + path(d, '#e3f4fb', w=6) + '</g>'


def diagram(w, h, name, shapes):
    return f'<svg viewBox="0 0 {w} {h}" class="lab-art" role="img" aria-label="{name}" stroke-linecap="round" stroke-linejoin="round">' + ''.join(shapes) + '</svg>'


def apparatus():
    # 側管在塞子下、液面上。導氣管繞過瓶口，從水面下伸入，並未穿過集氣瓶瓶壁。
    a = [
        path('M99 84V125L46 217Q37 235 57 235H185Q205 235 196 217L143 125V84Z', GLASS, TINT, 2.5),
        path('M71 178H171L194 218Q201 232 185 232H57Q41 232 48 218Z', BLUE, WATER, 1.4),
        path('M97 87H145M98 92H144',GLASS,w=3),
        path('M97 72H145L140 99H102Z',INK,'#526c7a'),
        path('M116 206V55C115 43 94 46 94 16H148C148 46 127 43 126 55V206',GLASS,'#ffffff',2.3),
        path('M118 205V53C117 41 103 42 99 29H143C139 42 125 41 124 53V205',BLUE,'#c2e4f5',1),
        path('M94 16H148', GLASS, w=3),
        path('M118 206H124',WATER,w=2),
        path('M121 7V23M116 18L121 23L126 18', GREEN,w=2.6),
        label(162,25,'稀雙氧水',GREEN,16,'start'),
        path('M155 23H144',GREEN,w=1.4),
        label(4,56,'薊頭漏斗',INK,16,'start'),
        path('M74 50L102 38',INK,w=1.3),
        label(3,125,'橡皮塞',INK,15,'start'),
        path('M57 119L100 83',INK,w=1.3),
        label(1,171,'液面',BLUE,15,'start'),
        path('M38 168L71 178',BLUE,w=1.5),
        label(216,166,'液封',GREEN,16),
        path('M214 171L129 205',GREEN,w=1.4),
        label(117,256,'二氧化錳 MnO₂',INK,16),
        path('M137 240L133 228',INK,w=1.4),
        path('M142 106H177V117H142',GLASS,TINT),
        label(183,97,'側管'),
        # 先畫水槽和倒立集氣瓶，再畫浸在水中的導管末端。
        path('M260 144V236H494V144',GLASS,'#f6fbff',2.6),
        path('M262 161H492V234H262Z',BLUE,WATER,1.1),
        path('M370 201V187L359 180V61Q359 53 368 53H440Q449 53 449 61V180L438 187V201',GLASS,'#f3fcf7',2.5),
        path('M361 131H447V179L436 186V203H372V186L361 179Z','none',WATER,0),
        path('M361 131H447',BLUE,w=1.8),
        path('M364 201H374M434 201H444',GLASS,w=3),
        tubing('M176 111H275Q299 111 299 135V198Q299 218 318 218H389Q404 218 404 204V189'),
        path('M176 106V116',GLASS,w=2.2),
        path('M214 111H252M245 106L252 111L245 116',GREEN,w=2.8),
        path('M299 153V181M294 175L299 181L304 175',GREEN,w=2.6),
        path('M330 218H367M361 213L367 218L361 223',GREEN,w=2.6),
        label(270,87,'導氣管',GREEN,16),
        path('M276 92V105',GREEN,w=1.3),
        label(404,40,'倒立集氣瓶'),
        label(404,91,'O₂',GREEN,23),
        label(404,116,'氧氣',GREEN,16),
        label(467,256,'水槽',BLUE,16),
        label(316,256,'瓶口在水面下',INK,15),
        path('M366 246L384 204',INK,w=1.3),
        path('M463 103V143M457 135L463 143L469 135',BLUE,w=2.4),
        label(475,89,'水位',BLUE,15)]
    for x,y in [(66,228),(74,227),(81,229),(78,223),(88,228),(101,229),(109,226),
                (117,229),(121,224),(126,228),(137,228),(140,223),(147,228),(159,229),(170,228)]:
        a.append(disc(x,y,3.1,'#26323a','#14232d'))
    for x,y,r in [(84,213,3),(91,199,3.8),(82,187,2),(106,191,3),(135,210,2.6),(144,189,3),
                  (162,204,4),(153,214,2.5),(403,179,3),(410,167,4),(400,155,3),(408,141,4)]:
        a.append(disc(x,y,r))
    return diagram(502,264,'薊頭漏斗下端浸入液體，側管連至排水集氣裝置，箭頭表示氣體流向',a)


def collecting(step):
    if step == 4:
        parts = [
            path('M103 40V51L91 59V112Q91 120 99 120H161Q169 120 169 112V59L157 51V40',GLASS,TINT),
            path('M99 40H107M153 40H161',GLASS,w=3),
            path('M15 24L57 74','#794514',w=7),
            path('M15 24L57 74','#e3b974',w=4),
            disc(57,74,4,'#f17024','#a42a11'),
            path('M53 84L50 89M62 66L67 61M67 76L74 78',ORANGE,w=2),
            label(42,112,'火星',ORANGE,16),
            path('M67 41H94M87 36L94 41L87 46',GREEN,w=2.3),
            path('M107 7L131 82','#794514',w=7),
            path('M107 7L131 82','#e3b974',w=4),
            path('M130 92Q111 81 122 65L129 73Q138 66 135 49Q164 79 140 91Q135 94 130 92Z','#aa4510','#ff9e3a',1.6),
            path('M130 88Q126 82 136 71Q144 86 137 89Z','none','#fff1a1'),
            label(129,111,'O₂',GREEN,15)]
        return diagram(196,129,'帶火星的木條伸入集氣瓶後重新燃燒',parts)
    parts = [
        path('M7 62V122H189V62',GLASS,TINT),
        path('M8 74H188V121H8Z',BLUE,WATER,1),
        path('M86 98V89L77 84V15Q77 9 83 9H147Q153 9 153 15V84L144 89V98',GLASS,'#f4fcf7',2.3),
        path('M82 98H89M141 98H148',GLASS,w=3)]
    if step != 3:
        y = 11 if step==1 else 57
        parts.append(path(f'M79 {y}H151V83L142 88V100H88V88L79 83Z','none',WATER))
        parts.append(path(f'M79 {y}H151',BLUE,w=1.4))
    if step == 1:
        parts += [label(115,48,'水',BLUE,19),label(37,24,'瓶內',INK,15),label(37,44,'無氣泡',INK,15),
                  path('M36 51L76 62',INK,w=1.4),
                  tubing('M8 54H13Q20 54 20 67V101Q20 111 33 111H48V98'),
                  disc(48,91,3.2),disc(55,81,3.7)]
    if step == 2:
        parts += [tubing('M17 40H28Q38 40 38 51V100Q38 110 48 110H105Q115 110 115 100V94'),
                  label(115,40,'O₂',GREEN,19),disc(115,84,3.5),disc(109,74,3),disc(119,64,3.8),
                  path('M168 34V65M163 59L168 65L173 59',BLUE,w=2.1)]
    if step == 3:
        parts += [label(115,58,'O₂',GREEN,20),label(38,39,'玻璃片',INK,15),
                  path('M38 47L69 98',INK,w=1.4),path('M64 99H164V105H64Z',GREEN,'#b4e2d9'),
                  path('M20 102H55M49 96L55 102L49 108',GREEN,w=2.4)]
    return diagram(196,129,('水中倒立','氧氣排水','水中蓋片')[step-1],parts)


def section(fig, fill, lead, rows, note, mode):
    def step(i, row):
        title, desc = row.split('|')
        return f'<div class="lab-text"><b>{i}　{title}</b>{fill(desc)}</div>'
    if fig == 'salt_original':
        strip = original('681 219 1263 252', '濾紙對摺兩次，撕角，撐開，置入漏斗', mode)
        boxes = ('725 576 220 400', '1146 594 248 370', '1667 602 206 352')
        stages = ''.join(f'<div>{original(box, row.split("|")[0], mode)}{step(i,row)}</div>'
                         for i,(box,row) in enumerate(zip(boxes,rows),1))
        return f'''<div class="salt-prep"><div class="lab-text"><b>準備濾紙</b>{fill(lead)}</div>{strip}</div>
                   <div class="salt-stages">{stages}</div>'''
    if fig == 'oxygen':
        legend = ''.join(step(i,r) for i,r in enumerate(rows,1))
        return f'''<div class="lab-reaction"><strong>2 H₂O₂ → 2 H₂O ＋ O₂</strong><div>{fill(lead)}</div></div>
          <div class="lab-setup">{apparatus()}<div>{legend}</div></div>
          <div class="note-strip">{note}</div>'''
    sequence = ''.join(f'<div>{collecting(i)}{step(i,row)}</div>' for i,row in enumerate(rows,1))
    return f'<div class="lead-line">{fill(lead)}</div><div class="lab-sequence">{sequence}</div><div class="note-strip">{note}</div>'


CSS = """
.slide.lab-page .slide-hdr {margin-bottom:5px;padding-bottom:4px}
.slide.lab-page .slide-content {gap:5px;font-weight:500}
.lab-art {display:block;width:100%;height:auto;overflow:hidden}
.lab-text {font-size:14.6px;line-height:1.43;text-align:justify}
.lab-text b {display:block;color:#00654d;font-weight:750;font-size:16px;line-height:1.45;text-align:left;margin-bottom:3px}
.salt-prep {display:grid;grid-template-columns:32% 66%;gap:2%;align-items:center}
.salt-prep .lab-text {padding-left:6px}
.salt-stages {display:grid;grid-template-columns:31.5% 33.5% 35%;border-top:1.5px solid #82b3a7;padding-top:9px}
.salt-stages > div {display:grid;grid-template-columns:36% 61%;gap:3%;align-items:center;padding-inline:6px 12px}
.salt-stages > div+div,.lab-sequence > div+div {border-left:1px solid #b7d0cd}
.salt-stages .lab-art {height:156px}
.lab-page .note-strip {padding-block:3px}
.slide.lab-oxygen .slide-content {gap:4px}
.lab-oxygen .lab-text {text-align:left}
.lab-page .think-box {padding-block:5px}
.lab-reaction {display:flex;align-items:center;font-weight:600;font-size:15.6px;border-block:1px solid #acd4c7;padding:4px 10px;background:#eefaf6}
.lab-reaction strong {color:#005d50;border-right:1px solid #97bfba;margin-right:18px;padding-right:18px;font-size:19px;white-space:nowrap}
.lab-setup {display:grid;grid-template-columns:51.8% 46.2%;gap:2%;align-items:center}
.lab-setup .lab-text {padding:5px 5px 5px 0}
.lab-setup .lab-text+.lab-text {border-top:1px solid #c4d8d7}
.lab-sequence {display:grid;grid-template-columns:repeat(4,1fr);padding:0}
.lab-sequence > div {padding-inline:10px}
.lab-sequence svg {height:119px}
.lab-sequence .lab-text {font-size:14px;line-height:1.38}
.lab-sequence .lab-text b {font-size:15.5px}
.a4-page .slide.lab-page .slide-content {gap:3px}
.a4-page .lab-text {font-size:11.9px;line-height:1.38}
.a4-page .lab-text b {font-size:13px;margin-bottom:2px}
.a4-page .salt-stages {padding-top:5px}
.a4-page .salt-stages > div {padding-inline:4px 8px}
.a4-page .salt-stages .lab-art {height:126px}
.a4-page .lab-reaction {font-size:12.7px;padding:2px 6px}
.a4-page .lab-reaction strong {font-size:15px;margin-right:10px;padding-right:10px}
.a4-page .lab-setup .lab-text {padding:3px 0}
.a4-page .lab-page .think-box,.a4-page .lab-page .note-strip {padding-block:2px}
.a4-page .lab-sequence > div {padding-inline:7px}
.a4-page .lab-sequence svg {height:96px}
.a4-page .lab-sequence .lab-text {font-size:11.6px}
.a4-page .lab-sequence .lab-text b {font-size:12.7px}
"""
