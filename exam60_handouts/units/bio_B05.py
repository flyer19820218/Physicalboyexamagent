"""B05｜神經、內分泌與感應行為（6 張教學投影片）"""


def _svg_nerve_pathways(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    hl_bg = "#FEF2F2" if mode == "teacher" else "#E5E7EB"
    t_ref = "反射（快・不經大腦）" if mode == "teacher" else "＿＿（快・不經＿＿）"
    t_con = "意識（經大腦產生感覺與命令）" if mode == "teacher" else "＿＿（經＿＿產生感覺與命令）"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 96" width="100%" height="94">
        <defs>
          <marker id="arrN5" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
          <marker id="arrN5b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c2}"/>
          </marker>
        </defs>
        <!-- Row 1: Reflex arc -->
        <rect x="4" y="4" width="682" height="40" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1"/>
        <text x="14" y="18" font-size="8.7" font-weight="800" fill="{cf}">① {t_ref}</text>
        <text x="14" y="34" font-size="7.8" fill="{mut}">例：觸電縮手（脊髓）、眨眼（腦幹）</text>
        <rect x="210" y="10" width="66" height="26" rx="4" fill="#fff" stroke="{ink}" stroke-width="1"/>
        <text x="243" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="{ink}">受器</text>
        <line x1="276" y1="23" x2="310" y2="23" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrN5)"/>
        <rect x="313" y="10" width="76" height="26" rx="4" fill="#fff" stroke="{c1}" stroke-width="1"/>
        <text x="351" y="27" text-anchor="middle" font-size="8.6" font-weight="700" fill="{ink}">感覺神經元</text>
        <line x1="389" y1="23" x2="420" y2="23" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrN5)"/>
        <rect x="423" y="10" width="84" height="26" rx="4" fill="{hl_bg}" stroke="{cf}" stroke-width="1.2"/>
        <text x="465" y="27" text-anchor="middle" font-size="8.8" font-weight="800" fill="{cf}">脊髓／腦幹</text>
        <line x1="507" y1="23" x2="538" y2="23" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrN5)"/>
        <rect x="541" y="10" width="76" height="26" rx="4" fill="#fff" stroke="{c1}" stroke-width="1"/>
        <text x="579" y="27" text-anchor="middle" font-size="8.6" font-weight="700" fill="{ink}">運動神經元</text>
        <line x1="617" y1="23" x2="634" y2="23" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrN5)"/>
        <rect x="636" y="10" width="44" height="26" rx="4" fill="#fff" stroke="{ink}" stroke-width="1"/>
        <text x="658" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="{ink}">動器</text>

        <!-- Row 2: Conscious pathway -->
        <rect x="4" y="50" width="682" height="42" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1"/>
        <text x="14" y="64" font-size="8.7" font-weight="800" fill="{cf}">② {t_con}</text>
        <text x="14" y="81" font-size="7.8" fill="{mut}">頸部以上不經脊髓；頸部以下必經脊髓</text>
        <rect x="210" y="58" width="54" height="26" rx="4" fill="#fff" stroke="{ink}" stroke-width="1"/>
        <text x="237" y="75" text-anchor="middle" font-size="8.8" font-weight="800" fill="{ink}">受器</text>
        <line x1="264" y1="71" x2="286" y2="71" stroke="{c2}" stroke-width="1.4" marker-end="url(#arrN5b)"/>
        <rect x="288" y="58" width="66" height="26" rx="4" fill="#fff" stroke="{c2}" stroke-width="1"/>
        <text x="321" y="75" text-anchor="middle" font-size="8.2" font-weight="700" fill="{ink}">感覺神經</text>
        <line x1="354" y1="71" x2="374" y2="71" stroke="{c2}" stroke-width="1.4" marker-end="url(#arrN5b)"/>
        <rect x="376" y="58" width="64" height="26" rx="4" fill="{hl_bg}" stroke="{cf}" stroke-width="1.3"/>
        <text x="408" y="75" text-anchor="middle" font-size="9.2" font-weight="800" fill="{cf}">大腦</text>
        <line x1="440" y1="71" x2="462" y2="71" stroke="{c2}" stroke-width="1.4" marker-end="url(#arrN5b)"/>
        <rect x="464" y="58" width="64" height="26" rx="4" fill="#fff" stroke="{c2}" stroke-width="1" stroke-dasharray="3,2"/>
        <text x="496" y="75" text-anchor="middle" font-size="8" font-weight="700" fill="{mut}">（脊髓）</text>
        <line x1="528" y1="71" x2="548" y2="71" stroke="{c2}" stroke-width="1.4" marker-end="url(#arrN5b)"/>
        <rect x="550" y="58" width="66" height="26" rx="4" fill="#fff" stroke="{c2}" stroke-width="1"/>
        <text x="583" y="75" text-anchor="middle" font-size="8.2" font-weight="700" fill="{ink}">運動神經</text>
        <line x1="616" y1="71" x2="634" y2="71" stroke="{c2}" stroke-width="1.4" marker-end="url(#arrN5b)"/>
        <rect x="636" y="58" width="44" height="26" rx="4" fill="#fff" stroke="{ink}" stroke-width="1"/>
        <text x="658" y="75" text-anchor="middle" font-size="8.8" font-weight="800" fill="{ink}">動器</text>
      </svg>
    </div>'''


def _svg_plant_response(p: dict, mode: str) -> str:
    c1, c1bg = p["primary"], p["primary_soft"]
    c2, c2bg = p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    cf = ans if mode == "teacher" else ink
    sun_bg = "#FDE68A" if mode == "teacher" else "#E5E7EB"
    t_aux = "背光側生長素多 → 莖向光彎" if mode == "teacher" else "背光側＿＿素多 → 莖＿＿彎"
    t_geo = "黑暗橫放：莖背地向上、根向地向下" if mode == "teacher" else "黑暗橫放：莖＿＿向上、根＿＿向下"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 88" width="100%" height="86">
        <!-- Left: Phototropism -->
        <rect x="4" y="3" width="336" height="82" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1"/>
        <text x="16" y="17" font-size="9" font-weight="800" fill="{c1}">① 向光性（生長素分布不均・慢速生長差異）</text>
        <!-- Sun at top-left -->
        <circle cx="38" cy="36" r="8" fill="{sun_bg}" stroke="{c2}" stroke-width="1.1"/>
        <line x1="48" y1="40" x2="66" y2="48" stroke="{c2}" stroke-width="1.2" stroke-dasharray="3,2"/>
        <!-- Pot + bent stem toward left -->
        <rect x="68" y="64" width="36" height="15" rx="2" fill="#E2E8F0" stroke="{ink}" stroke-width="1"/>
        <path d="M 86,64 Q 88,46 66,34" fill="none" stroke="{c1}" stroke-width="3.2" stroke-linecap="round"/>
        <text x="116" y="38" font-size="8.7" font-weight="800" fill="{cf}">{t_aux}</text>
        <text x="116" y="54" font-size="8.2" fill="{ink}">• <tspan font-weight="800">莖</tspan>：高濃度生長素「促進」生長</text>
        <text x="116" y="68" font-size="8.2" fill="{ink}">• <tspan font-weight="800">根</tspan>：高濃度生長素反而「抑制」生長</text>
        <text x="116" y="80" font-size="7.8" fill="{mut}">（故根、莖對重力的生長方向剛好相反！）</text>

        <!-- Right: Geotropism & Turgor -->
        <rect x="350" y="3" width="336" height="82" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1"/>
        <text x="362" y="17" font-size="9" font-weight="800" fill="{c2}">② 向地／背地性（重力）＆ 膨壓運動（水分）</text>
        <!-- Horizontal seedling -->
        <rect x="372" y="42" width="16" height="24" rx="2" fill="#E2E8F0" stroke="{ink}" stroke-width="1"/>
        <path d="M 388,52 Q 410,50 422,31" fill="none" stroke="{c1}" stroke-width="2.6" stroke-linecap="round"/>
        <path d="M 372,56 Q 360,60 362,76" fill="none" stroke="{mut}" stroke-width="2" stroke-linecap="round"/>
        <text x="434" y="35" font-size="8.5" font-weight="800" fill="{cf}">{t_geo}</text>
        <line x1="434" y1="43" x2="676" y2="43" stroke="#CBD5E1" stroke-width="0.7"/>
        <text x="434" y="57" font-size="8.5" font-weight="800" fill="{ink}">膨壓運動（非向性・快且可逆）：</text>
        <text x="434" y="70" font-size="8.1" fill="{ink}">含羞草觸發、捕蠅草捕蟲、酢漿草睡眠、</text>
        <text x="434" y="81" font-size="8.1" fill="{ink}">氣孔開合（皆與「水分進出」有關）</text>
      </svg>
    </div>'''


