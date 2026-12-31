"""B01｜生命科學緒論與顯微鏡（6 張教學投影片）"""


def _svg_microscope_lens_and_move(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    t_eye = "目鏡愈長 → 倍率愈小" if mode == "teacher" else "目鏡愈長 → 倍率愈＿＿"
    t_obj = "物鏡愈長 → 倍率愈大" if mode == "teacher" else "物鏡愈長 → 倍率愈＿＿"
    t_comp = "複式：上下左右顛倒（假）" if mode == "teacher" else "複式：＿＿＿＿＿＿（假）"
    t_diss = "解剖：正立同向（真）" if mode == "teacher" else "解剖：＿＿＿＿（真）"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 96" width="100%" height="94">
        <defs>
          <marker id="arrB1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <!-- Left: Lens length vs magnification -->
        <rect x="4" y="4" width="330" height="88" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="16" y="19" font-size="9.2" font-weight="800" fill="{c1}">① 鏡頭長短與倍率口訣（課本簡圖）</text>
        <!-- Eyepiece short(high) vs long(low) -->
        <rect x="26" y="28" width="20" height="22" rx="2" fill="#fff" stroke="{ink}" stroke-width="1.1"/>
        <rect x="22" y="25" width="28" height="5" rx="1" fill="{ink}"/>
        <text x="36" y="62" text-anchor="middle" font-size="8" fill="{mut}">短高</text>
        <rect x="64" y="28" width="20" height="36" rx="2" fill="#fff" stroke="{ink}" stroke-width="1.1"/>
        <rect x="60" y="25" width="28" height="5" rx="1" fill="{ink}"/>
        <text x="74" y="75" text-anchor="middle" font-size="8" fill="{mut}">長低</text>
        <text x="100" y="40" font-size="9.2" font-weight="800" fill="{cf}">{t_eye}</text>
        <text x="100" y="54" font-size="8.2" fill="{mut}">（無螺紋，直接插於鏡筒頂端）</text>
        <line x1="100" y1="61" x2="322" y2="61" stroke="#CBD5E1" stroke-width="0.7"/>
        <text x="100" y="75" font-size="9.2" font-weight="800" fill="{cf}">{t_obj}</text>
        <text x="100" y="87" font-size="8.2" fill="{mut}">（有螺紋，裝於旋轉盤；總倍率＝目×物）</text>

        <!-- Right: Image orientation & slide shift -->
        <rect x="346" y="4" width="340" height="88" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <text x="358" y="19" font-size="9.2" font-weight="800" fill="{c2}">② 成像方向與玻片移動（轉 180° 口訣）</text>
        <!-- Original 'b' -> Compound 'q' -->
        <circle cx="386" cy="54" r="21" fill="#fff" stroke="{ink}" stroke-width="1.1"/>
        <text x="386" y="60" text-anchor="middle" font-size="18" font-weight="800" fill="{ink}">b</text>
        <text x="386" y="85" text-anchor="middle" font-size="8" fill="{mut}">原字</text>
        <line x1="411" y1="54" x2="438" y2="54" stroke="{c1}" stroke-width="1.4" marker-end="url(#arrB1)"/>
        <text x="424" y="48" text-anchor="middle" font-size="7.8" fill="{mut}">複式</text>
        <circle cx="464" cy="54" r="21" fill="#fff" stroke="{c1}" stroke-width="1.3"/>
        <text x="464" y="60" text-anchor="middle" font-size="18" font-weight="800" fill="{cf}">q</text>
        <text x="464" y="85" text-anchor="middle" font-size="8" fill="{mut}">轉 180°</text>
        <!-- Key rules -->
        <text x="498" y="38" font-size="9" font-weight="800" fill="{cf}">{t_comp}</text>
        <text x="498" y="52" font-size="8.2" fill="{ink}">→ 像偏「左上」，玻片往「左上」移回中央</text>
        <line x1="498" y1="59" x2="676" y2="59" stroke="#CBD5E1" stroke-width="0.7"/>
        <text x="498" y="73" font-size="9" font-weight="800" fill="{cf}">{t_diss}</text>
        <text x="498" y="86" font-size="8.2" fill="{ink}">→ 活體往右上爬，視野中也往右上移動</text>
      </svg>
    </div>'''


def _svg_scale_bar(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    pts = [
        (46, "0.1 nm", "原子"),
        (158, "100 nm", "病毒"),
        (276, "1 μm", "細菌／粒線體"),
        (404, "20 μm", "動植物細胞"),
        (534, "1 mm", "魚卵／草履蟲"),
        (648, "10 cm+", "大型生物"),
    ]
    marks = []
    for x, unit, lbl in pts:
        marks.append(f'''
          <line x1="{x}" y1="30" x2="{x}" y2="42" stroke="{c1}" stroke-width="1.6"/>
          <text x="{x}" y="24" text-anchor="middle" font-size="8.6" font-weight="800" fill="{c1}">{unit}</text>
          <text x="{x}" y="54" text-anchor="middle" font-size="8.8" font-weight="700" fill="{ink}">{lbl}</text>
        ''')
    conv = '1 mm ＝ 1000 μm ＝ 10<tspan dy="-2.6" font-size="72%">6</tspan><tspan dy="2.6">&#8203;</tspan> nm' if mode == "teacher" else "1 mm ＝ ＿＿ μm（微米）"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 74" width="100%" height="72">
        <rect x="4" y="3" width="682" height="68" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1"/>
        <line x1="28" y1="36" x2="664" y2="36" stroke="{ink}" stroke-width="1.6"/>
        <polygon points="664,32 674,36 664,40" fill="{ink}"/>
        {''.join(marks)}
        <text x="345" y="67" text-anchor="middle" font-size="8.4" font-weight="700" fill="{cf}">{conv}　｜　複式光學顯微鏡主要觀察「微米（μm）」尺度之細胞與胞器</text>
      </svg>
    </div>'''


def _svg_step_flow(steps: list, p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    ink, mut = p["ink"], p["muted"]
    n = len(steps)
    gap = 16
    w = (682 - gap * (n - 1)) / n
    parts = []
    for i, (num, title, sub) in enumerate(steps):
        x = 4 + i * (w + gap)
        parts.append(f'''
          <rect x="{x:.1f}" y="6" width="{w:.1f}" height="52" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
          <text x="{x + w/2:.1f}" y="22" text-anchor="middle" font-size="8.4" font-weight="800" fill="{c1}">{num}</text>
          <text x="{x + w/2:.1f}" y="37" text-anchor="middle" font-size="9.5" font-weight="800" fill="{ink}">{title}</text>
          <text x="{x + w/2:.1f}" y="51" text-anchor="middle" font-size="7.9" fill="{mut}">{sub}</text>
        ''')
        if i < n - 1:
            ax1, ax2 = x + w + 2, x + w + gap - 2
            parts.append(f'<line x1="{ax1:.1f}" y1="32" x2="{ax2:.1f}" y2="32" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrStepB1)"/>')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 64" width="100%" height="62">
        <defs>
          <marker id="arrStepB1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        {''.join(parts)}
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">生命科學緒論與顯微鏡｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("緒論與顯微鏡", [
            ("① 科學探究法", "單一操縱變因", "觀察→提問→假設→實驗→結論", "每次比較只能改變 1 個操縱變因，其餘皆須固定"),
            ("② 複式 vs 解剖", "透光 vs 立體", "複式觀察細胞內部；解剖觀察表面立體構造", "複式成像上下左右顛倒（假）；解剖正立同向（真）"),
            ("③ 倍率與視野", "高倍小暗少", "總倍率＝目鏡×物鏡；目長倍小、物長倍大", "換高倍後視野縮小、細胞變大變少、亮度變暗"),
            ("④ 生命與尺度", "從 nm 到生物圈", "代謝、生長、感應、繁殖為四大生命現象", "海平面上下各約 10 km 皆有生物；細胞約 10–30 μm"),
        ], p, mode, "bio")}
        {tb("先想想", "用複式顯微鏡觀察水中草履蟲時，發現牠正往視野「右上方」游走，該把載玻片往哪個方向移才追得到牠？", "往「右上方」移！因為複式顯微鏡上下左右顛倒，影像偏哪邊，玻片就往同一方向移動即可追回中央。",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">科學探究方法與三大變因</span></div>
        <span class="badge-tag">實驗設計必考</span>
      </div>
      <div class="slide-content">
        {_svg_step_flow([
            ("步驟 1", "觀察現象", "發現規律或異常"),
            ("步驟 2", "提出問題", "聚焦研究主題"),
            ("步驟 3", "提出假設", "可驗證的推測"),
            ("步驟 4", "設計實驗", "設實驗組與對照組"),
            ("步驟 5", "分析與結論", "不符就修正假設"),
        ], p, mode)}
        <table class="tbl">
          <thead>
            <tr><th style="width:20%">變因名稱</th><th style="width:42%">定義與設計原則</th><th style="width:38%">實例：探討「水量」對「煮沸時間」影響</th></tr>
          </thead>
          <tbody>
            <tr><td><b>{b("操縱變因", 4.2)}</b></td><td class="left">實驗者刻意改變的條件（每次只能有 <b>1 個</b>）</td><td class="left">茶壺內裝入「不同水量」</td></tr>
            <tr><td><b>{b("控制變因", 4.2)}</b></td><td class="left">必須保持完全相同的其餘條件</td><td class="left">相同茶壺、相同瓦斯火力、相同初溫</td></tr>
            <tr><td><b>{b("應變變因", 4.2)}</b></td><td class="left">隨操縱變因改變而測得的實驗結果</td><td class="left">水加熱至沸騰所需的「時間」</td></tr>
          </tbody>
        </table>
        {tb("會考陷阱", "若一組用「熱水沒加鹽」、另一組用「冷水加鹽」拖地比較快乾程度，能得出結論嗎？為什麼？", "不能！同時改變了「水溫」與「食鹽」兩個操縱變因，無法判斷究竟是哪一因素影響結果（115 會考原題概念）。",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">複式顯微鏡 vs 解剖顯微鏡比較</span></div>
        <span class="badge-tag">兩大儀器對照</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:17%">比較項目</th><th style="width:41%">複式顯微鏡（平面高倍）</th><th style="width:42%">解剖顯微鏡（立體低倍）</th></tr>
          </thead>
          <tbody>
            <tr><td><b>觀察對象</b></td><td class="left">薄且{b("透光", 2.8)}的微小標本（細胞、葉綠體、血流）</td><td class="left">較厚、不透光的{b("立體", 2.8)}表面（昆蟲、花蕊）</td></tr>
            <tr><td><b>成像性質</b></td><td class="left">平面、{b("上下左右顛倒", 5.6)}（旋轉 180°）</td><td class="left">立體、{b("正立同向", 4.2)}（與實物方向相同）</td></tr>
            <tr><td><b>總放大倍率</b></td><td class="left">較高（40×～400×）＝目鏡倍率 × 物鏡倍率</td><td class="left">較低（約 10×～40×），景深大、易操作解剖</td></tr>
            <tr><td><b>調焦與亮度</b></td><td class="left">粗／細調節輪；{b("光圈", 2.6)}與{b("反光鏡", 3.2)}調亮</td><td class="left">調焦輪、眼距調整器、眼焦調整器；上方光源</td></tr>
          </tbody>
        </table>
        <div class="note-strip"><b>構造辨析：</b>控制「進光孔大小」＝<b>光圈</b>；調整角度「反射光線」＝<b>反光鏡</b>（凹面鏡聚光較亮、平面鏡較暗）。</div>
        {tb("生活應用", "阿彥要觀察葉片細胞的「葉綠體大小」，阿秀要算小花的「雄蕊數目」，兩人分別該選哪臺顯微鏡？", "阿彥選「複式顯微鏡」（需高倍透光看細胞內胞器）；阿秀選「解剖顯微鏡」（需立體低倍觀察花朵外觀）。",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">鏡頭倍率、像的方向與玻片移動</span></div>
        <span class="badge-tag">成像核心</span>
      </div>
      <div class="slide-content">
        {_svg_microscope_lens_and_move(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 物鏡 vs 目鏡長度口訣</div>
            <ul class="bullet-list">
              <li><b>物鏡</b>（有螺紋）：愈長倍率愈 {b("大", 2.0)}，離玻片愈近。</li>
              <li><b>目鏡</b>（無螺紋）：愈長倍率愈 {b("小", 2.0)}。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 視野移動必殺技</div>
            <ul class="bullet-list">
              <li>複式：像偏哪邊，玻片往 {b("同方向", 3.2)} 移回中央。</li>
              <li>小魚血流：培養皿往左移 → 影像往 {b("右", 2.0)} 移出！</li>
            </ul>
          </div>
        </div>
        {tb("觀念檢核", "把載玻片上的「p」字放到複式顯微鏡下觀察，視野中看到的會是哪個英文字母？解剖顯微鏡呢？", "複式顯微鏡旋轉 180° 看到「d」；解剖顯微鏡正立同向，依然看到「p」。",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">低倍換高倍步驟與視野變化</span></div>
        <span class="badge-tag">標準操作</span>
      </div>
      <div class="slide-content">
        {_svg_step_flow([
            ("① 先低倍對焦", "用低倍物鏡找像", "先粗調、再細調"),
            ("② 移至中央", "目標移到視野正中", "防換高倍後跑出視野"),
            ("③ 轉旋轉盤", "換高倍物鏡", "切勿直接掰動鏡頭"),
            ("④ 微調清晰", "只轉細調節輪", "調大光圈／凹面鏡增亮"),
        ], p, mode)}
        <table class="tbl">
          <thead>
            <tr><th style="width:20%">比較項目</th><th style="width:20%">細胞體積</th><th style="width:20%">視野範圍</th><th style="width:20%">細胞數目</th><th style="width:20%">視野亮度</th></tr>
          </thead>
          <tbody>
            <tr><td><b>低倍鏡（4×/10×）</b></td><td>較小</td><td>較大</td><td>較多</td><td>較亮</td></tr>
            <tr><td><b>高倍鏡（40×）</b></td><td>{b("變大", 2.8)}</td><td>{b("縮小", 2.8)}</td><td>{b("減少", 2.8)}</td><td>{b("變暗", 2.8)}</td></tr>
          </tbody>
        </table>
        {tb("操作禁忌", "已經轉換成「高倍物鏡」後，為什麼絕對不能轉動「粗調節輪」？", "高倍物鏡鏡筒很長且離玻片極近，轉粗調節輪升降幅度過大，極易壓碎玻片並刮傷昂貴的物鏡鏡頭！",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">生命現象、生物圈與生物尺度</span></div>
        <span class="badge-tag">尺度與跨科</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 四大生命現象（缺一不可判活物）</div>
            <ul class="bullet-list">
              <li><b>{b("代謝", 2.6)}</b>：分解養分產能（呼吸）、合成物質（光合）。</li>
              <li><b>{b("生長發育", 3.8)}</b>：細胞增多變大、器官分化成熟。</li>
              <li><b>感應與運動</b>：對光、觸碰等環境刺激產生反應。</li>
              <li><b>繁殖</b>：產生後代延續族群（鐘乳石長大非生命！）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 生物圈範圍與生存要素</div>
            <ul class="bullet-list">
              <li>範圍：海平面上下各約 <b>{b("10 km", 3.2)}</b>（共約 20 km）。</li>
              <li>包含：低層大氣、水圈、岩石圈表層。</li>
              <li>維持生命四要素：陽光、空氣、{b("水", 2.0)}、養分。</li>
              <li>特殊環境：深海熱泉無光，靠化學合成細菌維生。</li>
            </ul>
          </div>
        </div>
        {_svg_scale_bar(p, mode)}
        {tb("115 會考必看", "顯微鏡照片左下角比例尺標示「20 μm」，畫面中的灰色圓斑直徑約等於比例尺長度，它可能是病毒還是細胞？", "一個細胞！病毒僅 20–300 nm（0.02–0.3 μm），比比例尺小上百倍；一般動植物細胞直徑正落於 10–30 μm。",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
