"""B04｜生物的運輸與免疫防禦（6 張教學投影片）"""


def _svg_plant_stem_compare(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    xyl_fill = "#DCFCE7" if mode == "teacher" else "#D1D5DB"
    phl_fill = "#FEF3C7" if mode == "teacher" else "#F3F4F6"
    t_in = "內側：木質部（運水向上）" if mode == "teacher" else "內側：＿＿部（運＿向上）"
    t_out = "外側：韌皮部（運養分雙向）" if mode == "teacher" else "外側：＿＿部（運＿＿雙向）"
    # Draw 8 bundles arranged in a ring for dicot
    import math
    ring_bundles = []
    cx, cy, r = 98, 52, 26
    for i in range(8):
        ang = i * (2 * math.pi / 8)
        bx, by = cx + r * math.cos(ang), cy + r * math.sin(ang)
        ox, oy = cx + (r + 5) * math.cos(ang), cy + (r + 5) * math.sin(ang)
        ix, iy = cx + (r - 4) * math.cos(ang), cy + (r - 4) * math.sin(ang)
        ring_bundles.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="4.2" fill="{phl_fill}" stroke="{c2}" stroke-width="0.9"/>')
        ring_bundles.append(f'<circle cx="{ix:.1f}" cy="{iy:.1f}" r="4.2" fill="{xyl_fill}" stroke="{c1}" stroke-width="0.9"/>')
    # Monocot scattered dots
    scat = [(414, 34), (434, 46), (402, 54), (426, 68), (446, 56), (416, 72), (438, 34), (420, 48)]
    mono_bundles = "".join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{xyl_fill}" stroke="{ink}" stroke-width="0.9"/>' for x, y in scat)

    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 98" width="100%" height="96">
        <!-- Left: Dicot ring stem -->
        <rect x="4" y="3" width="356" height="92" rx="5" fill="#fff" stroke="{c1}" stroke-width="1"/>
        <text x="16" y="16" font-size="9" font-weight="800" fill="{c1}">① 雙子葉植物莖（環狀排列・具形成層可加粗）</text>
        <circle cx="{cx}" cy="{cy}" r="38" fill="#F8FAFC" stroke="{ink}" stroke-width="1.3"/>
        <circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{cf}" stroke-width="1" stroke-dasharray="3,2"/>
        {''.join(ring_bundles)}
        <line x1="132" y1="36" x2="162" y2="36" stroke="{c2}" stroke-width="1.1"/>
        <text x="166" y="39" font-size="8.7" font-weight="800" fill="{cf}">{t_out}</text>
        <line x1="124" y1="53" x2="162" y2="53" stroke="{cf}" stroke-width="1.1"/>
        <text x="166" y="56" font-size="8.4" font-weight="700" fill="{ink}">中間虛線：形成層（細胞分裂）</text>
        <line x1="118" y1="68" x2="162" y2="71" stroke="{c1}" stroke-width="1.1"/>
        <text x="166" y="74" font-size="8.7" font-weight="800" fill="{cf}">{t_in}</text>
        <text x="166" y="88" font-size="7.9" fill="{mut}">口訣：「內木外韌」｜例：榕樹、向日葵</text>

        <!-- Right: Monocot scattered stem + wood/bark -->
        <rect x="370" y="3" width="316" height="92" rx="5" fill="#fff" stroke="{c2}" stroke-width="1"/>
        <text x="382" y="16" font-size="9" font-weight="800" fill="{c2}">② 單子葉植物莖（散生）＆ 木本年輪</text>
        <circle cx="424" cy="54" r="32" fill="#F8FAFC" stroke="{ink}" stroke-width="1.3"/>
        {mono_bundles}
        <text x="424" y="92" text-anchor="middle" font-size="7.7" fill="{mut}">散生（玉米、竹子）</text>
        <line x1="468" y1="24" x2="468" y2="88" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="478" y="35" font-size="8.5" font-weight="800" fill="{ink}">木本樹幹由外而內：</text>
        <text x="478" y="50" font-size="8.3" fill="{ink}">• <tspan font-weight="800">樹皮</tspan>＝形成層（不含）以外（含韌皮部）</text>
        <text x="478" y="64" font-size="8.3" fill="{ink}">• <tspan font-weight="800">木材</tspan>＝老化無功能之木質部</text>
        <text x="478" y="78" font-size="8.3" fill="{ink}">• <tspan font-weight="800">年輪</tspan>＝木質部季節生長差異</text>
        <text x="478" y="90" font-size="7.8" fill="{mut}">（春夏細胞大且色淺；秋冬小且色深）</text>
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


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    img_cls = "cap-fig teach-fig bw" if mode == "student" else "cap-fig teach-fig"
    trans_uri = (h["assets_dir"] / "B04_transpiration.png").resolve().as_uri()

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
                <li><b>右圖實驗判讀</b>：葉片愈多（如 2、4 號及甲組）→ 蒸散愈旺盛 → 水位下降愈多、紅墨水染色愈快！</li>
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
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">心臟四腔室與人體雙循環（課本標準簡圖）</span></div>
        <span class="badge-tag">循環核心</span>
      </div>
      <div class="slide-content">
        {_svg_double_circulation(p, mode)}
        <div class="note-strip">
          <b>絕對鐵則（必防陷阱）：</b>① 血管命名看方向：離開心臟＝<b>動脈</b>、流回心臟＝<b>靜脈</b>！<b>動脈≠充氧血</b>（{b("肺動脈", 3.2)}為缺氧血）；<b>靜脈≠缺氧血</b>（{b("肺靜脈", 3.2)}為充氧血）。② 心房與心室間、心室與動脈間及靜脈內皆有<b>瓣膜</b>防止血液逆流。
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
