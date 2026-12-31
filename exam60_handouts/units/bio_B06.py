"""B06｜呼吸、排泄與恆定性（6 張教學投影片）"""


def _svg_breathing_compare(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    t_in = "肋骨上舉・橫膈下降 → 胸腔變大・肺壓變小" if mode == "teacher" else "肋骨＿＿・橫膈＿＿ → 胸腔＿＿・肺壓＿＿"
    t_ex = "肋骨下降・橫膈上升 → 胸腔變小・肺壓變大" if mode == "teacher" else "肋骨＿＿・橫膈＿＿ → 胸腔＿＿・肺壓＿＿"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 96" width="100%" height="94">
        <defs>
          <marker id="arrB6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
          <marker id="arrB6r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c2}"/>
          </marker>
        </defs>
        <!-- Left: Inhale -->
        <rect x="4" y="3" width="336" height="90" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="16" y="17" font-size="9.2" font-weight="800" fill="{c1}">① 吸氣（外界空氣進入肺泡）</text>
        <!-- Simple bell-jar / ribcage model -->
        <rect x="20" y="24" width="66" height="58" rx="8" fill="#fff" stroke="{ink}" stroke-width="1.2"/>
        <line x1="53" y1="20" x2="53" y2="38" stroke="{ink}" stroke-width="2.4"/>
        <line x1="53" y1="12" x2="53" y2="23" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrB6)"/>
        <ellipse cx="42" cy="52" rx="11" ry="15" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <ellipse cx="64" cy="52" rx="11" ry="15" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <!-- Flat/down diaphragm -->
        <path d="M 22,74 Q 53,79 84,74" fill="none" stroke="{cf}" stroke-width="2"/>
        <line x1="53" y1="69" x2="53" y2="79" stroke="{cf}" stroke-width="1.3" marker-end="url(#arrB6)"/>
        <text x="98" y="38" font-size="8.6" font-weight="800" fill="{cf}">{t_in}</text>
        <text x="98" y="55" font-size="8.2" fill="{ink}">• 氣流：外界 → 氣管 → 支氣管 → 肺泡</text>
        <text x="98" y="70" font-size="8.2" fill="{ink}">• 橫膈肌與肋間肌「<tspan font-weight="800">收縮</tspan>」（肺容積最大）</text>
        <text x="98" y="84" font-size="7.9" fill="{mut}">口訣：「吸氣肋上膈下，胸大壓小氣進來」</text>

        <!-- Right: Exhale -->
        <rect x="350" y="3" width="336" height="90" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <text x="362" y="17" font-size="9.2" font-weight="800" fill="{c2}">② 呼氣（肺泡氣體排出體外）</text>
        <rect x="366" y="24" width="66" height="58" rx="8" fill="#fff" stroke="{ink}" stroke-width="1.2"/>
        <line x1="399" y1="20" x2="399" y2="38" stroke="{ink}" stroke-width="2.4"/>
        <line x1="399" y1="24" x2="399" y2="12" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrB6r)"/>
        <ellipse cx="390" cy="49" rx="8" ry="11" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <ellipse cx="408" cy="49" rx="8" ry="11" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <!-- Domed/up diaphragm -->
        <path d="M 368,74 Q 399,60 430,74" fill="none" stroke="{cf}" stroke-width="2"/>
        <line x1="399" y1="77" x2="399" y2="66" stroke="{cf}" stroke-width="1.3" marker-end="url(#arrB6r)"/>
        <text x="444" y="38" font-size="8.6" font-weight="800" fill="{cf}">{t_ex}</text>
        <text x="444" y="55" font-size="8.2" fill="{ink}">• 氣流：肺泡 → 支氣管 → 氣管 → 外界</text>
        <text x="444" y="70" font-size="8.2" fill="{ink}">• 橫膈肌與肋間肌「<tspan font-weight="800">舒張</tspan>」（肺容積變小）</text>
        <text x="444" y="84" font-size="7.9" fill="{mut}">呼出氣體測法：CO<tspan dy="2" font-size="72%">2</tspan><tspan dy="-2">（石灰水濁）；水（氯化亞鈷粉紅）</tspan></text>
      </svg>
    </div>'''


def _svg_blood_sugar_loop(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    hl_bg = "#FEF2F2" if mode == "teacher" else "#E5E7EB"
    t_ins = "胰島分泌「胰島素」" if mode == "teacher" else "胰島分泌「＿＿＿」"
    t_glu = "胰島分泌「升糖素」" if mode == "teacher" else "胰島分泌「＿＿＿」"
    t_syn = "促細胞吸收＋合成肝糖" if mode == "teacher" else "促細胞吸收＋＿＿肝糖"
    t_brk = "促肝糖分解為葡萄糖" if mode == "teacher" else "促肝糖＿＿為葡萄糖"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 96" width="100%" height="94">
        <defs>
          <marker id="arrG6" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
          <marker id="arrG6b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c2}"/>
          </marker>
        </defs>
        <!-- Top branch: High blood sugar -->
        <rect x="6" y="34" width="114" height="30" rx="5" fill="#fff" stroke="{ink}" stroke-width="1.4"/>
        <text x="63" y="48" text-anchor="middle" font-size="9.2" font-weight="800" fill="{ink}">正常血糖濃度</text>
        <text x="63" y="60" text-anchor="middle" font-size="7.8" fill="{mut}">空腹約 90 mg/dL</text>

        <polyline points="120,42 156,22 174,22" fill="none" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrG6)"/>
        <rect x="176" y="6" width="96" height="32" rx="4" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="224" y="20" text-anchor="middle" font-size="8.8" font-weight="800" fill="{ink}">進食後血糖↑</text>
        <text x="224" y="33" text-anchor="middle" font-size="7.8" fill="{mut}">（小腸吸收）</text>

        <line x1="272" y1="22" x2="296" y2="22" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrG6)"/>
        <rect x="298" y="6" width="134" height="32" rx="4" fill="{hl_bg}" stroke="{cf}" stroke-width="1.2"/>
        <text x="365" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="{cf}">{t_ins}</text>

        <line x1="432" y1="22" x2="456" y2="22" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrG6)"/>
        <rect x="458" y="6" width="152" height="32" rx="4" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        <text x="534" y="20" text-anchor="middle" font-size="8.6" font-weight="800" fill="{cf}">{t_syn}</text>
        <text x="534" y="33" text-anchor="middle" font-size="7.8" fill="{mut}">（儲存於肝臟與肌肉）</text>

        <polyline points="610,22 652,22 652,44" fill="none" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrG6)"/>
        <text x="652" y="54" text-anchor="middle" font-size="8.5" font-weight="800" fill="{ink}">血糖回穩</text>

        <!-- Bottom branch: Low blood sugar -->
        <polyline points="120,56 156,74 174,74" fill="none" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrG6b)"/>
        <rect x="176" y="58" width="96" height="32" rx="4" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <text x="224" y="72" text-anchor="middle" font-size="8.8" font-weight="800" fill="{ink}">飢餓／運動血糖↓</text>
        <text x="224" y="85" text-anchor="middle" font-size="7.8" fill="{mut}">（能量消耗）</text>

        <line x1="272" y1="74" x2="296" y2="74" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrG6b)"/>
        <rect x="298" y="58" width="134" height="32" rx="4" fill="{hl_bg}" stroke="{cf}" stroke-width="1.2"/>
        <text x="365" y="72" text-anchor="middle" font-size="9" font-weight="800" fill="{cf}">{t_glu}</text>
        <text x="365" y="85" text-anchor="middle" font-size="7.6" fill="{mut}">緊急時＋腎上腺素</text>

        <line x1="432" y1="74" x2="456" y2="74" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrG6b)"/>
        <rect x="458" y="58" width="152" height="32" rx="4" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        <text x="534" y="72" text-anchor="middle" font-size="8.6" font-weight="800" fill="{cf}">{t_brk}</text>
        <text x="534" y="85" text-anchor="middle" font-size="7.8" fill="{mut}">（釋放回血液中）</text>

        <polyline points="610,74 652,74 652,58" fill="none" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrG6b)"/>
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    resp_file = "B06_resp_student.png" if mode == "student" else "B06_resp_teacher.png"
    resp_uri = (h["assets_dir"] / resp_file).resolve().as_uri()

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">呼吸、排泄與恆定性｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("呼吸與恆定", [
            ("① 呼吸作用／運動", "產能 vs 換氣", "粒線體行呼吸作用產能；腦幹偵測 CO₂ 調控呼吸", "吸氣＝肋上膈下胸變大；呼氣＝肋下膈上胸變小"),
            ("② 排泄與泌尿", "含氮廢物毒性", "肝臟將氨轉為尿素；腎臟過濾血液形成尿液", "肺、皮膚、腎臟皆屬排泄；肛門排糞便為「排遺」"),
            ("③ 血糖恆定調節", "胰島＋腎上腺", "血糖高→胰島素降糖；血糖低→升糖素／腎上腺素升糖", "肝臟與肌肉為儲存「肝糖」的倉庫"),
            ("④ 體溫與水分", "內溫 vs 外溫", "僅鳥類與哺乳類為內溫動物（冷顫抖、熱流汗擴張）", "水分過少時腦幹引發口渴並促使腎臟減少排尿"),
        ], p, mode, "bio")}
        {tb("先想想", "運動完喘得特別快，請問是血液中「氧氣太少」還是「二氧化碳太多」刺激腦幹加快呼吸頻率？", "主要是血液中「二氧化碳（CO<sub>2</sub>）濃度升高」刺激「腦幹」呼吸中樞，使呼吸運動加深加快！",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">呼吸作用（化學）vs 呼吸運動（物理）</span></div>
        <span class="badge-tag">物理男孩動畫圖解</span>
      </div>
      <div class="slide-content">
        <div class="lead-line" style="font-size:8.2pt;">
          ▸ <b>呼吸作用（粒線體）：</b>葡萄糖＋{b("氧氣", 2.2)} → {b("二氧化碳", 3.4)}＋水＋<b>能量</b>（日夜皆進行；呼氣：CO<sub>2</sub> 石灰水濁、水氯化亞鈷粉紅）。
        </div>
        <div class="cap-fig-box" style="padding:2px 5px;">
          <img class="cap-fig teach-fig-strip" src="{resp_uri}" style="max-height:112px;">
        </div>
        <table class="tbl">
          <thead>
            <tr><th style="width:11%">動作</th><th style="width:13%">肋骨</th><th style="width:13%">橫膈</th><th style="width:15%">胸腔體積</th><th style="width:15%">肺內壓力</th><th style="width:33%">氣流與口訣</th></tr>
          </thead>
          <tbody>
            <tr><td><b>吸氣</b></td><td>{b("上舉", 2.2)}</td><td>{b("下降", 2.2)}</td><td>{b("變大", 2.2)}</td><td>{b("變小", 2.2)}</td><td class="left">外界→肺泡（肋上膈下・胸大壓小）</td></tr>
            <tr><td><b>呼氣</b></td><td>{b("下降", 2.2)}</td><td>{b("上升", 2.2)}</td><td>{b("變小", 2.2)}</td><td>{b("變大", 2.2)}</td><td class="left">肺泡→外界（肋下膈上・胸小壓大）</td></tr>
          </tbody>
        </table>
        {tb("115 會考原題", "某人「盡力吸氣」與「盡力呼氣」時，肺內氣體量分別為 5.8 L 與 1.2 L，請問「盡力呼氣」時橫膈與肋骨怎麼動？", "呼氣時胸腔縮小：橫膈「上升」且肋骨「下降」（吸氣才是橫膈下降且肋骨上舉）！",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">排泄作用、含氮廢物與人體泌尿系統</span></div>
        <span class="badge-tag">肝轉腎濾</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 含氮廢物（源自{b("蛋白質", 3.2)}代謝）</div>
            <ul class="bullet-list">
              <li>毒性比較：<b>{b("氨 ＞ 尿素 ＞ 尿酸", 6.2)}</b>。</li>
              <li><b>氨</b>（水生生物直接擴散）；<b>尿素</b>（哺乳類、兩生類）；<b>尿酸</b>（鳥類、昆蟲、爬蟲類，最省水）。</li>
              <li><b>排泄 vs 排遺：</b>肺（CO<sub>2</sub>、水）、皮膚（汗）、腎臟（尿液）＝排泄；肛門排糞便＝<b>{b("排遺", 2.6)}</b>（非排泄！）。</li>
            </ul>
          </div>
          <div class="card-soft">
            <div class="card-title">▸ 人體尿素與尿液路徑（106、113 會考）</div>
            <ul class="bullet-list">
              <li><b>{b("肝臟", 2.6)}</b>：將氨轉成尿素 → 流出肝臟血液尿素 <b>↑</b>。</li>
              <li><b>{b("腎臟", 2.6)}</b>：過濾血液形成「尿液」→ 流出腎臟血液尿素 <b>↓</b>。</li>
              <li>泌尿路徑：腎臟 → {b("輸尿管", 3.0)} → 膀胱（暫存）→ 尿道。</li>
            </ul>
          </div>
        </div>
        <div class="note-strip"><b>113 會考血管方向：</b>腎動脈（含氧多、尿素多）→ 進腎臟 → 腎靜脈（含氧少、尿素少）！腎臟功能是「形成尿液」，不是形成尿素！</div>
        {tb("109 & 111 會考雙題", "流出某器官後的血液呈現「尿素上升、氧氣下降」，這是肝臟還是腎臟？為什麼？", "是「肝臟」！肝臟把氨轉為尿素送回血液（尿素↑），且肝細胞行呼吸作用消耗氧氣（氧氣↓）。",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">血糖恆定的雙向協調機制</span></div>
        <span class="badge-tag">激素平衡</span>
      </div>
      <div class="slide-content">
        {_svg_blood_sugar_loop(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 三大血糖激素總整理</div>
            <ul class="bullet-list">
              <li><b>唯一降血糖</b>：{b("胰島素", 3.2)}（胰島分泌；缺乏→糖尿病）。</li>
              <li><b>兩大升血糖</b>：{b("升糖素", 3.2)}（飢餓）＋{b("腎上腺素", 3.8)}（緊張運動）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 114 會考餐後血糖曲線判讀</div>
            <ul class="bullet-list">
              <li>餐後血糖愈早飆升 → 愈早刺激 <b>胰島素</b> 分泌。</li>
              <li>血糖回到空腹值（約 90 mg/dL）時胰島素分泌減少。</li>
            </ul>
          </div>
        </div>
        {tb("生活情境", "考前緊張或遇到野狗追趕時，明明沒吃東西，血糖濃度卻瞬間飆高，這是哪一種激素的作用？", "「腎上腺素」！緊急狀態下腎上腺素快速促使肝糖分解成葡萄糖，同時加快心跳血壓，提供肌肉逃跑所需能量！",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">體溫恆定：內溫動物 vs 外溫動物</span></div>
        <span class="badge-tag">冷熱調節表</span>
      </div>
      <div class="slide-content">
        <div class="lead-line" style="font-size:8.4pt;">
          ▸ <b>五類脊椎動物分類：</b><b>內溫動物</b>＝僅 {b("鳥類、哺乳類", 5.0)}（靠代謝產熱維持恆溫）；<b>外溫動物</b>＝魚類、兩生類、{b("爬蟲類", 3.2)}（靠環境吸熱）。
        </div>
        <table class="tbl">
          <thead>
            <tr><th style="width:16%">環境狀態</th><th style="width:26%">皮膚血管與血流量</th><th style="width:28%">肌肉與排汗反應</th><th style="width:30%">食慾與總目標</th></tr>
          </thead>
          <tbody>
            <tr><td><b>寒冷（低於體溫）</b></td><td>血管 <b>{b("收縮", 2.6)}</b>、血流減少</td><td>肌肉 <b>{b("顫抖", 2.6)}</b>（產熱）、排汗減少</td><td class="left">食慾增加 → <b>增加產熱、減少散熱</b></td></tr>
            <tr><td><b>炎熱（高於體溫）</b></td><td>血管 <b>{b("擴張", 2.6)}</b>、血流增加</td><td>排汗 <b>{b("增加", 2.6)}</b>（蒸發帶熱）、活動減</td><td class="left">食慾減退 → <b>減少產熱、增加散熱</b></td></tr>
          </tbody>
        </table>
        <div class="note-strip"><b>圖表特徵秒判：</b>橫軸環境溫度、縱軸體溫 → 呈現「<b>水平線</b>」為內溫動物；「<b>斜直線上升</b>」為外溫動物（105 會考）！</div>
        {tb("107 會考陷阱", "園區把「魚類、兩生類」放左邊、「哺乳類、爬蟲類」放右邊，可以直接在右邊掛上『內溫動物區』牌子嗎？", "不行！「爬蟲類」（蛇、蜥蜴、烏龜、鱷魚）屬於外溫動物，只有鳥類與哺乳類才是內溫動物！",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">水分恆定與生物防水構造統整</span></div>
        <span class="badge-tag">恆定性收束</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card-soft">
            <div class="card-title">▸ 人體水分恆定雙向調節</div>
            <ul class="bullet-list">
              <li><b>水分過少（血液太濃）</b>：刺激 {b("腦幹", 2.6)} 產生口渴感促喝水，並通知 <b>{b("腎臟", 2.6)}</b> 減少排尿量（尿色變深）。</li>
              <li><b>水分過多（大量飲水）</b>：腎臟增加排尿量，迅速把多餘水分排出（尿色變淡）。</li>
              <li>水分散失四管道：排尿、流汗、呼氣（水蒸氣）、排便。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 陸生生物防止水分散失的構造</div>
            <table class="tbl" style="margin-top:2px;">
              <thead><tr><th>生物類群</th><th>防水演化構造</th></tr></thead>
              <tbody>
                <tr><td><b>陸生植物</b></td><td class="left">葉片 <b>{b("角質層", 3.0)}</b>、樹皮（仙人掌針狀葉）</td></tr>
                <tr><td><b>昆蟲（節肢）</b></td><td class="left">幾丁質 <b>{b("外骨骼", 3.0)}</b></td></tr>
                <tr><td><b>爬蟲類</b></td><td class="left">乾燥的 <b>鱗片或骨板</b></td></tr>
                <tr><td><b>哺乳類</b></td><td class="left">皮膚角質層、毛髮</td></tr>
              </tbody>
            </table>
          </div>
        </div>
        <div class="note-strip"><b>全冊恆定性總口訣：</b>神經系統（大腦／腦幹）＋內分泌系統（激素）＋循環／呼吸／排泄系統合力維持「氣體、血糖、體溫、水分」動態平衡！</div>
        {tb("112 會考跨題練習", "健康成人體溫維持在恆定範圍（約 36.5～37.5°C），若第 6 天首度發燒超出恆定上限且病原潛伏期為 1–3 天，初次感染最可能在第幾天？", "往回推算 1～3 天，即「第 3～5 天」最可能為初次感染日（解讀恆定範圍折線圖必抓『首度超出範圍日』）！",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
