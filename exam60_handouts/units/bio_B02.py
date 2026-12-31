"""B02｜細胞與組成生物的層次（6 張教學投影片）"""


def _svg_membrane_transport(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    fmt = h_fmt_svg = lambda s: s  # placeholder replaced below if needed
    blk_bg = "#FEE2E2" if mode == "teacher" else "#E5E7EB"
    t_dir = "直接擴散通過" if mode == "teacher" else "＿＿＿＿通過"
    t_pro = "藉蛋白質通道" if mode == "teacher" else "藉＿＿＿＿通道"
    t_big = "無法直接通過" if mode == "teacher" else "＿＿直接通過"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 88" width="100%" height="86">
        <defs>
          <marker id="arrM2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <!-- Membrane band -->
        <rect x="12" y="37" width="666" height="16" rx="4" fill="{c1bg}" stroke="{c1}" stroke-width="1.2"/>
        <text x="20" y="48.5" font-size="8.6" font-weight="800" fill="{c1}">細胞膜（具選擇通透性）</text>
        <!-- Channel protein -->
        <rect x="342" y="32" width="38" height="26" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.3"/>
        <line x1="361" y1="32" x2="361" y2="58" stroke="#fff" stroke-width="6"/>

        <!-- Route 1: Direct diffusion -->
        <circle cx="206" cy="17" r="6" fill="{c1}"/>
        <line x1="206" y1="24" x2="206" y2="66" stroke="{c1}" stroke-width="1.6" marker-end="url(#arrM2)"/>
        <text x="220" y="16" font-size="9" font-weight="800" fill="{cf}">① {t_dir}</text>
        <text x="220" y="28" font-size="8.3" fill="{ink}">氣體（O<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">、CO</tspan><tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">）、水（滲透）</tspan></text>
        <text x="220" y="74" font-size="8.1" fill="{mut}">由高濃度 → 低濃度（免耗能）</text>

        <!-- Route 2: Protein channel -->
        <circle cx="361" cy="16" r="6.5" fill="{c2}"/>
        <line x1="361" y1="23" x2="361" y2="66" stroke="{c2}" stroke-width="1.6" marker-end="url(#arrM2)"/>
        <text x="386" y="16" font-size="9" font-weight="800" fill="{cf}">② {t_pro}</text>
        <text x="386" y="28" font-size="8.3" fill="{ink}">葡萄糖、胺基酸、礦物質、水</text>
        <text x="386" y="74" font-size="8.1" fill="{mut}">小分子養分與離子進出捷徑</text>

        <!-- Route 3: Large molecules blocked -->
        <rect x="554" y="8" width="26" height="16" rx="4" fill="{blk_bg}" stroke="{cf}" stroke-width="1.2"/>
        <line x1="567" y1="25" x2="567" y2="35" stroke="{cf}" stroke-width="1.5"/>
        <text x="567" y="48.5" text-anchor="middle" font-size="11" font-weight="800" fill="{cf}">✕</text>
        <text x="588" y="16" font-size="9" font-weight="800" fill="{cf}">③ {t_big}</text>
        <text x="588" y="28" font-size="8.3" fill="{ink}">澱粉、蛋白質、脂質</text>
        <text x="550" y="74" font-size="8.1" fill="{mut}">大分子須先「消化分解」成小分子</text>
      </svg>
    </div>'''


def _svg_osmosis_three_states(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    rbc_fill = "#FECACA" if mode == "teacher" else "#E5E7EB"
    plt_fill = "#BBF7D0" if mode == "teacher" else "#D1D5DB"
    t1 = "動物：脹破／植物：膨脹不破" if mode == "teacher" else "動物：＿＿／植物：＿＿不破"
    t2 = "動植物皆維持原狀（進出平衡）" if mode == "teacher" else "動植物皆＿＿＿＿（平衡）"
    t3 = "動物：萎縮／植物：膜壁分離" if mode == "teacher" else "動物：＿＿／植物：＿＿＿＿"
    cols = [
        (4, "① 蒸餾水（水多、低張）", "水大量「進入」細胞", t1, "burst"),
        (234, "② 生理食鹽水（等張）", "水「進出速率相等」", t2, "iso"),
        (464, "③ 濃食鹽水（水少、高張）", "水大量「離開」細胞", t3, "shrink"),
    ]
    blocks = []
    for x, head, sub, res, kind in cols:
        # Animal RBC (left) + Plant cell (right)
        if kind == "burst":
            ani = f'<circle cx="{x+54}" cy="58" r="16" fill="{rbc_fill}" stroke="{cf}" stroke-width="1.2" stroke-dasharray="4,2"/><text x="{x+54}" y="61" text-anchor="middle" font-size="7.5" font-weight="800" fill="{cf}">脹破</text>'
            plt = f'<rect x="{x+116}" y="42" width="44" height="32" rx="4" fill="{plt_fill}" stroke="{c1}" stroke-width="2"/><rect x="{x+119}" y="45" width="38" height="26" rx="3" fill="#fff" stroke="{ink}" stroke-width="0.9"/><text x="{x+138}" y="61" text-anchor="middle" font-size="7.5" fill="{ink}">飽滿</text>'
        elif kind == "iso":
            ani = f'<ellipse cx="{x+54}" cy="58" rx="15" ry="11" fill="{rbc_fill}" stroke="{ink}" stroke-width="1.1"/><ellipse cx="{x+54}" cy="58" rx="6" ry="3.5" fill="#fff" stroke="{mut}" stroke-width="0.7"/>'
            plt = f'<rect x="{x+116}" y="42" width="44" height="32" rx="4" fill="{plt_fill}" stroke="{c1}" stroke-width="2"/><rect x="{x+120}" y="46" width="36" height="24" rx="2" fill="#fff" stroke="{ink}" stroke-width="0.9"/><text x="{x+138}" y="61" text-anchor="middle" font-size="7.5" fill="{ink}">正常</text>'
        else:
            ani = f'<polygon points="{x+54},46 {x+61},52 {x+67},50 {x+63},58 {x+68},65 {x+59},64 {x+54},70 {x+49},64 {x+41},65 {x+45},58 {x+41},50 {x+48},52" fill="{rbc_fill}" stroke="{ink}" stroke-width="1.1"/>'
            plt = f'<rect x="{x+116}" y="42" width="44" height="32" rx="4" fill="#fff" stroke="{c1}" stroke-width="2"/><path d="M{x+126},48 Q{x+138},54 {x+150},48 Q{x+144},58 {x+150},68 Q{x+138},62 {x+126},68 Q{x+132},58 {x+126},48 Z" fill="{plt_fill}" stroke="{ink}" stroke-width="1"/>'
        blocks.append(f'''
          <rect x="{x}" y="3" width="222" height="96" rx="5" fill="#fff" stroke="{c1}" stroke-width="1"/>
          <rect x="{x}" y="3" width="222" height="20" rx="5" fill="{c1bg}"/>
          <text x="{x+111}" y="16.5" text-anchor="middle" font-size="8.8" font-weight="800" fill="{c1}">{head}</text>
          <text x="{x+111}" y="34" text-anchor="middle" font-size="8.1" fill="{mut}">{sub}</text>
          {ani}{plt}
          <text x="{x+54}" y="82" text-anchor="middle" font-size="7.4" fill="{mut}">紅血球</text>
          <text x="{x+138}" y="82" text-anchor="middle" font-size="7.4" fill="{mut}">植物細胞</text>
          <text x="{x+111}" y="94" text-anchor="middle" font-size="8.3" font-weight="800" fill="{cf}">{res}</text>
        ''')
    return f'<div class="svg-wrap"><svg viewBox="0 0 690 102" width="100%" height="100">{"".join(blocks)}</svg></div>'


def _svg_org_levels(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    warn_bg = "#FEF2F2" if mode == "teacher" else "#F3F4F6"
    ani_boxes = ["細胞", "組織", "器官", "器官系統" if mode == "teacher" else "＿＿＿＿", "個體"]
    plt_boxes = ["細胞", "組織", "器官", "（無器官系統）" if mode == "teacher" else "（無＿＿＿＿）", "個體"]
    parts = []
    xs = [92, 206, 320, 434, 566]
    ws = [86, 86, 86, 104, 86]
    for i in range(5):
        # Animal row y=10
        is_sys = (i == 3)
        parts.append(f'<rect x="{xs[i]}" y="8" width="{ws[i]}" height="28" rx="4" fill="{c2bg if is_sys else c1bg}" stroke="{c2 if is_sys else c1}" stroke-width="1.2"/>')
        parts.append(f'<text x="{xs[i]+ws[i]/2}" y="26" text-anchor="middle" font-size="9.6" font-weight="800" fill="{cf if is_sys else ink}">{ani_boxes[i]}</text>')
        # Plant row y=48
        if is_sys:
            parts.append(f'<rect x="{xs[i]}" y="46" width="{ws[i]}" height="28" rx="4" fill="{warn_bg}" stroke="{cf}" stroke-width="1" stroke-dasharray="3,2"/>')
            parts.append(f'<text x="{xs[i]+ws[i]/2}" y="64" text-anchor="middle" font-size="8.6" font-weight="800" fill="{cf}">{plt_boxes[i]}</text>')
        else:
            parts.append(f'<rect x="{xs[i]}" y="46" width="{ws[i]}" height="28" rx="4" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>')
            parts.append(f'<text x="{xs[i]+ws[i]/2}" y="64" text-anchor="middle" font-size="9.6" font-weight="800" fill="{ink}">{plt_boxes[i]}</text>')
        if i < 4:
            ax1, ax2 = xs[i] + ws[i] + 3, xs[i+1] - 3
            parts.append(f'<line x1="{ax1}" y1="22" x2="{ax2}" y2="22" stroke="{ink}" stroke-width="1.3" marker-end="url(#arrL2)"/>')
            parts.append(f'<line x1="{ax1}" y1="60" x2="{ax2}" y2="60" stroke="{ink}" stroke-width="1.3" marker-end="url(#arrL2)"/>')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 80" width="100%" height="78">
        <defs>
          <marker id="arrL2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{ink}"/>
          </marker>
        </defs>
        <text x="12" y="26" font-size="10" font-weight="800" fill="{c2}">多細胞動物</text>
        <text x="12" y="64" font-size="10" font-weight="800" fill="{c1}">多細胞植物</text>
        {''.join(parts)}
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    img_cls = "cap-fig teach-fig bw" if mode == "student" else "cap-fig teach-fig"
    mem_uri = (h["assets_dir"] / "B02_membrane.png").resolve().as_uri()
    osm_uri = (h["assets_dir"] / "B02_osmosis.png").resolve().as_uri()

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">細胞與組成生物的層次｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("細胞與層次", [
            ("① 細胞構造比較", "動植物與原核", "核（DNA）、粒線體（能量）、葉綠體（光合）", "所有活細胞皆有粒線體；僅植物綠色細胞具葉綠體"),
            ("② 細胞膜與運輸", "選擇通透性", "氣體與水直接擴散；葡萄糖等經蛋白質通道", "澱粉、蛋白質等大分子無法直接通過細胞膜"),
            ("③ 滲透作用", "水分進出細胞", "蒸餾水脹破／膨脹；生理食鹽水原狀；濃鹽水萎縮", "植物具堅韌「細胞壁」，吸水不破、失水膜壁分離"),
            ("④ 生物組成層次", "植物無器官系統", "細胞→組織→器官→（系統）→個體", "植物分營養器官（根莖葉）與生殖器官（花果實種子）"),
        ], p, mode, "bio")}
        {tb("先想想", "把一株榕樹的「可行光合作用細胞數」與「可行呼吸作用細胞數」相比，哪一個比較多？為什麼？", "可行呼吸作用的細胞比較多！所有活細胞（含根、樹皮、表皮）都有粒線體；但僅葉肉與保衛細胞有葉綠體。",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">動植物細胞構造與特例總整理</span></div>
        <span class="badge-tag">必考胞器表</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:16%">構造名稱</th><th style="width:10%">動物</th><th style="width:10%">植物</th><th style="width:64%">核心功能與會考必記特例</th></tr>
          </thead>
          <tbody>
            <tr><td><b>細胞核</b></td><td>有</td><td>有</td><td class="left">含遺傳物質 DNA、生命中樞；<b>特例：</b>成熟哺乳類{b("紅血球", 3.2)}無核；細菌（原核）無核。</td></tr>
            <tr><td><b>{b("粒線體", 3.4)}</b></td><td>有</td><td>有</td><td class="left">進行「<b>呼吸作用</b>」產生能量（細胞發電廠）；<b>動、植物所有活細胞皆有</b>！</td></tr>
            <tr><td><b>{b("葉綠體", 3.4)}</b></td><td>無</td><td>部分有</td><td class="left">含葉綠素行「<b>光合作用</b>」；植物僅{b("葉肉與保衛", 4.8)}細胞有（表皮、根部細胞無）。</td></tr>
            <tr><td><b>液胞</b></td><td>小而多</td><td>大而少</td><td class="left">暫存水分、養分與廢物；成熟植物常具中央大型液胞維持細胞形狀。</td></tr>
            <tr><td><b>{b("細胞壁", 3.4)}</b></td><td>無</td><td>有</td><td class="left">位細胞膜外側（植物成分為纖維素），具支持保護功能（真菌、細菌亦有壁）。</td></tr>
          </tbody>
        </table>
        <div class="note-strip"><b>細胞學說三重點：</b>虎克命名細胞（死木栓細胞壁）；生物體皆由細胞組成，細胞是構造與功能的基本單位。</div>
        {tb("跨單元辨析", "做豆腐乳的「毛黴菌（真菌）」與「肺炎鏈球菌（細菌）」，分別缺少哪一種構造？", "毛黴菌（真菌）具細胞壁與粒線體，但「無葉綠體」；肺炎鏈球菌（細菌／原核生物）有 DNA，但「無細胞核」。",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">物質進出細胞的方式（擴散與選擇通透）</span></div>
        <span class="badge-tag">細胞膜門戶</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.08fr 1.02fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:5px;">
            <div class="card">
              <div class="card-title">▸ 細胞膜具「選擇通透性」</div>
              <ul class="bullet-list">
                <li><b>① 直接{b("擴散", 2.6)}通過</b>：氣體（O<sub>2</sub>、CO<sub>2</sub>）、水（滲透）。</li>
                <li><b>② 藉{b("蛋白質通道", 4.6)}</b>：水、礦物質、{b("葡萄糖", 3.2)}、胺基酸。</li>
                <li><b>③ 無法直接通過</b>：{b("澱粉", 2.6)}、蛋白質、脂質（大分子）。</li>
              </ul>
            </div>
            <div class="card-soft">
              <div class="card-title">▸ 擴散 vs 滲透＆112 會考半透膜實驗</div>
              <ul class="bullet-list">
                <li><b>擴散</b>：由高濃度→低濃度；<b>滲透</b>：特指「<b>水</b>」過膜擴散。</li>
                <li><b>半透膜實驗</b>：葡萄糖可擴散至兩側；澱粉被擋住留原側！</li>
              </ul>
            </div>
          </div>
          <div class="cap-fig-box" style="padding:4px 5px;">
            <img class="{img_cls}" src="{mem_uri}" style="max-height:148px;">
          </div>
        </div>
        {tb("實驗判讀", "試管裝葡萄糖液並用半透膜封口，倒置於澱粉液燒杯中靜置平衡後，用「碘液」與「本氏液」檢測結果為何？", "碘液僅燒杯變藍黑（澱粉過不去）；本氏液加熱後「試管與燒杯皆變色」（葡萄糖已擴散到兩邊）！",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">滲透作用：動植物細胞的三種液態變化</span></div>
        <span class="badge-tag">必考滲透圖</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.06fr 1.04fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:5px;">
            <table class="tbl">
              <thead>
                <tr><th style="width:28%">外界溶液</th><th style="width:32%">動物細胞（紅血球）</th><th style="width:40%">植物細胞（具細胞壁）</th></tr>
              </thead>
              <tbody>
                <tr><td><b>蒸餾水</b><br>（水多・低張）</td><td>吸水 <b>{b("脹破", 2.6)}</b></td><td>吸水 <b>{b("膨脹不破", 3.8)}</b></td></tr>
                <tr><td><b>生理食鹽水</b><br>（等張平衡）</td><td>{b("維持原狀", 3.8)}</td><td>維持原狀（進出相等）</td></tr>
                <tr><td><b>濃食鹽水</b><br>（水少・高張）</td><td>失水 <b>{b("萎縮", 2.6)}</b></td><td>失水 <b>{b("膜壁分離", 3.8)}</b></td></tr>
              </tbody>
            </table>
            <div class="note-strip"><b>記憶口訣：</b>水永遠往「<b>比較濃（水較少）</b>」的那一邊跑！醃高麗菜灑鹽 → 細胞失水變軟（113 會考）。</div>
          </div>
          <div class="cap-fig-box" style="padding:3px 5px;">
            <img class="{img_cls}" src="{osm_uri}" style="max-height:178px;">
          </div>
        </div>
        {tb("生活應用", "為什麼醫院打點滴要用「生理食鹽水」，而不能直接將純水（蒸餾水）注射到人體靜脈裡？", "生理食鹽水與血液等張，紅血球能維持正常雙凹圓盤狀；若注入純水，紅血球因無細胞壁會大量吸水脹破！",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">單細胞 vs 多細胞與生物體組成層次</span></div>
        <span class="badge-tag">結構層次</span>
      </div>
      <div class="slide-content">
        {_svg_org_levels(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 單細胞 vs 多細胞生物</div>
            <ul class="bullet-list">
              <li><b>單細胞</b>（草履蟲、變形蟲、矽藻、酵母菌）：1 顆細胞包辦全部生命現象，無分工。</li>
              <li><b>多細胞</b>：細胞分化各司其職、彼此{b("分工合作", 4.0)}（如神經傳訊、紅血球運氧）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 植物兩大類器官（必分清！）</div>
            <ul class="bullet-list">
              <li><b>{b("營養器官", 4.0)}</b>：根（番薯塊根）、莖（馬鈴薯塊莖）、葉（洋蔥鱗葉）。</li>
              <li><b>{b("生殖器官", 4.0)}</b>：花、果實、種子（花生米＝種子）。</li>
            </ul>
          </div>
        </div>
        {tb("層次陷阱", "請問「血液」、「胃」、「一顆蘋果」、「一隻草履蟲」分別屬於生物體組成層次的哪一層？", "血液＝結締「組織」；胃＝「器官」；蘋果（果實）＝植物生殖「器官」；草履蟲＝「細胞」同時也是「個體」！",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">易錯辨析：葉片各細胞與無性繁殖概念銜接</span></div>
        <span class="badge-tag">考前防雷</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:22%">植物葉片細胞</th><th style="width:16%">形狀／排列</th><th style="width:14%">葉綠體</th><th style="width:14%">粒線體</th><th style="width:34%">主要功能</th></tr>
          </thead>
          <tbody>
            <tr><td><b>表皮細胞</b></td><td>扁平緊密</td><td>{b("無", 2.0)}</td><td>有</td><td class="left">保護葉片內部（外覆透明角質層防水）</td></tr>
            <tr><td><b>{b("保衛細胞", 3.8)}</b></td><td>兩兩成對半月</td><td>{b("有", 2.0)}</td><td>有</td><td class="left">控制氣孔開合（吸水膨脹張開）</td></tr>
            <tr><td><b>葉肉細胞</b></td><td>柱狀／疏鬆</td><td>{b("有（最多）", 3.8)}</td><td>有</td><td class="left">行光合作用製造養分的主要場所</td></tr>
          </tbody>
        </table>
        <div class="note-strip"><b>組織培養與塊根發芽（無性生殖）：</b>取植物體細胞或塊根發芽繁殖新植株，僅經「<b>{b("細胞分裂", 3.8)}</b>」，子代基因型與染色體數與親代<b>完全相同</b>！</div>
        {tb("終極快問快答", "「葉片下表皮的透明表皮細胞」在照光時可以進行光合作用嗎？白天和晚上都可以進行呼吸作用嗎？", "不能行光合作用（表皮細胞無葉綠體！）；但只要是活細胞皆有粒線體，日夜都可以進行呼吸作用。",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
