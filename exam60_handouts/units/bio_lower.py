"""國一下共用排版。方括號是兩版對應的填答欄，圖解採原創向量圖。"""
import re
from assets import bio_figures, book3_figures

def slides(mode, h, title, root, overview, opening, lessons, theme='bio'):
    p = h['get_palette'](mode, theme)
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
    tree = h['svg_concept_map'](root,[row.split('|') for row in overview],p,mode,theme)
    pages = [frame(1, title+'｜全單元架構總覽', '單元概念圖',tree,*opening)]
    for i,(heading,tag,lead,fig,rows,note,q,a) in enumerate(lessons,2):
        body = f'<div class="lead-line">{fill(lead)}</div>'
        if fig in ('salt_original', 'oxygen', 'oxygen_collect'):
            from assets import c01_lab
            content = c01_lab.section(fig, fill, lead, rows, note, mode)
            page = frame(i, heading, tag, content, q, a)
            pages.append(page.replace('class="slide bio-lesson"', f'class="slide bio-lesson lab-page lab-{fig}"'))
            continue
        if fig == 'salt':
            chart = book3_figures.render(fig, mode, theme)
            captions = ''.join(f'<div>{fill(t)}</div>' for t in rows)
            content = f'{chart}<div class="salt-captions">{captions}</div><div class="note-strip">{fill(note)}</div>'
            page = frame(i, heading, tag, content, q, a)
            pages.append(page.replace('class="slide bio-lesson"', 'class="slide bio-lesson salt-page"'))
            continue
        if fig == 'periodic':
            chart = book3_figures.periodic_table(mode)
            page = frame(i, heading, tag, chart, q, a)
            page = page.replace('class="slide bio-lesson"', 'class="slide bio-lesson periodic-page"')
            page = page.replace('<span class="badge-tag">', f'<div class="periodic-rule">{fill(lead)}</div><span class="badge-tag">')
            pages.append(page)
            continue
        if fig == 'periods':
            # 左欄古生代，右欄中生代及新生代。合併同一個代，保留各紀的時間範圍。
            body += '<div class="era-pair">'
            for part in (rows[1:7],rows[7:]):
                head = ''.join(f'<th>{v}</th>' for v in rows[0].split('|'))
                body += f'<table class="era-table"><thead><tr>{head}</tr></thead><tbody>'
                previous = ''
                for line in part:
                    era,period,span,clue = line.split('|')
                    body += '<tr>'
                    if previous != era:
                        count = sum(r.startswith(era+'|') for r in part)
                        era_text = '<br>'.join(era)
                        body += f'<th class="era-name" rowspan="{count}">{era_text}</th>'
                    body += f'<th>{period}</th><td>{span}</td><td>{clue}</td></tr>'
                    previous = era
                body += '</tbody></table>'
            body += '</div>'
        elif fig == 'flower':
            body += f'<div class="bio-visual">{bio_figures.render(fig,mode)}</div>'
            pairs = [row.split('|') for row in rows[1:]]
            links = ''.join(f'<span>{src} → {fill(dst)}（{example}）</span>' for src,dst,example in pairs)
            body += f'<div class="flower-links">{links}</div>'
        elif fig:
            pic = bio_figures.render(fig,mode) if theme == "bio" else book3_figures.render(fig,mode,theme)
            body += f'<div class="bio-pair"><div class="bio-visual">{pic}</div><div>{table(rows)}</div></div>'
        else:
            body += table(rows)
        if note:
            body += '<div class="note-strip">'+fill(note)+'</div>'
        pages.append(frame(i,heading,tag,body,q,a))
    figs = {lesson[3] for lesson in lessons}
    assert len(pages) == (9 if 'oxygen' in figs else 7 if 'concave' in figs else 6)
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
    .era-pair {display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1.4%}
    .era-table {border-collapse:collapse;width:100%;font-size:14.2px;line-height:1.32;color:inherit}
    .era-table td,.era-table th {text-align:center;padding:4.6px 2px;border-bottom:1px solid #acbdc2}
    .era-table thead th {background:#e4f5eb;color:#165640;white-space:nowrap}
    .era-table .era-name {background:#edf5f8;color:#135176;width:8%;line-height:1.5}
    .era-table:nth-child(2) .era-name {background:#e1f4eb;color:#165640}
    .era-table:nth-child(2) tbody tr:first-child .era-name {background:#fff1d9;color:#78470a}
    .era-table tbody th:not(.era-name),.era-table td {white-space:nowrap}
    .era-table td:last-child {text-align:left;padding-left:4px}
    .a4-page .era-table {font-size:11.5px}
    .a4-page .era-table td,.a4-page .era-table th {padding:3.9px 1px}
    .flower-links {display:flex;justify-content:space-around;align-items:center;border-block:1px solid currentColor;font-weight:650}
    .slide-page .bio-lesson .slide-content:has(> .flower-links) {gap:5px}
    .slide-page .flower-links {font-size:15px;padding:3px 0}
    .slide-page .slide-content:has(> .flower-links) .note-strip {padding-block:4px}
    .a4-page .flower-links {font-size:12px;padding:3px 0}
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
    .slide-page .cap-fig.cap-fig-opts {max-height:198px !important}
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
