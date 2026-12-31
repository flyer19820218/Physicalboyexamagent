"""B04｜生物的運輸與免疫防禦（6 張教學投影片）"""


def _svg_plant_stem_compare(p: dict, mode: str) -> str:
    import math
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    phl_c = "#2563EB"  # Outer phloem (blue, textbook standard)
    xyl_c = "#D97706"  # Inner xylem (orange-brown, textbook standard)
    stem_bg = "#FEFCE8" if mode == "teacher" else "#FFFFFF"

    t_out = "外側（藍）：韌皮部（運養分雙向）" if mode == "teacher" else "外側：＿＿部（運＿＿雙向）"
    t_cam = "中間環：形成層（細胞分裂加粗）" if mode == "teacher" else "中間環：＿＿層（細胞分裂）"
    t_in = "內側（橘）：木質部（運水向上）" if mode == "teacher" else "內側：＿＿部（運＿向上）"

    def oval_bundle(cx: float, cy: float, ang_rad: float, rx: float, ry: float, with_cambium: bool) -> str:
        # Local coords: y < 0 is OUTWARD (phloem, blue), y > 0 is INWARD (xylem, orange)
        deg = math.degrees(ang_rad) + 90.0
        if with_cambium:
            # Outer cap (y: -ry .. -1.2), white cambium band (-1.2 .. +1.2), inner cap (+1.2 .. +ry)
            return (
                f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({deg:.1f})">'
                f'<path d="M {-rx:.1f},-1.1 A {rx:.1f},{ry:.1f} 0 0,1 {rx:.1f},-1.1 Z" fill="{phl_c}" stroke="{ink}" stroke-width="0.8"/>'
                f'<path d="M {-rx:.1f},1.1 A {rx:.1f},{ry:.1f} 0 0,0 {rx:.1f},1.1 Z" fill="{xyl_c}" stroke="{ink}" stroke-width="0.8"/>'
                f'<rect x="{-rx:.1f}" y="-1.1" width="{2*rx:.1f}" height="2.2" fill="#FFFFFF" stroke="{ink}" stroke-width="0.5"/>'
                f'</g>'
            )
        return (
            f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({deg:.1f})">'
            f'<path d="M {-rx:.1f},0 A {rx:.1f},{ry:.1f} 0 0,1 {rx:.1f},0 Z" fill="{phl_c}" stroke="{ink}" stroke-width="0.7"/>'
            f'<path d="M {-rx:.1f},0 A {rx:.1f},{ry:.1f} 0 0,0 {rx:.1f},0 Z" fill="{xyl_c}" stroke="{ink}" stroke-width="0.7"/>'
            f'</g>'
        )

    # Left stem: Dicot (center 74, 65, outer r=36, inner epid r=33.2, bundle ring r=23.5)
    dcx, dcy, dr = 74.0, 66.0, 35.0
    if mode == "teacher":
        dicot_inner = [
            f'<circle cx="{dcx}" cy="{dcy}" r="24.6" fill="none" stroke="{ink}" stroke-width="0.8"/>',
            f'<circle cx="{dcx}" cy="{dcy}" r="22.4" fill="none" stroke="{ink}" stroke-width="0.8"/>',
        ]
        for i in range(8):
            ang = i * (2 * math.pi / 8)
            bx = dcx + 23.5 * math.cos(ang)
            by = dcy + 23.5 * math.sin(ang)
            dicot_inner.append(oval_bundle(bx, by, ang, 4.3, 6.8, True))
        # Pointer lines hitting the right-side bundles cleanly (0 deg = right, -45 deg = top-right, +45 deg = bot-right)
        ang_top = -math.pi / 4
        pt_out_x, pt_out_y = dcx + 27.5 * math.cos(ang_top), dcy + 27.5 * math.sin(ang_top)
        pt_cam_x, pt_cam_y = dcx + 23.5, dcy
        ang_bot = math.pi / 4
        pt_in_x, pt_in_y = dcx + 19.5 * math.cos(ang_bot), dcy + 19.5 * math.sin(ang_bot)
        dicot_ptrs = (
            f'<polyline points="{pt_out_x:.1f},{pt_out_y:.1f} 122,42 134,42" fill="none" stroke="{phl_c}" stroke-width="1.2"/>'
            f'<circle cx="{pt_out_x:.1f}" cy="{pt_out_y:.1f}" r="1.8" fill="{phl_c}"/>'
            f'<line x1="{pt_cam_x:.1f}" y1="{pt_cam_y:.1f}" x2="134" y2="66" stroke="{ink}" stroke-width="1.1"/>'
            f'<circle cx="{pt_cam_x:.1f}" cy="{pt_cam_y:.1f}" r="1.8" fill="{ink}"/>'
            f'<polyline points="{pt_in_x:.1f},{pt_in_y:.1f} 122,90 134,90" fill="none" stroke="{xyl_c}" stroke-width="1.2"/>'
            f'<circle cx="{pt_in_x:.1f}" cy="{pt_in_y:.1f}" r="1.8" fill="{xyl_c}"/>'
        )
    else:
        # Student mode: 100% CLEAN empty circle interior so students can draw freely with pencil!
        dicot_inner = []
        dicot_ptrs = (
            f'<line x1="111" y1="42" x2="134" y2="42" stroke="{mut}" stroke-width="1" stroke-dasharray="2,2"/>'
            f'<line x1="111" y1="66" x2="134" y2="66" stroke="{mut}" stroke-width="1" stroke-dasharray="2,2"/>'
            f'<line x1="111" y1="90" x2="134" y2="90" stroke="{mut}" stroke-width="1" stroke-dasharray="2,2"/>'
        )

    # Right stem: Monocot (center 418, 63, outer r=32)
    mcx, mcy, mr = 418.0, 62.0, 31.5
    if mode == "teacher":
        scat_pts = [
            (0.0, -21.5), (16.0, -15.5), (-15.5, -14.0), (21.5, 2.0), (-20.5, 3.0),
            (13.5, 17.5), (-14.0, 17.0), (0.5, 21.5), (-6.0, -5.0), (7.5, -4.0),
            (-4.5, 8.5), (8.0, 7.5),
        ]
        mono_inner = []
        for dx, dy in scat_pts:
            ang = math.atan2(dy, dx)
            mono_inner.append(oval_bundle(mcx + dx, mcy + dy, ang, 2.6, 4.0, False))
    else:
        # Student mode: 100% CLEAN empty circle interior for students to draw scattered bundles!
        mono_inner = []

    dicot_sub = "" if mode == "teacher" else f'<text x="{dcx}" y="109" text-anchor="middle" font-size="7.5" font-weight="700" fill="{mut}">（請親手畫出維管束）</text>'
    mono_sub = "散生（玉米、竹子）" if mode == "teacher" else "請畫出散生維管束"

    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 116" width="100%" height="114">
        <!-- Left card: Dicot -->
        <rect x="4" y="3" width="356" height="110" rx="5" fill="#fff" stroke="{c1}" stroke-width="1"/>
        <text x="16" y="18" font-size="9.2" font-weight="800" fill="{c1}">① 雙子葉植物莖（環狀排列・具形成層可加粗）</text>
        <circle cx="{dcx}" cy="{dcy}" r="{dr}" fill="{stem_bg}" stroke="{ink}" stroke-width="1.3"/>
        <circle cx="{dcx}" cy="{dcy}" r="{dr-2.6}" fill="none" stroke="{ink}" stroke-width="0.6"/>
        {''.join(dicot_inner)}
        {dicot_sub}
        {dicot_ptrs}
        <text x="138" y="45" font-size="8.8" font-weight="800" fill="{phl_c if mode=='teacher' else cf}">{t_out}</text>
        <text x="138" y="69" font-size="8.6" font-weight="800" fill="{ink if mode=='teacher' else cf}">{t_cam}</text>
        <text x="138" y="93" font-size="8.8" font-weight="800" fill="{xyl_c if mode=='teacher' else cf}">{t_in}</text>
        <text x="138" y="108" font-size="7.9" fill="{mut}">口訣：「內木外韌」｜例：榕樹、向日葵</text>

        <!-- Right card: Monocot + Woody trunk -->
        <rect x="370" y="3" width="316" height="110" rx="5" fill="#fff" stroke="{c2}" stroke-width="1"/>
        <text x="382" y="18" font-size="9.2" font-weight="800" fill="{c2}">② 單子葉植物莖（散生）＆ 木本年輪</text>
        <circle cx="{mcx}" cy="{mcy}" r="{mr}" fill="{stem_bg}" stroke="{ink}" stroke-width="1.3"/>
        <circle cx="{mcx}" cy="{mcy}" r="{mr-2.4}" fill="none" stroke="{ink}" stroke-width="0.6"/>
        {''.join(mono_inner)}
        <text x="{mcx}" y="108" text-anchor="middle" font-size="7.8" font-weight="{700 if mode=='student' else 400}" fill="{mut}">{mono_sub}</text>
        <line x1="464" y1="26" x2="464" y2="106" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="474" y="39" font-size="8.7" font-weight="800" fill="{ink}">木本樹幹由外而內：</text>
        <text x="474" y="56" font-size="8.4" fill="{ink}">• <tspan font-weight="800">樹皮</tspan>＝形成層（不含）以外（含韌皮部）</text>
        <text x="474" y="72" font-size="8.4" fill="{ink}">• <tspan font-weight="800">木材</tspan>＝老化無功能之木質部</text>
        <text x="474" y="88" font-size="8.4" fill="{ink}">• <tspan font-weight="800">年輪</tspan>＝木質部季節生長差異</text>
        <text x="474" y="102" font-size="7.9" fill="{mut}">（春夏細胞大且色淺；秋冬小且色深）</text>
      </svg>
    </div>'''


def _svg_double_circulation(p: dict, mode: str) -> str:
    """100% scientifically accurate textbook double-circulation diagram."""
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    oxy_c = "#DC2626" if mode == "teacher" else "#111827"
    oxy_bg = "#FEE2E2" if mode == "teacher" else "#E5E7EB"
    deo_c = "#1D4ED8" if mode == "teacher" else "#4B5563"
    deo_bg = "#DBEAFE" if mode == "teacher" else "#F3F4F6"

    t_pa = "肺動脈（缺氧血）" if mode == "teacher" else "＿＿＿（＿＿血）"
    t_pv = "肺靜脈（充氧血）" if mode == "teacher" else "＿＿＿（＿＿血）"
    t_ao = "主動脈（充氧血）" if mode == "teacher" else "＿＿＿（＿＿血）"
    t_vc = "上下腔靜脈（缺氧血）" if mode == "teacher" else "＿＿＿＿＿（＿＿血）"

    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 124" width="100%" height="122">
        <defs>
          <marker id="arrDeo" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{deo_c}"/>
          </marker>
          <marker id="arrOxy" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{oxy_c}"/>
          </marker>
        </defs>
        <!-- Top: Lung capillaries -->
        <rect x="242" y="4" width="206" height="22" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.2"/>
        <text x="345" y="18.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c1}">肺泡微血管（獲 O<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">、排 CO</tspan><tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">）</tspan></text>

        <!-- Center: Heart 4 chambers (anatomical: viewer LEFT = Right heart, viewer RIGHT = Left heart) -->
        <rect x="260" y="38" width="84" height="24" rx="3" fill="{deo_bg}" stroke="{deo_c}" stroke-width="1.2"/>
        <text x="302" y="53.5" text-anchor="middle" font-size="9.4" font-weight="800" fill="{ink}">右心房</text>
        <rect x="260" y="62" width="84" height="24" rx="3" fill="{deo_bg}" stroke="{deo_c}" stroke-width="1.2"/>
        <text x="302" y="77.5" text-anchor="middle" font-size="9.4" font-weight="800" fill="{ink}">右心室</text>

        <rect x="346" y="38" width="84" height="24" rx="3" fill="{oxy_bg}" stroke="{oxy_c}" stroke-width="1.2"/>
        <text x="388" y="53.5" text-anchor="middle" font-size="9.4" font-weight="800" fill="{ink}">左心房</text>
        <rect x="346" y="62" width="84" height="24" rx="3" fill="{oxy_bg}" stroke="{oxy_c}" stroke-width="1.2"/>
        <text x="388" y="77.5" text-anchor="middle" font-size="9.4" font-weight="800" fill="{ink}">左心室</text>

        <!-- Internal chamber arrows (atrium -> ventricle) -->
        <line x1="302" y1="59" x2="302" y2="65" stroke="{deo_c}" stroke-width="1.6" marker-end="url(#arrDeo)"/>
        <line x1="388" y1="59" x2="388" y2="65" stroke="{oxy_c}" stroke-width="1.6" marker-end="url(#arrOxy)"/>

        <!-- Bottom: Systemic body capillaries -->
        <rect x="228" y="98" width="234" height="22" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.2"/>
        <text x="345" y="112.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c2}">全身微血管（送 O<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2"> 養分、收 CO</tspan><tspan dy="2" font-size="72%">2</tspan><tspan dy="-2"> 廢物）</tspan></text>

        <!-- Pulmonary Artery: 右心室 -> 肺微血管 (DEOX!) -->
        <polyline points="260,74 172,74 172,15 239,15" fill="none" stroke="{deo_c}" stroke-width="1.9" marker-end="url(#arrDeo)"/>
        <text x="164" y="34" text-anchor="end" font-size="8.8" font-weight="800" fill="{cf}">{t_pa}</text>
        <text x="164" y="46" text-anchor="end" font-size="7.8" fill="{mut}">肺循環出發</text>

        <!-- Pulmonary Vein: 肺微血管 -> 左心房 (OXY!) -->
        <polyline points="448,15 518,15 518,50 433,50" fill="none" stroke="{oxy_c}" stroke-width="1.9" marker-end="url(#arrOxy)"/>
        <text x="526" y="34" font-size="8.8" font-weight="800" fill="{cf}">{t_pv}</text>
        <text x="526" y="46" font-size="7.8" fill="{mut}">肺循環回心</text>

        <!-- Aorta: 左心室 -> 全身微血管 (OXY!) -->
        <polyline points="430,74 518,74 518,109 465,109" fill="none" stroke="{oxy_c}" stroke-width="1.9" marker-end="url(#arrOxy)"/>
        <text x="526" y="88" font-size="8.8" font-weight="800" fill="{cf}">{t_ao}</text>
        <text x="526" y="100" font-size="7.8" fill="{mut}">體循環出發（心肌最厚）</text>

        <!-- Vena Cava: 全身微血管 -> 右心房 (DEOX!) -->
        <polyline points="228,109 116,109 116,50 257,50" fill="none" stroke="{deo_c}" stroke-width="1.9" marker-end="url(#arrDeo)"/>
        <text x="108" y="84" text-anchor="end" font-size="8.8" font-weight="800" fill="{cf}">{t_vc}</text>
        <text x="108" y="96" text-anchor="end" font-size="7.8" fill="{mut}">體循環回心</text>
      </svg>
    </div>'''


