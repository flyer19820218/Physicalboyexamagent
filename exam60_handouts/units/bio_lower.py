"""國一下共用排版。方括號是兩版對應的填答欄，圖解採原創向量圖。"""
import re
from assets import bio_figures

def slides(mode, h, title, root, overview, opening, lessons):
    p = h['get_palette'](mode, 'bio')
    def fill(text):
        def blank(match):
            answer = match[1]
            length = len(re.sub('<[^>]+>', '', answer))
            return h['blk'](answer, mode, max(3.1, length + .9))
        return h['fmt_sci'](re.sub(r'\[(.+?)\]', blank, text))
    def table(rows):
        parts = []
        for i, line in enumerate(rows):
            tag = 'th' if i == 0 else 'td'
            parts.append('<tr>'+''.join(f'<{tag}>{fill(c)}</{tag}>' for c in line.split('|'))+'</tr>')
        return '<table class="tbl bio-table"><thead>'+parts[0]+'</thead><tbody>'+''.join(parts[1:])+'</tbody></table>'
    def frame(i, heading, tag, content, question, answer):
        prompt = h['think_box']('先想想' if i==1 else '想一想', fill(question), fill(answer), mode)
        return f"""<div class="slide bio-lesson"><div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">{i:02d}</span>
        <span class="slide-title">{heading}</span></div><span class="badge-tag">{tag}</span></div>
        <div class="slide-content">{content}{prompt}</div></div>"""
    tree = h['svg_concept_map'](root,[row.split('|') for row in overview],p,mode,'bio')
    pages = [frame(1, title+'｜全單元架構總覽', '單元概念圖',tree,*opening)]
    for i,(heading,tag,lead,fig,rows,note,q,a) in enumerate(lessons,2):
        body = f'<div class="lead-line">{fill(lead)}</div>'
        if fig:
            pic = bio_figures.render(fig,mode)
            body += f'<div class="bio-pair"><div class="bio-visual">{pic}</div><div>{table(rows)}</div></div>'
        else:
            body += table(rows)
        if note:
            body += '<div class="note-strip">'+fill(note)+'</div>'
        pages.append(frame(i,heading,tag,body,q,a))
    assert len(pages) == 6
    return pages

def finish(html, mode):
    # 保留可選取的向量文字。將所有 HTML 與 SVG 內的色碼轉為等值灰階。
    if mode=='student':
        def grey(m):
            r,g,b = bytes.fromhex(m[1])
            return '#' + ('%02x' % round(.299*r+.587*g+.114*b))*3
        html = re.sub(r'#([0-9a-fA-F]{6})\b',grey,html)
    return html

def style(mode):
    teacher = mode=='teacher'
    return """
    .bio-lesson .slide-content { justify-content: flex-start; }
    .bio-pair {display:grid;grid-template-columns: 39% minmax(0,1fr);align-items:center;gap:1.6%;}
    .bio-visual svg {width:100%; height:auto;display:block}
    .bio-table {table-layout:auto;width:100%;margin:0}
    .bio-table td:first-child {font-weight:700;white-space:nowrap;}
    .bio-table th {white-space:nowrap;}
    .bio-pair .bio-table td:last-child {text-align:left}
    .bio-lesson .note-strip {font-weight:500}
    .slide-content > * {flex-shrink:0}
    .cap-fig-box {min-width:0}
    .cap-fig-box img {min-width:0}
    .slide-content > div[style*="grid"] > div:first-child {min-width:0}
    .cap-opts.four-col {grid-template-columns: repeat(2,1fr)}
    .cap-stem, .cap-opts, .think-body, .bio-table {line-break:strict}
    .slide .think-box {margin-top:auto}
    .bio-lesson .lead-line {line-height:1.42}
    .slide .cap-opts div {break-inside:avoid}
    .slide .bio-table td {line-height:1.38}
    """ + ("""
    .bio-table td,.bio-table th {font-size:14.6px;padding:6px 8px}
    .slide-page .bio-lesson .slide-content {gap:10px}
    .bio-lesson .lead-line {font-size:16px}
    .bio-lesson .note-strip {font-size:14px}
    .slide-page .cap-stem {font-size:16.4px; line-height:1.48}
    .slide-page .cap-opts {font-size:15.6px}
    .slide-page .think-body {font-size:14.4px}
    .slide-page .cap-fig {max-height:240px !important}
    .slide-page .cap-opts.one-col {gap:4px}
    """ if teacher else """
    .bio-table td,.bio-table th{font-size:11.9px;padding:4px 5px}
    .bio-lesson .slide-content {gap:6px}
    .bio-lesson .lead-line {font-size:12.5px}
    .bio-lesson .note-strip {font-size:11.6px}
    .a4-page .cap-stem {font-size:12.4px}
    .a4-page .cap-opts {font-size:12.1px}
    .a4-page .cap-fig {max-height:170px !important}
    .think-write-line {height:18px}
    .blank.stu {border-bottom:1px solid #333}
    """)
