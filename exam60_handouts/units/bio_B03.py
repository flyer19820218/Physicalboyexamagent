"""B03｜養分、酵素與消化作用（6 張教學投影片）"""


def _svg_enzyme_curves(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    t_hi = "高溫變性（不可逆失活）" if mode == "teacher" else "高溫＿＿（＿＿＿）"
    t_lo = "低溫活性低（回溫可恢復）" if mode == "teacher" else "低溫活性低（＿＿可恢復）"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 102" width="100%" height="100">
        <!-- Left: Temperature curve -->
        <rect x="4" y="3" width="334" height="96" rx="5" fill="#fff" stroke="{c1}" stroke-width="1"/>
        <text x="16" y="17" font-size="9" font-weight="800" fill="{c1}">① 溫度對酵素活性的影響（人體最適 ≈ 37°C）</text>
        <line x1="42" y1="82" x2="314" y2="82" stroke="{ink}" stroke-width="1.2"/>
        <line x1="42" y1="82" x2="42" y2="24" stroke="{ink}" stroke-width="1.2"/>
        <text x="36" y="34" text-anchor="end" font-size="8" fill="{mut}">活性</text>
        <text x="316" y="85" font-size="8" fill="{mut}">溫度</text>
        <path d="M 52,78 Q 146,72 194,30 Q 222,28 242,82" fill="none" stroke="{c1}" stroke-width="2.1"/>
        <line x1="198" y1="30" x2="198" y2="82" stroke="{mut}" stroke-width="0.9" stroke-dasharray="3,2"/>
        <text x="198" y="93" text-anchor="middle" font-size="8" font-weight="700" fill="{ink}">37°C</text>
        <text x="62" y="54" font-size="8" font-weight="700" fill="{c2}">{t_lo}</text>
        <text x="242" y="54" font-size="8" font-weight="800" fill="{cf}">{t_hi}</text>

        <!-- Right: pH curves -->
        <rect x="350" y="3" width="336" height="96" rx="5" fill="#fff" stroke="{c2}" stroke-width="1"/>
        <text x="362" y="17" font-size="9" font-weight="800" fill="{c2}">② 酸鹼值（pH）對三種消化酵素的影響</text>
        <line x1="388" y1="82" x2="668" y2="82" stroke="{ink}" stroke-width="1.2"/>
        <line x1="388" y1="82" x2="388" y2="24" stroke="{ink}" stroke-width="1.2"/>
        <text x="383" y="34" text-anchor="end" font-size="8" fill="{mut}">活性</text>
        <text x="670" y="85" font-size="8" fill="{mut}">pH</text>
        <!-- Stomach pH ~2 -->
        <path d="M 398,81 Q 428,28 458,81" fill="none" stroke="{cf}" stroke-width="1.8"/>
        <text x="428" y="30" text-anchor="middle" font-size="7.8" font-weight="700" fill="{cf}">胃蛋白酶</text>
        <text x="428" y="93" text-anchor="middle" font-size="7.8" fill="{mut}">酸(2)</text>
        <!-- Saliva pH ~7 -->
        <path d="M 480,81 Q 518,30 556,81" fill="none" stroke="{c1}" stroke-width="1.8"/>
        <text x="518" y="30" text-anchor="middle" font-size="7.8" font-weight="700" fill="{c1}">唾液澱粉酶</text>
        <text x="518" y="93" text-anchor="middle" font-size="7.8" fill="{mut}">中(7)</text>
        <!-- Intestine pH ~8-9 -->
        <path d="M 556,81 Q 604,30 652,81" fill="none" stroke="{c2}" stroke-width="1.8" stroke-dasharray="4,2"/>
        <text x="610" y="30" text-anchor="middle" font-size="7.8" font-weight="700" fill="{c2}">胰液／腸液</text>
        <text x="604" y="93" text-anchor="middle" font-size="7.8" fill="{mut}">鹼(8)</text>
      </svg>
    </div>'''


def _svg_photosynthesis_flow(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    t_in = "水（根吸收）＋ CO₂（氣孔）" if mode == "teacher" else "＿＿（根）＋ ＿＿（氣孔）"
    t_out = "葡萄糖（養分）＋ O₂（氣孔）＋ 水" if mode == "teacher" else "＿＿＿＿ ＋ ＿＿（氣孔）＋ 水"
    t_steps = [
        ("① 丁：包鋁箔照光", "遮光做對照組"),
        ("② 丙：熱水煮沸", "軟化葉片去角質"),
        ("③ 甲：酒精隔水加熱", "溶出葉綠素褪色"),
        ("④ 乙：熱水漂洗", "洗去殘餘酒精"),
        ("⑤ 戊：滴加碘液", "照光處變藍黑色"),
    ]
    boxes = []
    w = 122
    gap = 16
    for i, (tt, ss) in enumerate(t_steps):
        x = 6 + i * (w + gap)
        boxes.append(f'''
          <rect x="{x}" y="52" width="{w}" height="38" rx="4" fill="{c2bg}" stroke="{c2}" stroke-width="1"/>
          <text x="{x+w/2}" y="67" text-anchor="middle" font-size="8.4" font-weight="800" fill="{ink}">{tt}</text>
          <text x="{x+w/2}" y="81" text-anchor="middle" font-size="7.7" fill="{mut}">{ss}</text>
        ''')
        if i < 4:
            boxes.append(f'<line x1="{x+w+2}" y1="71" x2="{x+w+gap-2}" y2="71" stroke="{c2}" stroke-width="1.3" marker-end="url(#arrP3)"/>')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 95" width="100%" height="93">
        <defs>
          <marker id="arrP3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <rect x="6" y="4" width="218" height="36" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="115" y="18" text-anchor="middle" font-size="8.3" font-weight="700" fill="{c1}">原料輸入</text>
        <text x="115" y="33" text-anchor="middle" font-size="9.4" font-weight="800" fill="{cf}">{h_fmt_svg_text(t_in)}</text>

        <line x1="226" y1="22" x2="386" y2="22" stroke="{c1}" stroke-width="1.6" marker-end="url(#arrP3)"/>
        <text x="306" y="16" text-anchor="middle" font-size="8.6" font-weight="800" fill="{ink}">陽光 ＋ 葉綠體（葉綠素）</text>
        <text x="306" y="34" text-anchor="middle" font-size="7.8" fill="{mut}">光能轉化學能（光反應產氧；碳反應合糖）</text>

        <rect x="390" y="4" width="294" height="36" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="537" y="18" text-anchor="middle" font-size="8.3" font-weight="700" fill="{c1}">產物輸出</text>
        <text x="537" y="33" text-anchor="middle" font-size="9.4" font-weight="800" fill="{cf}">{h_fmt_svg_text(t_out)}</text>

        {''.join(boxes)}
      </svg>
    </div>'''


def h_fmt_svg_text(s: str) -> str:
    return (
        s.replace("CO₂", 'CO<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">&#8203;</tspan>')
         .replace("O₂", 'O<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">&#8203;</tspan>')
    )


def _svg_digest_tract(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    organs = [
        ("口腔", "澱粉初分解"),
        ("咽・食道", "蠕動無消化"),
        ("胃", "蛋白質初分解"),
        ("小腸", "全分解＋吸收"),
        ("大腸", "吸收水分"),
        ("肛門", "排遺（非排泄）"),
    ]
    parts = []
    w = 96
    gap = 20
    for i, (nm, desc) in enumerate(organs):
        x = 6 + i * (w + gap)
        hl = (i == 3)
        parts.append(f'''
          <rect x="{x}" y="8" width="{w}" height="42" rx="5" fill="{c2bg if hl else c1bg}" stroke="{c2 if hl else c1}" stroke-width="{1.5 if hl else 1.1}"/>
          <text x="{x+w/2}" y="26" text-anchor="middle" font-size="9.8" font-weight="800" fill="{cf if hl else ink}">{nm}</text>
          <text x="{x+w/2}" y="42" text-anchor="middle" font-size="7.8" fill="{mut}">{desc}</text>
        ''')
        if i < len(organs) - 1:
            parts.append(f'<line x1="{x+w+2}" y1="29" x2="{x+w+gap-2}" y2="29" stroke="{ink}" stroke-width="1.4" marker-end="url(#arrD3)"/>')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 56" width="100%" height="54">
        <defs>
          <marker id="arrD3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{ink}"/>
          </marker>
        </defs>
        {''.join(parts)}
      </svg>
    </div>'''


def _svg_digest_atlas_labeled(img_uri: str, p: dict, mode: str) -> str:
    c1 = p["primary"]
    c2 = p["accent"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    filt = ' style="filter:grayscale(100%) contrast(1.06);"' if mode == "student" else ""
    c_tract = c1
    c_gland = ans if mode == "teacher" else ink
    # Image placed at x=88, y=4, width=102, height=252 (exact aspect 442/1100 = 0.402)
    left_labels = [
        # (target_x, target_y, label_y, title, is_gland)
        (117, 46, 42, "口腔", False),
        (120, 124, 114, "肝臟*", True),
        (117, 141, 144, "膽囊*", True),
        (112, 184, 186, "大腸", False),
        (139, 247, 242, "肛門", False),
    ]
    right_labels = [
        (139, 44, 34, "唾腺*", True),
        (140, 76, 72, "咽・食道", False),
        (158, 130, 122, "胃", False),
        (152, 152, 154, "胰臟*", True),
        (144, 188, 192, "小腸", False),
    ]
    lines = []
    for tx, ty, ly, lbl, is_g in left_labels:
        col = c_gland if is_g else c_tract
        lines.append(
            f'<polyline points="72,{ly} 82,{ly} {tx},{ty}" fill="none" stroke="{col}" stroke-width="1.15"/>'
            f'<circle cx="{tx}" cy="{ty}" r="2.2" fill="{col}"/>'
            f'<text x="69" y="{ly+3.5}" text-anchor="end" font-size="10.2" font-weight="800" fill="{col}">{lbl}</text>'
        )
    for tx, ty, ly, lbl, is_g in right_labels:
        col = c_gland if is_g else c_tract
        lines.append(
            f'<polyline points="204,{ly} 194,{ly} {tx},{ty}" fill="none" stroke="{col}" stroke-width="1.15"/>'
            f'<circle cx="{tx}" cy="{ty}" r="2.2" fill="{col}"/>'
            f'<text x="207" y="{ly+3.5}" text-anchor="start" font-size="10.2" font-weight="800" fill="{col}">{lbl}</text>'
        )
    return f'''
    <div class="cap-fig-box" style="padding:2px 4px;flex-direction:column;">
      <svg viewBox="0 0 276 268" width="100%" style="max-height:178px;height:auto;" class="teach-fig-atlas">
        <image href="{img_uri}" x="88" y="4" width="102" height="252" preserveAspectRatio="xMidYMid meet"{filt}/>
        {''.join(lines)}
        <text x="138" y="265" text-anchor="middle" font-size="8.2" fill="{mut}">* 消化腺／儲液（食物不通過）</text>
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    img_cls = "cap-fig teach-fig bw" if mode == "student" else "cap-fig teach-fig"
    wide_cls = "cap-fig teach-fig-wide bw" if mode == "student" else "cap-fig teach-fig-wide"
    starch_uri = (h["assets_dir"] / "B03_starch_test.png").resolve().as_uri()
    lock_uri = (h["assets_dir"] / "B03_enzyme_lock.png").resolve().as_uri()
    atlas_uri = (h["assets_dir"] / "B03_digestive_atlas.png").resolve().as_uri()

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">養分、酵素與消化作用｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("養分與消化", [
            ("① 養分與檢驗", "試劑顏色必背", "碘液測澱粉（藍黑）；本氏液隔水加熱測糖", "糖／脂／蛋提供能量；水、礦物質、維生素不產能"),
            ("② 酵素特性", "主成分為蛋白質", "具專一性、可重複使用、受溫度與 pH 影響", "高溫或極端 pH 會永久變性失活；低溫回溫可恢復"),
            ("③ 光合作用", "植物製造養分", "葉綠體將水＋CO₂ 轉為葡萄糖＋O₂＋水", "葉片檢測五步驟：遮光→煮軟→酒精脫色→漂洗→碘液"),
            ("④ 人體消化吸收", "小腸為主戰場", "澱粉→葡萄糖、蛋白→胺基酸、脂→脂肪酸＋甘油", "膽汁不含酵素（乳化脂質）；小腸絨毛增吸收表面積"),
        ], p, mode, "bio")}
        {tb("先想想", "澱粉酶、脂肪酶、蛋白酶分別催化三種不同養分，那這三種酵素「本身」的主要成分各是什麼？", "全都是「蛋白質」！酵素以受質命名，但不管作用對象是誰，酵素本身的主要成分一律為蛋白質（109 會考原題）。",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">養分分類與兩大必考檢驗試劑</span></div>
        <span class="badge-tag">試劑顏色序</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:16%">檢驗試劑</th><th style="width:18%">檢驗對象</th><th style="width:15%">原色</th><th style="width:18%">操作條件</th><th style="width:33%">反應變色與判讀重點</th></tr>
          </thead>
          <tbody>
            <tr><td><b>{b("碘液", 2.8)}</b></td><td>{b("澱粉", 2.8)}</td><td>黃褐色</td><td>直接滴加（免加熱）</td><td class="left">遇澱粉變 <b>{b("藍黑色", 3.2)}</b>（遇葡萄糖不變色）</td></tr>
            <tr><td><b>{b("本氏液", 3.2)}</b></td><td>{b("葡萄糖", 3.2)}（小分子糖）</td><td>淡藍色</td><td>必須 <b>{b("隔水加熱", 3.8)}</b></td><td class="left">濃低→高：藍→{b("綠→黃→橙→紅", 5.8)}</td></tr>
          </tbody>
        </table>
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 產生能量的三大養分（每克熱量）</div>
            <ul class="bullet-list">
              <li><b>醣類</b>（4 大卡/g）：主要能量來源，分解成葡萄糖。</li>
              <li><b>蛋白質</b>（4 大卡/g）：構成組織與酵素，分解成胺基酸。</li>
              <li><b>脂質</b>（{b("9", 1.8)} 大卡/g）：熱量最高，分解成脂肪酸＋甘油。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 不提供能量但不可或缺</div>
            <ul class="bullet-list">
              <li><b>水</b>：良好溶劑、參與反應與調節體溫。</li>
              <li><b>礦物質</b>：鈣（骨骼／血鈣）、鐵（血紅素）。</li>
              <li><b>維生素</b>：維持正常生理機能（缺乏易生病）。</li>
            </ul>
          </div>
        </div>
        {tb("實驗雙重檢測", "澱粉液加澱粉酶作用後，若「碘液變藍黑、本氏液加熱不變色」，代表這份澱粉酶怎麼了？", "澱粉還在、完全沒有產生葡萄糖 → 此澱粉酶「已完全失去作用」（114 會考原題概念）！",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">酵素（酶）的專一性與溫度／pH 曲線</span></div>
        <span class="badge-tag">會考最高頻</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:0.72fr 1.58fr;gap:7px;align-items:center;">
          <div class="cap-fig-box" style="padding:3px 4px;">
            <img class="{img_cls}" src="{lock_uri}" style="max-height:112px;">
          </div>
          {_svg_enzyme_curves(p, mode)}
        </div>
        <div class="lead-line" style="font-size:8.4pt;">
          ▸ <b>酵素四特性：</b>① 主成分為{b("蛋白質", 3.2)} ② 具{b("專一性", 3.2)}（活性位與受質形狀互補）③ 反應前後不消耗，可{b("重複使用", 3.8)} ④ 改變反應速率。
        </div>
        {tb("108 & 110 會考雙殺", "若某酵素最適 pH＝8、但在 pH＜5 會完全破壞，吃進肚子依序經過口腔→胃→小腸，到達小腸時還有活性嗎？", "沒有！經過強酸的胃（pH≈2）時已被永久破壞變性，就算後來進到弱鹼性的小腸也無法恢復活性！",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">光合作用與葉片澱粉檢測實驗（素養必考圖）</span></div>
        <span class="badge-tag">實驗排序必考</span>
      </div>
      <div class="slide-content">
        <div class="lead-line" style="font-size:8.4pt;">
          ▸ <b>光合作用（葉綠體）：</b>水（根）＋ {b("CO<sub>2</sub>", 2.4)}（氣孔） ──［陽光＋葉綠素］──▶ {b("葡萄糖", 3.2)} ＋ {b("O<sub>2</sub>", 2.2)}（氣孔）＋ 水
        </div>
        <div class="cap-fig-box" style="padding:4px 8px;">
          <img class="{wide_cls}" src="{starch_uri}" style="max-height:112px;">
        </div>
        <div class="note-strip">
          <b>看圖排正確順序：</b>丁（包鋁箔照光）→ {b("丙", 1.8)}（沸水軟化去角質）→ {b("甲", 1.8)}（酒精<b>{b("隔水加熱", 3.6)}</b>去葉綠素）→ {b("乙", 1.8)}（熱水漂洗）→ {b("戊", 1.8)}（滴碘液；照光處藍黑）。
        </div>
        {tb("實驗追問", "① 步驟甲為何必須「酒精隔水加熱」？② 為何要先除去葉綠素再滴碘液？", "① 酒精易燃，忌明火直接加熱以防起火；② 避免原本的「綠色葉綠素」干擾後續碘液變藍黑色的呈色觀察！",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">人體消化系統：完整消化道構造與五大消化腺</span></div>
        <span class="badge-tag">必考解剖圖</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.46fr 0.74fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:4px;">
            <div class="lead-line" style="font-size:8.2pt;">
              ▸ <b>消化道順序：</b>口腔 → 咽 → 食道 → {b("胃", 1.8)} → {b("小腸", 2.4)} → 大腸 → 肛門（排遺）
            </div>
            <table class="tbl">
              <thead>
                <tr><th style="width:14%">消化腺</th><th style="width:14%">消化液</th><th style="width:13%">作用處</th><th style="width:59%">酸鹼性與核心消化功能</th></tr>
              </thead>
              <tbody>
                <tr><td>唾腺</td><td>唾液</td><td>口腔</td><td class="left">中性；澱粉酶分解{b("澱粉", 2.4)}</td></tr>
                <tr><td>胃腺</td><td>胃液</td><td>胃</td><td class="left">強酸；鹽酸殺菌＋蛋白酶分解{b("蛋白質", 3.0)}</td></tr>
                <tr class="highlight-row"><td><b>肝臟</b></td><td><b>膽汁</b></td><td>小腸</td><td class="left">弱鹼（儲膽囊）；<b>{b("不含酵素", 3.6)}</b>，物理{b("乳化脂質", 3.6)}</td></tr>
                <tr><td>胰臟</td><td>胰液</td><td>小腸</td><td class="left">弱鹼；多種酵素分解醣類、蛋白質、{b("脂質", 2.4)}</td></tr>
                <tr><td>腸腺</td><td>腸液</td><td>小腸</td><td class="left">弱鹼；完成醣類（→葡萄糖）與蛋白質（→胺基酸）分解</td></tr>
              </tbody>
            </table>
          </div>
          {_svg_digest_atlas_labeled(atlas_uri, p, mode)}
        </div>
        {tb("106 會考原題", "若人體連接膽囊與小腸的「膽管」發生阻塞，哪一種養分的消化功能會最明顯下降？", "「脂質」！膽汁無法送進小腸把大油滴乳化成小脂肪球，會大幅降低胰液酵素分解脂質的效率。",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">養分吸收：小腸絨毛與三大表面積類比</span></div>
        <span class="badge-tag">跨章統整</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card-soft">
            <div class="card-title">▸ 小腸為何是「吸收」的主戰場？</div>
            <ul class="bullet-list">
              <li>管壁極長且布滿指狀突起——<b>{b("絨毛", 2.8)}</b>，大幅增加吸收表面積。</li>
              <li>絨毛內密布微血管（吸收水、葡萄糖、胺基酸）與乳糜管（吸收脂肪酸等）。</li>
              <li>大腸僅吸收剩餘水分與少數無機鹽，未消化殘渣經肛門排出稱為「<b>{b("排遺", 2.8)}</b>」（非排泄！）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 國中生物「三大增大表面積」構造必考類比</div>
            <table class="tbl" style="margin-top:2px;">
              <thead><tr><th>構造</th><th>所在生物／器官</th><th>交換或吸收物質</th></tr></thead>
              <tbody>
                <tr><td><b>小腸絨毛</b></td><td>動物小腸內壁</td><td>吸收小分子養分</td></tr>
                <tr><td><b>{b("肺泡", 2.6)}</b></td><td>動物肺臟末端</td><td>氣體交換（O<sub>2</sub>/CO<sub>2</sub>）</td></tr>
                <tr><td><b>{b("根毛", 2.6)}</b></td><td>植物根部表皮</td><td>吸收水分與礦物質</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="note-strip"><b>消化道內食物會經過肝臟或胰臟嗎？</b>「不會！」肝臟與胰臟屬消化腺，僅靠導管把膽汁與胰液送入小腸。</div>
        {tb("觀念收束", "為什麼吃下的澱粉、蛋白質和脂質「一定」要先經過消化作用，才能被小腸絨毛吸收進入血液？", "因為澱粉、蛋白質、脂質都是大分子，無法通過細胞膜；唯有分解成葡萄糖、胺基酸、脂肪酸與甘油等小分子才能吸收！",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