def build_teaching_slides(mode: str, h: dict) -> list:
    p = h["get_palette"](mode, "bio")
    b = lambda ans, w=3.6: h["blk"](ans, mode, w)
    tb = lambda lbl, q, a: h["think_box"](lbl, q, a, mode)
    img_cls = "cap-fig teach-fig bw" if mode == "student" else "cap-fig teach-fig"
    wide_cls = "cap-fig teach-fig-wide bw" if mode == "student" else "cap-fig teach-fig-wide"
    cns_uri = (h["assets_dir"] / "B05_cns_anatomy.png").resolve().as_uri()
    trop_uri = (h["assets_dir"] / "B05_plant_tropism.png").resolve().as_uri()

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">神經、內分泌與感應行為｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {h["svg_concept_map"]("感應與協調", [
            ("① 中樞神經構造", "腦＋脊髓分工", "大腦（感覺意識）、小腦（平衡）、腦幹（生命）", "脊髓負責傳導訊息與控制「頸部以下」的反射"),
            ("② 反射 vs 意識", "神經傳導路徑", "反射不經大腦（快）；意識必經大腦（可練習縮短）", "感覺一律由大腦產生；眼睛／鼻子只是受器"),
            ("③ 內分泌系統", "無導管・血運送", "腦垂腺、甲狀腺、副甲狀腺、胰島、腎上腺、性腺", "神經反應快、短、局部；內分泌慢、長、廣泛"),
            ("④ 植物感應行為", "向性 vs 膨壓", "向性由生長素引起（慢、不可逆：向光／向地／向觸）", "膨壓運動由水分引起（快、可逆：觸發／捕蟲／睡眠）"),
        ], p, mode, "bio")}
        {tb("先想想", "手指不小心碰到熱鍋時，「立刻縮手」和「覺得好痛」哪一件事先發生？各自的控制中樞是誰？", "「立刻縮手」先發生（脊髓控制的反射，路徑短、不經大腦）；訊號再往上傳到「大腦」才產生痛覺！",)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">中樞神經四構造與周圍神經分工</span></div>
        <span class="badge-tag">解剖圖對照</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.52fr 0.62fr;gap:8px;align-items:center;">
          <div style="display:flex;flex-direction:column;gap:4px;">
            <table class="tbl">
              <thead>
                <tr><th style="width:18%">中樞部位</th><th style="width:38%">核心功能（考題關鍵字）</th><th style="width:44%">經典例子與會考陷阱</th></tr>
              </thead>
              <tbody>
                <tr><td><b>{b("大腦", 2.6)}</b></td><td class="left">所有「感覺」、思考記憶、意識運動</td><td class="left">榴槤香臭、聽槍聲起跑、練習縮時</td></tr>
                <tr><td><b>{b("小腦", 2.6)}</b></td><td class="left">協調肌肉活動、維持身體<b>{b("平衡", 2.4)}</b></td><td class="left">閉眼單腳站立、騎車、走鋼索</td></tr>
                <tr class="highlight-row"><td><b>{b("腦幹", 2.6)}</b></td><td class="left"><b>生命中樞</b>（呼吸心跳）＋頸以上反射</td><td class="left">瞳孔縮放、眨眼、吞嚥、打噴嚏</td></tr>
                <tr><td><b>{b("脊髓", 2.6)}</b></td><td class="left">訊息傳導＋頸以下四肢反射</td><td class="left">觸電縮手、踩釘縮腳、膝跳反射</td></tr>
              </tbody>
            </table>
            <div class="note-strip"><b>周圍神經：</b>腦神經 12 對（頭頸）、脊神經 31 對（軀幹四肢）；腦受腦殼、脊髓受脊椎骨保護。</div>
          </div>
          <div class="cap-fig-box" style="padding:3px 4px;">
            <img class="{img_cls}" src="{cns_uri}" style="max-height:158px;">
          </div>
        </div>
        {tb("115 會考原題", "阿強賽跑時「一聽到槍聲便邁開步伐起跑」，請問產生槍聲聽覺的是大腦、小腦、腦幹還是脊髓？", "是「大腦」！耳朵僅是受器，所有的感覺（聽覺、視覺、嗅覺、痛覺）與意識決策全由大腦產生。",)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">反射 vs 意識傳導路徑（必考陷阱拆解）</span></div>
        <span class="badge-tag">路徑判斷</span>
      </div>
      <div class="slide-content">
        {_svg_nerve_pathways(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 老師精華：要不要經過脊髓？</div>
            <ul class="bullet-list">
              <li><b>受器與動器皆在頸部以上</b>：不經脊髓（例：看到美食流口水、看明星大聲尖叫）。</li>
              <li><b>任一端在頸部以下</b>：必經 {b("脊髓", 2.6)}（例：聽槍聲起跑、看明星追著跑）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 四大高頻陷阱（104、110、114 會考）</div>
            <ul class="bullet-list">
              <li>只要經「<b>練習縮短時間</b>」→ 必為 {b("大腦", 2.6)} 意識！</li>
              <li><b>視覺疲勞</b>：凝視色圖後看白紙見互補色（<b>負片後像</b>），屬大腦視覺暫留與疲勞。</li>
            </ul>
          </div>
        </div>
        {tb("114 會考真題辨析", "看到明星時，小明原地大聲尖叫、阿華追著明星跑：兩人的「受器」都是什麼？兩人的「控制中樞」都是誰？", "兩人的受器都是「眼睛」（不是嘴巴或腳！）；控制中樞都是「大腦」；且兩人都同時用到感覺與運動神經元！",)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">內分泌系統：六大腺體與激素功能總表</span></div>
        <span class="badge-tag">血液運送</span>
      </div>
      <div class="slide-content">
        <div class="lead-line" style="font-size:8.3pt;">
          ▸ <b>內分泌腺特色：</b>無導管，分泌少量 <b>{b("激素（荷爾蒙）", 4.8)}</b> 直接進入 <b>{b("血液", 2.6)}</b> 運至目標器官（註：消化腺／汗腺有導管屬外分泌）。
        </div>
        <table class="tbl">
          <thead>
            <tr><th style="width:17%">內分泌腺</th><th style="width:20%">分泌激素</th><th style="width:63%">主要生理功能與分泌異常表現</th></tr>
          </thead>
          <tbody>
            <tr><td><b>腦垂腺</b></td><td>生長激素・促激素</td><td class="left">內分泌總指揮（主腺）；幼年過多→巨人症、過少→侏儒症</td></tr>
            <tr><td><b>甲狀腺</b></td><td>甲狀腺素</td><td class="left">促進細胞代謝與生長發育；過多→亢進（消瘦易怒、眼凸）</td></tr>
            <tr><td><b>{b("副甲狀腺", 3.8)}</b></td><td>副甲狀腺素</td><td class="left">調節血中 <b>{b("鈣", 1.8)}</b> 濃度；過多→釋出骨鈣造成骨質疏鬆（113 會考）</td></tr>
            <tr class="highlight-row"><td><b>{b("胰島", 2.8)}</b></td><td>胰島素／升糖素</td><td class="left">胰島素降血糖（促肝糖合成）；升糖素升血糖（促肝糖分解）</td></tr>
            <tr><td><b>腎上腺</b></td><td>腎上腺素</td><td class="left">緊張危急時分泌：心跳加快、血壓升、<b>血糖急升</b>、腸胃蠕動減慢</td></tr>
            <tr><td><b>性腺</b></td><td>雄性／雌性激素</td><td class="left">睪丸／卵巢分泌，促進生殖器官發育與「第二性徵」表現</td></tr>
          </tbody>
        </table>
        {tb("112 會考陷阱", "高糖飲料讓血糖急遽上升，此時會刺激哪一個構造分泌哪一種激素來降血糖？（小心別寫成肝臟！）", "由胰臟內的「胰島」分泌「胰島素」（肝臟只是儲存肝糖的倉庫，不是分泌胰島素的腺體！）。",)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">神經 vs 內分泌系統比較與動物行為</span></div>
        <span class="badge-tag">雙系統統整</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:18%">比較項目</th><th style="width:41%">神經系統</th><th style="width:41%">內分泌系統</th></tr>
          </thead>
          <tbody>
            <tr><td><b>訊息傳遞方式</b></td><td>神經元電訊號（沿神經纖維傳遞）</td><td>激素經由 <b>{b("血液循環", 3.8)}</b> 運送</td></tr>
            <tr><td><b>作用速度</b></td><td>{b("極快", 2.6)}（毫秒～秒級）</td><td>{b("較慢", 2.6)}（數秒～數小時）</td></tr>
            <tr><td><b>作用範圍</b></td><td>較局限（特定肌肉或腺體）</td><td>較 <b>{b("廣泛", 2.6)}</b>（凡具受體的目標器官皆作用）</td></tr>
            <tr><td><b>持續時間</b></td><td>短暫（刺激消失即結束）</td><td>較 <b>{b("持久", 2.6)}</b>（如生長發育、血糖調節）</td></tr>
          </tbody>
        </table>
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 本能行為（生來就會・免學習）</div>
            <ul class="bullet-list">
              <li>例：飛蛾「<b>正趨光性</b>」、蚯蚓負趨光性、候鳥遷徙、蜘蛛結網、嬰兒吸吮、蜜蜂舞。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 學習行為（經由大腦練習獲得）</div>
            <ul class="bullet-list">
              <li>例：老鼠走迷宮、黑猩猩用樹枝釣白蟻、人類騎車寫字（大腦愈發達學習力愈強）。</li>
            </ul>
          </div>
        </div>
        {tb("名詞辨析", "「飛蛾撲火」屬於「正趨光性」還是「向光性」？兩者差在哪裡？", "動物朝向或背離刺激「移動身體」叫「趨性」（正趨光性）；植物固定在原地靠生長彎曲才叫「向性」！",)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">植物的感應：向性 vs 膨壓運動</span></div>
        <span class="badge-tag">必考植物感應</span>
      </div>
      <div class="slide-content">
        <div style="display:grid;grid-template-columns:1.22fr 0.92fr;gap:8px;align-items:center;">
          <div class="cap-fig-box" style="padding:3px 5px;">
            <img class="{img_cls}" src="{trop_uri}" style="max-height:158px;">
          </div>
          <div style="display:flex;flex-direction:column;gap:5px;">
            <div class="card-soft">
              <div class="card-title">▸ {b("向性", 2.4)}（{b("生長素", 3.0)}分布不均・慢）</div>
              <ul class="bullet-list">
                <li>兩側細胞生長速率不同而彎曲（不可逆）。</li>
                <li>例：莖向光・背地、根向地・向濕、捲鬚向觸。</li>
              </ul>
            </div>
            <div class="card">
              <div class="card-title">▸ {b("膨壓運動", 3.6)}（{b("水分進出", 3.4)}・快）</div>
              <ul class="bullet-list">
                <li>細胞膨壓變化造成，反應快且可逆（<b>非向性</b>）。</li>
                <li>例：含羞草觸發、捕蠅草捕蟲、酢漿草睡眠、氣孔開合。</li>
              </ul>
            </div>
          </div>
        </div>
        {tb("111 會考原題", "朱槿向光彎曲、捕蠅草閉合、酢漿草夜晚葉片下垂、含羞草觸碰閉合，哪一個從刺激到反應所需時間「最長」？", "「朱槿向光彎曲」！因向光性需靠生長素讓兩側細胞生長速率不同而慢慢彎曲，其餘三者皆為快速的膨壓運動。",)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]