def _svg_heart_anatomy_labeled(img_uri: str, p: dict, mode: str) -> str:
    ink, ans = p["ink"], p["ans"]
    filt = ' style="filter:grayscale(100%) contrast(1.06);"' if mode == "student" else ""
    c_oxy = "#B91C1C" if mode == "teacher" else ink
    c_deo = "#1D4ED8" if mode == "teacher" else ink
    # Aspect ratio of B04_heart_circulation.png is 2741 / 2485 = 1.103 -> viewBox 310 x 282
    lbl_ao = "主動脈的充氧血送至全身" if mode == "teacher" else "＿＿＿的充氧血送至全身"
    lbl_pa = "肺動脈的缺氧血送至肺" if mode == "teacher" else "＿＿＿的缺氧血送至肺"
    return f'''
    <div class="cap-fig-box" style="padding:2px 4px;">
      <svg viewBox="0 0 310 282" width="100%" style="max-height:178px;height:auto;" class="teach-fig-atlas">
        <image href="{img_uri}" x="0" y="0" width="310" height="282" preserveAspectRatio="xMidYMid meet"{filt}/>
        <!-- Corrected top captions cleanly aligned above the two original brown pointer lines -->
        <text x="86" y="16" text-anchor="middle" font-size="11.2" font-weight="800" fill="{c_oxy}">{lbl_ao}</text>
        <text x="230" y="16" text-anchor="middle" font-size="11.2" font-weight="800" fill="{c_deo}">{lbl_pa}</text>
        <!-- Crisp 4-chamber mini tags placed clear of the cute heart faces -->
        <rect x="92" y="140" width="38" height="14" rx="3" fill="rgba(255,255,255,0.88)" stroke="{c_deo}" stroke-width="0.7"/>
        <text x="111" y="150.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c_deo}">右心房</text>
        <rect x="110" y="198" width="38" height="14" rx="3" fill="rgba(255,255,255,0.88)" stroke="{c_deo}" stroke-width="0.7"/>
        <text x="129" y="208.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c_deo}">右心室</text>
        <rect x="172" y="138" width="38" height="14" rx="3" fill="rgba(255,255,255,0.88)" stroke="{c_oxy}" stroke-width="0.7"/>
        <text x="191" y="148.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c_oxy}">左心房</text>
        <rect x="196" y="196" width="38" height="14" rx="3" fill="rgba(255,255,255,0.88)" stroke="{c_oxy}" stroke-width="0.7"/>
        <text x="215" y="206.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c_oxy}">左心室</text>
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    img_cls = "cap-fig teach-fig bw" if mode == "student" else "cap-fig teach-fig"
    trans_uri = (h["assets_dir"] / "B04_transpiration.png").resolve().as_uri()
    heart_uri = (h["assets_dir"] / "B04_heart_circulation.png").resolve().as_uri()

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">生物的運輸與免疫防禦｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("運輸與免疫", [
            ("① 植物維管束", "內木外韌口訣", "木質部（內）單向運水；韌皮部（外）雙向運養分", "雙子葉環狀有形成層（年輪）；單子葉散生無年輪"),
            ("② 蒸散與氣孔", "水分上升動力", "水分由氣孔蒸散，拉動木質部水柱向上運輸", "白天保衛細胞吸水使氣孔張開；塗凡士林阻斷蒸散"),
            ("③ 人體雙循環", "心房收・心室打", "體循環（左室→主動脈→全身→右房）＋肺循環", "動脈≠充氧血（肺動脈缺氧）；靜脈≠缺氧血（肺靜脈充氧）"),
            ("④ 淋巴與防禦", "三道免疫防線", "組織液→淋巴管→淋巴結→靜脈（淋巴管無紅血球）", "皮膜阻隔→發炎吞噬（非專一）→抗體免疫（專一＋記憶）"),
        ], p, mode, "bio")}
        {tb("先想想", "從左手背靜脈或右手臂靜脈注射藥劑，哪一隻手的藥劑會先進入「左心房」？", "都不會先到左心房！左右手靜脈血皆屬體循環，一定都經由上腔靜脈「最先進入右心房」（107 會考原題）！",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">植物的運輸構造：維管束、樹皮與年輪</span></div>
        <span class="badge-tag">內木外韌</span>
      </div>
      <div class="slide-content">
        {_svg_plant_stem_compare(p, mode)}
        <div class="note-strip">
          <b>環狀剝皮必考：</b>剝去整圈樹皮會切斷外側「<b>{b("韌皮部", 3.2)}</b>」→ 葉片養分無法送往根部 → 根部先餓死 → 整棵樹死亡！（木質部未斷，短期仍可運水）。
        </div>
        {tb("會考實驗題", "介殼蟲把口器刺進樹枝「韌皮部」吸食汁液，它吸到的主要物質是什麼？若想測植物蒸散速率又該探測哪個部位？", "介殼蟲吸取韌皮部的「有機養分（醣類）」；探測蒸散速率須測運輸水分的內側「木質部」（104、114 會考雙題）。",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">蒸散作用實驗與氣孔開合機制</span></div>
        <span class="badge-tag">水分上升動力</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.52fr 0.58fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:5px;">
            <div class="card-soft">
              <div class="card-title">▸ 植物水分上升動力與經典實驗（見右圖）</div>
              <ul class="bullet-list">
                <li>水分由氣孔散失稱為 <b>{b("蒸散作用", 3.8)}</b>，是拉動木質部水柱向上運送的「<b>最主要動力</b>」（根部由 <b>{b("根毛", 2.4)}</b> 擴大吸水面積）。</li>
                <li><b>右圖實驗判讀</b>：葉片愈多（如 2 號及甲組）→ 蒸散愈旺盛 → 水位下降愈多、木質部紅紋上升愈高！</li>
              </ul>
            </div>
            <div class="card">
              <div class="card-title">▸ 保衛細胞控制氣孔開合＆運輸方向</div>
              <ul class="bullet-list">
                <li><b>白天有光</b>：保衛細胞 {b("吸水膨脹", 3.6)} → 氣孔 <b>{b("張開", 2.4)}</b>；夜晚缺水 → 關閉。</li>
                <li><b>運輸方向</b>：木質部＝<b>{b("由下往上單向", 5.0)}</b>；韌皮部＝<b>{b("上下雙向", 3.6)}</b>。</li>
              </ul>
            </div>
          </div>
          <div class="cap-fig-box" style="padding:3px 5px;">
            <img class="{img_cls}" src="{trans_uri}" style="max-height:158px;">
          </div>
        </div>
        {tb("觀念驗證", "將植物葉片的下表皮塗滿不透氣的凡士林，或如右圖乙組把葉片全剪除，對水分上升速率有何影響？", "氣孔被封閉或失去葉片會使蒸散作用大幅減慢，拉動水分上升的動力減弱，量筒水位幾乎不降、染色極慢！",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">心臟四腔室與人體雙循環（構造與血流）</span></div>
        <span class="badge-tag">循環核心</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.05fr 1.08fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:5px;">
            <div class="card-soft">
              <div class="card-title">▸ 兩大血液循環路徑（上房收血・下室打血）</div>
              <ul class="bullet-list">
                <li><b>體循環（大循環）</b>：{b("左心室", 3.0)}（最厚）→ 主動脈 → 全身微血管 → 上下腔靜脈 → <b>{b("右心房", 3.0)}</b>。</li>
                <li><b>肺循環（小循環）</b>：{b("右心室", 3.0)} → 肺動脈 → 肺泡微血管（換氣）→ 肺靜脈 → <b>{b("左心房", 3.0)}</b>。</li>
              </ul>
            </div>
            <div class="card">
              <div class="card-title">▸ 會考必防兩大陷阱</div>
              <ul class="bullet-list">
                <li><b>動脈≠充氧血</b>：{b("肺動脈", 3.0)}為缺氧血；<b>靜脈≠缺氧血</b>：{b("肺靜脈", 3.0)}為充氧血！（血管依「進出心臟」命名）</li>
                <li><b>{b("瓣膜", 2.4)}</b>：位於心房與心室間、心室與動脈間及靜脈內，防止血液逆流。</li>
              </ul>
            </div>
          </div>
          <div class="cap-fig-box" style="padding:3px 5px;">
            <img class="{img_cls}" src="{heart_uri}" style="max-height:178px;">
          </div>
        </div>
        {tb("115 會考最新題", "請問「肺臟流出的血液」與「肝臟流出的血液」，各自最先進入心臟的哪一個腔室？", "回心血一律先進「心房」！肺臟流出經肺靜脈先入「左心房」；肝臟流出經下腔靜脈先入「右心房」。",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">血管、血液成分與「五大物質交換站」</span></div>
        <span class="badge-tag">老師精華整理</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card" style="padding:3px 6px;">
            <div class="card-title">▸ 三種血管比較（血壓：動＞微＞靜）</div>
            <table class="tbl">
              <thead><tr><th>血管</th><th>管壁與特色</th><th>血流速</th></tr></thead>
              <tbody>
                <tr><td><b>動脈</b></td><td class="left">最厚最具彈性（脈搏）</td><td>最快</td></tr>
                <tr><td><b>微血管</b></td><td class="left">單層細胞，{b("物質交換", 3.4)}</td><td>最慢</td></tr>
                <tr><td><b>靜脈</b></td><td class="left">較薄，具{b("瓣膜", 2.4)}防逆流</td><td>次之</td></tr>
              </tbody>
            </table>
          </div>
          <div class="card" style="padding:3px 6px;">
            <div class="card-title">▸ 血液成分（血漿 55% ＋ 血球 45%）</div>
            <table class="tbl">
              <thead><tr><th>成分</th><th>核心功能與特徵</th></tr></thead>
              <tbody>
                <tr><td><b>血漿</b></td><td class="left">運養分、CO<sub>2</sub>、廢物、激素、抗體</td></tr>
                <tr><td><b>紅血球</b></td><td class="left">雙凹無核，血紅素運 {b("O<sub>2</sub>", 2.0)}</td></tr>
                <tr><td><b>白血球</b></td><td class="left">有核最大，吞噬病原體・產抗體</td></tr>
                <tr><td><b>血小板</b></td><td class="left">最小無核，促進傷口{b("凝血", 2.4)}</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="lead-line" style="font-size:8.1pt;">
          ▸ <b>五大交換站（血液流過後變化）：</b>①<b>肺泡</b>：O<sub>2</sub>↑ CO<sub>2</sub>↓　②<b>小腸絨毛</b>：養分↑　③<b>肝臟</b>：尿素↑（氨→尿素）　④<b>腎臟</b>：尿素↓　⑤<b>一般組織</b>：O<sub>2</sub>↓ CO<sub>2</sub>↑。
        </div>
        {tb("104 會考圖表題", "若某器官流出的「靜脈」含氧量反而比流入的「動脈」還高，這個器官一定是人體哪一個器官？", "一定是「肺臟」！唯一讓血液獲得氧氣（由缺氧血變充氧血）的器官就是肺臟。",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">淋巴循環與人體防禦三道防線</span></div>
        <span class="badge-tag">防禦機制</span>
      </div>
      <div class="slide-content">
        <div class="lead-line" style="font-size:8.4pt;">
          ▸ <b>淋巴循環路徑：</b>微血管滲出部分血漿 → {b("組織液", 3.2)} → 進入 {b("淋巴管", 3.2)}（稱淋巴）→ 經 <b>淋巴結</b>（白血球過濾病原體）→ 匯回靜脈。（<b>無紅血球！</b>）
        </div>
        <table class="tbl">
          <thead>
            <tr><th style="width:15%">防禦層級</th><th style="width:16%">專一性</th><th style="width:32%">防禦構造或細胞</th><th style="width:37%">作用方式與生活實例</th></tr>
          </thead>
          <tbody>
            <tr><td><b>第一道防線</b></td><td>非專一性</td><td>{b("皮膚與黏膜", 4.6)}</td><td class="left">物理阻隔；胃酸、淚液與氣管纖毛清除異物</td></tr>
            <tr><td><b>第二道防線</b></td><td>非專一性</td><td>{b("吞噬細胞", 4.0)}（白血球）</td><td class="left">傷口「<b>發炎反應</b>」（紅腫熱痛）＋吞噬病原體</td></tr>
            <tr class="highlight-row"><td><b>第三道防線</b></td><td><b>{b("專一性", 3.2)}</b></td><td>特定白血球（淋巴球）</td><td class="left">產生專一性 <b>{b("抗體", 2.6)}</b> 並具「<b>記憶性</b>」（施打<b>疫苗</b>原理）</td></tr>
          </tbody>
        </table>
        {tb("生活免疫題", "為什麼接種流感疫苗或曾經得過水痘後，下次遇到「同一種」病原體時能快速消滅、較不易發病？", "因為啟動了第三道「專一性防禦」產生記憶性，再次入侵時可迅速大量製造對應抗體（對其他種病原體無效！）。",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
