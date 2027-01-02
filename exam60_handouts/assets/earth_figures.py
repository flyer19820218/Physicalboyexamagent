"""國三地球科學原創商用級向量教學圖解（E01～E04 共 35 張）。
全向量繪製、無表情符號、文字與上下標皆採 SVG tspan，支援教師全彩版與學生純灰階版。
"""
import math


def render(kind: str, mode: str, theme: str = "earth") -> str:
    stu = mode == "student"
    # Semantic Earth Science palette (color for teacher, high-contrast pure grayscale for student)
    if stu:
        ink = "#111827"
        mut = "#4b5563"
        amber = "#1f2937"
        amber_l = "#e5e7eb"
        amber_s = "#f3f4f6"
        blue = "#374151"
        blue_l = "#d1d5db"
        blue_s = "#f3f4f6"
        teal = "#1f2937"
        teal_l = "#e5e7eb"
        red = "#111827"
        red_l = "#d1d5db"
        brown = "#4b5563"
        brown_l = "#d1d5db"
        rock = "#9ca3af"
        rock_d = "#4b5563"
        sun = "#6b7280"
        sun_l = "#e5e7eb"
        green = "#374151"
        green_l = "#e5e7eb"
        bg = "#fafafa"
    else:
        ink = "#0f172a"
        mut = "#475569"
        amber = "#b45309"
        amber_l = "#fde68a"
        amber_s = "#fffbeb"
        blue = "#1d4ed8"
        blue_l = "#bfdbfe"
        blue_s = "#eff6ff"
        teal = "#0f766e"
        teal_l = "#ccfbf1"
        red = "#dc2626"
        red_l = "#fecaca"
        brown = "#92400e"
        brown_l = "#fed7aa"
        rock = "#cbd5e1"
        rock_d = "#64748b"
        sun = "#ea580c"
        sun_l = "#fef08a"
        green = "#15803d"
        green_l = "#dcfce7"
        bg = "#f8fafc"

    out = []
    add = out.append
    vw, vh = 360, 215

    def txt(x, y, s, c=ink, sz=11.5, w=700, anchor="middle"):
        add(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{sz}" font-weight="{w}" fill="{c}">{s}</text>')

    def path(d, c=ink, sw=1.5, fill="none", extra=""):
        add(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')

    def line(x1, y1, x2, y2, c=ink, sw=1.4, dash=""):
        ex = f'stroke-dasharray="{dash}"' if dash else ""
        path(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}", c, sw, "none", ex)

    def rect(x, y, w, h, fill=bg, c=ink, sw=1.2, rx=4, extra=""):
        add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}" {extra}/>')

    def circ(x, y, r, fill="#ffffff", c=ink, sw=1.4, extra=""):
        add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}" {extra}/>')

    def ell(x, y, rx, ry, fill="#ffffff", c=ink, sw=1.3, extra=""):
        add(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" stroke="{c}" stroke-width="{sw}" {extra}/>')

    def poly(pts, fill="none", c=ink, sw=1.3, extra=""):
        ps = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        add(f'<polygon points="{ps}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" {extra}/>')

    def arrow(x1, y1, x2, y2, c=ink, sw=1.7, head=7.0):
        ang = math.atan2(y2 - y1, x2 - x1)
        ca, sa = math.cos(ang), math.sin(ang)
        line(x1, y1, x2 - (head * 0.65) * ca, y2 - (head * 0.65) * sa, c, sw)
        p1 = (x2, y2)
        p2 = (x2 - head * ca - head * 0.42 * sa, y2 - head * sa + head * 0.42 * ca)
        p3 = (x2 - head * ca + head * 0.42 * sa, y2 - head * sa - head * 0.42 * ca)
        poly([p1, p2, p3], c, c, 0.4)

    def curve_arrow(x1, y1, cx, cy, x2, y2, c=ink, sw=1.7, head=7.0):
        path(f"M{x1:.1f} {y1:.1f}Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}", c, sw)
        ang = math.atan2(y2 - cy, x2 - cx)
        ca, sa = math.cos(ang), math.sin(ang)
        p1 = (x2, y2)
        p2 = (x2 - head * ca - head * 0.42 * sa, y2 - head * sa + head * 0.42 * ca)
        p3 = (x2 - head * ca + head * 0.42 * sa, y2 - head * sa - head * 0.42 * ca)
        poly([p1, p2, p3], c, c, 0.4)

    # =========================================================================
    # E01: 水循環、地下水、地貌海岸與岩石礦物（8 張）
    # =========================================================================
    if kind == "e01_water_res":
        # Top: Water resources bar; Bottom: Water cycle
        txt(180, 15, "地球水資源分布（總量 100%）", amber, 12)
        rect(16, 22, 260, 22, blue_l, blue, 1.3, 3)
        rect(276, 22, 46, 22, teal_l, teal, 1.3, 3)
        rect(322, 22, 22, 22, amber_l, amber, 1.3, 3)
        txt(146, 37, "海水 97.5%（含鹽不可直飲）", blue, 10.5)
        txt(299, 37, "冰川", teal, 9.5)
        txt(299, 56, "1.74%", teal, 9.5)
        txt(333, 56, "0.76%", amber, 9.5)
        txt(146, 56, "淡水僅占 2.5%，可用液態淡水不到 1%", mut, 9.5, 600)
        # Water cycle diagram
        rect(14, 68, 332, 138, bg, rock_d, 1.0, 6)
        # Mountain & land & sea
        poly([(16, 198), (16, 122), (76, 95), (145, 148), (218, 165), (218, 198)], amber_s, brown, 1.3)
        rect(218, 168, 126, 36, blue_l, blue, 1.2, 0)
        txt(280, 190, "海洋（最大水庫）", blue, 10.5)
        txt(82, 186, "地下水入滲", brown, 9.8)
        # Cloud
        path("M115 94 C105 94 102 82 113 80 C117 70 135 70 140 78 C151 74 162 84 155 94 Z", blue, 1.3, "#ffffff")
        path("M245 92 C236 92 234 82 243 80 C248 72 263 72 268 80 C278 76 286 86 280 92 Z", blue, 1.3, "#ffffff")
        txt(135, 88, "凝結成雲", blue, 9.2)
        # Arrows: evaporation, advection, precipitation, runoff, infiltration
        arrow(265, 162, 265, 102, red, 1.6)
        txt(296, 135, "蒸發", red, 10.2)
        arrow(235, 84, 166, 84, blue, 1.6)
        txt(200, 78, "水氣輸送", blue, 9.5)
        for rx in (122, 136, 150):
            line(rx, 97, rx - 4, 114, blue, 1.3, "3 2")
        txt(106, 112, "降水", blue, 10)
        arrow(132, 144, 212, 164, teal, 1.6)
        txt(175, 147, "地表逕流", teal, 9.5)
        arrow(110, 166, 212, 178, brown, 1.4)

    elif kind == "e01_groundwater":
        txt(180, 14, "地下水剖面、水井與超抽災害", amber, 12)
        # Rain
        for x in range(28, 170, 18):
            line(x, 22, x - 5, 36, blue, 1.1, "3 2")
        txt(205, 32, "雨水下滲補充", blue, 10)
        # Ground surface with hill + valley/river + coast
        poly([(16, 198), (16, 56), (95, 50), (145, 82), (175, 82), (225, 62), (290, 74), (290, 198)], amber_s, brown, 1.3)
        # Saturated zone (below water table)
        poly([(16, 152), (16, 88), (95, 82), (145, 92), (175, 92), (225, 86), (255, 106), (290, 102), (290, 152)], blue_l, blue, 1.0)
        # Impermeable shale layer at bottom
        rect(16, 152, 328, 46, rock, rock_d, 1.2, 0)
        for y in (164, 176, 188):
            for x in range(26, 330, 32):
                line(x, y, x + 16, y, rock_d, 0.9)
        txt(180, 179, "不透水層（頁岩，顆粒細、孔隙極小）", ink, 10.5)
        # River in valley
        poly([(142, 82), (150, 92), (170, 92), (178, 82)], blue, blue, 1.0)
        txt(160, 76, "河流", blue, 9.5)
        # Sea on right + saltwater intrusion wedge
        rect(290, 88, 54, 64, blue_s, blue, 1.2, 0)
        poly([(290, 152), (290, 114), (242, 152)], red_l, red, 1.2)
        txt(317, 118, "海水", blue, 10)
        txt(275, 145, "鹹化", red, 9)
        # Water table red dashed line
        path("M16 88 L95 82 L145 92 L175 92 L225 86 L255 106 L290 102", red, 1.8, "none", 'stroke-dasharray="5 3"')
        # Normal well
        rect(70, 50, 10, 78, "#ffffff", ink, 1.2, 0)
        rect(71, 84, 8, 43, blue_l, "none", 0, 0)
        txt(75, 45, "一般水井", ink, 9.5)
        # Over-pumped well + cone of depression
        rect(250, 66, 10, 68, "#ffffff", red, 1.3, 0)
        arrow(255, 65, 255, 46, red, 1.5)
        txt(258, 42, "超抽地下水", red, 9.8)
        # Labels
        txt(44, 72, "砂岩透水層", brown, 9.2)
        txt(115, 126, "飽和帶（地下水）", blue, 10.2)
        txt(198, 106, "地下水面", red, 9.8)
        txt(180, 209, "超抽 → 地下水面下降 → 地層下陷、海水倒灌", red, 9.8)

    elif kind == "e01_river_stages":
        txt(180, 14, "河流上中下游：侵蝕、搬運與沉積", amber, 12)
        # Profile mountain -> valley -> alluvial fan -> plain -> delta -> sea
        poly([(14, 152), (14, 34), (62, 46), (118, 96), (255, 126), (346, 152)], amber_s, brown, 1.4)
        # Sea on right
        poly([(272, 129), (346, 129), (346, 152), (272, 152)], blue_l, blue, 1.1)
        # River curve
        path("M36 42 Q85 88 145 106 T275 129", blue, 2.8)
        # Alluvial fan at foothill
        poly([(118, 96), (142, 104), (168, 118), (126, 116)], brown_l, brown, 1.1)
        txt(144, 92, "沖積扇(陸地)", brown, 9.5)
        # Delta at sea mouth
        poly([(255, 126), (288, 128), (280, 138), (252, 136)], amber_l, amber, 1.1)
        txt(292, 118, "三角洲(出海口)", amber, 9.5)
        txt(320, 144, "海", blue, 10)
        # Stage brackets & rock shapes below
        rect(14, 158, 106, 52, bg, rock_d, 1.0, 4)
        rect(126, 158, 108, 52, bg, rock_d, 1.0, 4)
        rect(240, 158, 106, 52, bg, rock_d, 1.0, 4)
        # Upstream angular rocks
        poly([(32, 186), (44, 174), (58, 182), (52, 198), (34, 197)], rock, ink, 1.2)
        poly([(64, 184), (74, 176), (86, 188), (74, 198)], rock, ink, 1.2)
        txt(67, 170, "上游：大且有稜角", brown, 9.5)
        txt(67, 206, "坡陡流速快・侵蝕強", mut, 8.6, 600)
        # Midstream rounded pebbles
        ell(155, 188, 11, 7, rock, ink, 1.1)
        ell(182, 186, 9, 6, rock, ink, 1.1)
        ell(205, 189, 8, 5, rock, ink, 1.1)
        txt(180, 170, "中游：搬運磨圓", teal, 9.5)
        txt(180, 206, "碰撞摩擦變鵝卵石", mut, 8.6, 600)
        # Downstream fine sand
        for sx, sy in [(262,186),(272,190),(282,185),(293,191),(303,186),(313,190),(322,187)]:
            circ(sx, sy, 2.5, rock_d, ink, 0.7)
        txt(293, 170, "下游：細砂泥土", blue, 9.5)
        txt(293, 206, "坡緩流速慢・沉積強", mut, 8.6, 600)
        # Labels on slope
        txt(44, 30, "上游", brown, 10)
        txt(182, 118, "中下游", teal, 10)

    elif kind == "e01_four_agents":
        # 2x2 grid: V-valley, U-valley, Mushroom/differential erosion, Sea erosion sequence
        boxes = [
            (8, 8, 168, 96, "① 河流：V 型谷"),
            (184, 8, 168, 96, "② 冰川：U 型谷＋擦痕"),
            (8, 112, 168, 96, "③ 風蝕與差異侵蝕"),
            (184, 112, 168, 96, "④ 海浪：海蝕地形演變"),
        ]
        for x, y, w, h, t in boxes:
            rect(x, y, w, h, bg, rock_d, 1.0, 5)
            txt(x + w / 2, y + 15, t, amber, 10.5)
        # 1. V-valley
        poly([(20, 96), (20, 38), (92, 86), (164, 38), (164, 96)], amber_s, brown, 1.3)
        poly([(80, 78), (92, 86), (104, 78)], blue_l, blue, 1.1)
        arrow(92, 48, 92, 74, blue, 1.5)
        txt(92, 42, "向下侵蝕", blue, 9)
        # 2. U-valley
        poly([(196, 96), (196, 36), (222, 36), (232, 82), (304, 82), (314, 36), (340, 36), (340, 96)], blue_s, blue, 1.3)
        path("M226 60 Q268 74 310 60 L304 82 L232 82 Z", teal, 1.0, teal_l)
        txt(268, 52, "冰川刮蝕寬谷", teal, 9.2)
        txt(268, 75, "冰磧石大小混雜", ink, 8.8)
        # 3. Differential erosion (sandstone cap over softer shale)
        rect(48, 134, 88, 18, amber_l, brown, 1.3, 3)
        poly([(66, 152), (118, 152), (110, 186), (74, 186)], rock, rock_d, 1.2)
        rect(30, 186, 124, 14, amber_s, brown, 1.1, 2)
        txt(92, 146, "砂岩（較硬抗蝕）", brown, 8.8)
        txt(92, 173, "頁岩（較軟）", ink, 8.8)
        arrow(22, 168, 56, 168, blue, 1.4)
        txt(36, 162, "風/浪", blue, 8.5)
        # 4. Sea erosion: cliff -> cave -> arch -> stack + platform
        rect(192, 182, 152, 18, blue_l, blue, 1.0, 0)
        # Cliff + arch + stack
        poly([(194, 182), (194, 136), (238, 136), (242, 164), (258, 164), (262, 138), (288, 138), (294, 182)], amber_s, brown, 1.2)
        poly([(236, 182), (242, 158), (258, 158), (264, 182)], blue_s, brown, 1.1)  # arch hole
        poly([(314, 182), (317, 144), (332, 144), (336, 182)], amber_s, brown, 1.2)  # sea stack
        txt(214, 156, "海蝕崖", brown, 8.5)
        txt(250, 152, "海蝕拱門", brown, 8.2)
        txt(325, 141, "海石柱", brown, 8.5)
        txt(268, 195, "海蝕平臺（波浪長期掏蝕）", blue, 8.8)

    elif kind == "e01_meander_coast":
        # Top: Meander + Bridge pier exposure
        rect(8, 6, 166, 98, bg, rock_d, 1.0, 5)
        txt(91, 20, "曲流：凹岸侵蝕・凸岸沉積", amber, 10)
        path("M20 46 Q90 22 108 62 T162 84", blue_l, 22)
        path("M20 46 Q90 22 108 62 T162 84", blue, 1.6, "none", 'stroke-dasharray="4 3"')
        txt(136, 44, "凹岸(流速快)", red, 8.8)
        txt(136, 55, "侵蝕崩塌", red, 8.8)
        txt(56, 76, "凸岸(流速慢)", teal, 8.8)
        txt(56, 88, "泥砂沉積", teal, 8.8)
        # Top right: Downstream sand mining -> bridge pier exposed
        rect(182, 6, 170, 98, bg, rock_d, 1.0, 5)
        txt(267, 20, "下游採砂 → 橋墩裸露", red, 10)
        line(190, 44, 344, 44, ink, 2.5)  # bridge deck
        rect(224, 44, 10, 46, rock, ink, 1.1, 0)
        rect(264, 44, 10, 46, rock, ink, 1.1, 0)
        line(190, 62, 344, 72, blue, 1.3, "4 2")  # original bed
        path("M190 66 L245 78 L295 92 L344 94", brown, 2.0)  # eroded bed
        txt(220, 38, "橋面", ink, 8.8)
        txt(318, 65, "原河床", blue, 8.5)
        txt(315, 86, "採砂凹陷", red, 8.8)
        txt(244, 98, "上游坡變陡・加速下切", red, 8.6)
        # Bottom: Coastline balance
        rect(8, 110, 344, 98, bg, rock_d, 1.0, 5)
        txt(180, 125, "海岸線進退平衡：河流輸砂 vs 海浪侵蝕", amber, 10.5)
        poly([(18, 198), (18, 148), (140, 148), (178, 168), (178, 198)], amber_s, brown, 1.3)
        rect(178, 168, 164, 30, blue_l, blue, 1.2, 0)
        # Dam blocking sand
        rect(62, 136, 12, 24, rock_d, ink, 1.2, 1)
        txt(68, 133, "水庫攔砂", red, 9)
        arrow(82, 152, 158, 162, brown, 1.8)
        txt(120, 145, "河流輸砂減少", brown, 9.2)
        arrow(265, 178, 186, 178, blue, 2.0)
        txt(256, 162, "海浪侵蝕 ＞ 沉積", blue, 9.8)
        txt(256, 192, "海岸線向陸地退縮", red, 9.8)
        line(178, 154, 178, 198, red, 1.5, "3 2")
        arrow(176, 176, 154, 176, red, 1.8)

    elif kind == "e01_rock_cycle":
        txt(180, 14, "三大岩類成因與岩石循環", amber, 12)
        # 3 boxes in triangle
        rect(122, 24, 116, 30, red_l, red, 1.4, 6)
        txt(180, 43, "火成岩（岩漿冷卻）", red, 10.5)
        rect(16, 112, 122, 32, amber_l, brown, 1.4, 6)
        txt(77, 132, "沉積岩（壓密膠結）", brown, 10.5)
        rect(222, 112, 122, 32, teal_l, teal, 1.4, 6)
        txt(283, 132, "變質岩（高溫高壓）", teal, 10.5)
        # Arrows between them
        curve_arrow(122, 46, 72, 68, 68, 110, brown, 1.6)
        txt(52, 74, "風化侵蝕", brown, 9.2)
        txt(52, 86, "搬運沉積", brown, 9.2)
        arrow(140, 128, 220, 128, teal, 1.6)
        txt(180, 122, "深埋高溫高壓", teal, 9.2)
        curve_arrow(290, 110, 292, 68, 240, 46, red, 1.6)
        txt(312, 74, "熔融再冷卻", red, 9.2)
        curve_arrow(235, 112, 180, 92, 125, 112, brown, 1.2)
        # Bottom comparison: cooling speed vs crystal size
        rect(16, 154, 158, 54, bg, rock_d, 1.0, 5)
        rect(186, 154, 158, 54, bg, rock_d, 1.0, 5)
        txt(95, 168, "噴出地表・快速冷卻", red, 9.8)
        txt(95, 182, "結晶細小：玄武岩、安山岩", ink, 9.2)
        for dx in range(42, 150, 14):
            circ(dx, 196, 1.8, rock_d, ink, 0.5)
        txt(265, 168, "地下深處・緩慢冷卻", amber, 9.8)
        txt(265, 182, "結晶粗大：花岡岩", ink, 9.2)
        for dx in range(218, 322, 22):
            poly([(dx-6, 199), (dx-3, 190), (dx+5, 191), (dx+6, 200)], amber_l, ink, 0.9)

    elif kind == "e01_minerals":
        txt(180, 14, "礦物辨識：相互刻劃硬度與條痕", amber, 12)
        # Top: Scratch test
        rect(14, 24, 332, 82, bg, rock_d, 1.0, 6)
        txt(180, 40, "硬度＝抵抗磨損能力（互劃留下凹痕者較軟）", blue, 10)
        poly([(42, 88), (74, 52), (118, 54), (104, 92)], amber_l, brown, 1.4)
        txt(82, 76, "石英(7)", brown, 10.5)
        arrow(120, 72, 158, 72, red, 1.8)
        txt(139, 64, "刻劃", red, 9.5)
        rect(166, 54, 88, 38, blue_s, blue, 1.3, 4)
        line(180, 66, 240, 82, red, 1.8)
        txt(210, 64, "方解石(3)", blue, 10)
        txt(210, 88, "出現刻痕(較軟)", red, 9)
        # HCl test badge
        rect(266, 52, 72, 44, teal_l, teal, 1.2, 5)
        txt(302, 68, "滴稀鹽酸", teal, 9.5)
        txt(302, 81, "方解石冒", teal, 9.2)
        txt(302, 92, "CO<tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'>氣泡</tspan>", teal, 9.2)
        # Bottom: Relative hardness ruler + streak
        txt(180, 122, "常見參考硬度比較（由軟到硬，免全背摩氏十級）", ink, 10)
        line(24, 146, 336, 146, ink, 2.0)
        marks = [(34, "指甲", "2.5"), (96, "方解石", "3"), (164, "小刀", "5.5"), (234, "石英", "7"), (314, "金剛石", "10")]
        for mx, nm, val in marks:
            circ(mx, 146, 4, amber if mx >= 234 else blue, ink, 1.1)
            txt(mx, 137, nm, ink, 9.5)
            txt(mx, 161, val, mut, 9)
        rect(14, 172, 332, 36, amber_s, amber, 1.1, 5)
        txt(180, 187, "條痕＝礦物在條痕板上磨出的「粉末顏色」", amber, 10)
        txt(180, 201, "外觀顏色易受雜質影響，條痕顏色比外觀更穩定！", mut, 9.2, 600)

    elif kind == "e01_dip_slope":
        txt(180, 14, "岩層傾斜與坡地安全：順向坡 vs 逆向坡", amber, 12)
        # Left: Dip slope (dangerous)
        rect(8, 22, 168, 184, bg, red, 1.2, 6)
        txt(92, 38, "順向坡（極易山崩）", red, 11)
        # Hill sloping down-left with beds parallel to slope!
        poly([(18, 172), (18, 152), (50, 152), (50, 122), (128, 60), (168, 60), (168, 172)], amber_s, brown, 1.3)
        # Parallel sandstone/shale layers dipping down-left
        line(50, 122, 128, 60, brown, 1.2)
        line(50, 146, 156, 60, rock_d, 1.4)
        line(74, 172, 168, 96, brown, 1.2)
        line(106, 172, 168, 122, rock_d, 1.4)
        # Road & house cut at slope foot
        rect(22, 134, 24, 18, "#ffffff", ink, 1.2, 2)
        poly([(19, 134), (34, 124), (49, 134)], rock, ink, 1.1)
        txt(34, 164, "切斷坡腳", red, 8.8)
        arrow(112, 64, 62, 104, red, 2.4)
        txt(76, 72, "順層滑動", red, 9.8)
        txt(126, 158, "砂岩/頁岩", brown, 8.8)
        txt(92, 194, "岩層傾向＝山坡傾向", red, 9.8)
        # Right: Anti-dip slope (stable)
        rect(184, 22, 168, 184, bg, teal, 1.2, 6)
        txt(268, 38, "逆向坡（相對穩定）", teal, 11)
        poly([(194, 172), (194, 60), (236, 60), (314, 122), (314, 152), (344, 152), (344, 172)], amber_s, brown, 1.3)
        # Beds dipping down-left (opposite to down-right slope!)
        line(236, 60, 194, 96, brown, 1.2)
        line(264, 82, 194, 142, rock_d, 1.4)
        line(292, 105, 212, 172, brown, 1.2)
        line(314, 128, 260, 172, rock_d, 1.4)
        rect(318, 134, 24, 18, "#ffffff", ink, 1.2, 2)
        poly([(315, 134), (330, 124), (345, 134)], rock, ink, 1.1)
        txt(328, 164, "較安全", teal, 8.8)
        txt(245, 158, "岩層內傾支撐", teal, 8.8)
        txt(268, 194, "岩層傾向≠山坡傾向", teal, 9.8)

    # =========================================================================
    # E02: 地球構造、板塊運動與台灣地震地史（8 張）
    # =========================================================================
    elif kind == "e02_earth_layers":
        txt(180, 14, "地球內部構造：成分分層 vs 物理狀態分層", amber, 11.5)
        cx, cy = 180, 198
        # Wedge arcs from center (cx, cy) angles 215° to 325° (upward fan)
        def wedge(r_out, fill, stroke):
            a1, a2 = math.radians(-145), math.radians(-35)
            x1, y1 = cx + r_out * math.cos(a1), cy + r_out * math.sin(a1)
            x2, y2 = cx + r_out * math.cos(a2), cy + r_out * math.sin(a2)
            path(f"M{cx} {cy} L{x1:.1f} {y1:.1f} A{r_out} {r_out} 0 0 1 {x2:.1f} {y2:.1f} Z", stroke, 1.2, fill)
        wedge(168, amber_s, brown)   # crust/lithosphere outer
        wedge(156, brown_l, brown)   # mantle
        wedge(92, red_l, red)        # outer core
        wedge(46, sun_l, sun)        # inner core
        # Highlight lithosphere & asthenosphere on right half!
        a_mid, a_r = math.radians(-90), math.radians(-35)
        def ring_sector(r1, r2, fill, stroke):
            x1o, y1o = cx + r2 * math.cos(a_mid), cy + r2 * math.sin(a_mid)
            x2o, y2o = cx + r2 * math.cos(a_r), cy + r2 * math.sin(a_r)
            x2i, y2i = cx + r1 * math.cos(a_r), cy + r1 * math.sin(a_r)
            x1i, y1i = cx + r1 * math.cos(a_mid), cy + r1 * math.sin(a_mid)
            path(f"M{x1o:.1f} {y1o:.1f} A{r2} {r2} 0 0 1 {x2o:.1f} {y2o:.1f} L{x2i:.1f} {y2i:.1f} A{r1} {r1} 0 0 0 {x1i:.1f} {y1i:.1f} Z", stroke, 1.2, fill)
        ring_sector(146, 168, teal_l, teal)   # lithosphere (~100 km)
        ring_sector(126, 146, red_l, red)     # asthenosphere (~100-250 km)
        line(cx, cy, cx, cy - 172, ink, 1.4, "4 2")
        # Left labels (composition)
        txt(52, 42, "【依成分分層】", blue, 10)
        txt(52, 58, "地殼(氧矽鋁)", brown, 9.5)
        line(88, 56, 114, 52, brown, 1.0)
        txt(52, 92, "地函(氧矽鎂鐵)", brown, 9.5)
        line(92, 90, 122, 92, brown, 1.0)
        txt(52, 134, "外核(液態鐵鎳)", red, 9.5)
        line(92, 132, 136, 144, red, 1.0)
        txt(52, 174, "內核(固態鐵鎳)", sun, 9.5)
        line(92, 172, 160, 176, sun, 1.0)
        # Right labels (mechanical state)
        txt(306, 42, "【依狀態分層】", teal, 10)
        txt(306, 62, "岩石圈(約100km)", teal, 9.5)
        txt(306, 75, "地殼＋上部地函頂", mut, 8.6, 600)
        line(262, 62, 236, 54, teal, 1.1)
        txt(306, 104, "軟流圈(部分熔融)", red, 9.5)
        txt(306, 117, "位於上部地函・具可塑性", mut, 8.5, 600)
        line(260, 104, 240, 86, red, 1.1)
        txt(180, 184, "內核", ink, 9.5)
        txt(180, 138, "外核", ink, 9.5)
        txt(144, 92, "地函", ink, 9.5)

    elif kind == "e02_convection_ridge":
        txt(180, 14, "軟流圈熱對流、中洋脊與海底擴張", amber, 11.5)
        # Asthenosphere background
        rect(14, 72, 332, 126, brown_l, brown, 1.2, 4)
        txt(180, 188, "軟流圈（高溫熱對流驅動板塊移動）", brown, 9.8)
        # Ocean water
        rect(14, 34, 332, 38, blue_s, blue, 1.0, 0)
        # Mid-ocean ridge + diverging plates
        poly([(164, 76), (176, 54), (184, 54), (196, 76)], red_l, red, 1.3)
        # Left oceanic plate subducting at left trench
        poly([(14, 98), (52, 72), (176, 58), (176, 74), (62, 86), (34, 152), (14, 152)], rock, ink, 1.3)
        # Right oceanic plate subducting at right trench
        poly([(346, 98), (308, 72), (184, 58), (184, 74), (298, 86), (326, 152), (346, 152)], rock, ink, 1.3)
        # Continental margins
        poly([(14, 54), (48, 54), (54, 72), (14, 72)], amber_l, brown, 1.2)
        poly([(346, 54), (312, 54), (306, 72), (346, 72)], amber_l, brown, 1.2)
        # Rising magma arrow + plate motion arrows
        arrow(180, 158, 180, 82, red, 2.2)
        arrow(166, 65, 114, 72, ink, 1.7)
        arrow(194, 65, 246, 72, ink, 1.7)
        # Convection loops
        curve_arrow(172, 148, 110, 168, 92, 116, red, 1.5)
        curve_arrow(92, 110, 115, 86, 165, 92, red, 1.5)
        curve_arrow(188, 148, 250, 168, 268, 116, red, 1.5)
        curve_arrow(268, 110, 245, 86, 195, 92, red, 1.5)
        # Labels
        txt(180, 30, "中洋脊（張裂・最年輕）", red, 10)
        txt(52, 46, "海溝(隱沒)", blue, 9.2)
        txt(308, 46, "海溝(隱沒)", blue, 9.2)
        txt(126, 48, "愈遠愈老", ink, 9)
        txt(234, 48, "愈遠愈老", ink, 9)

    elif kind == "e02_plate_boundaries":
        panels = [
            (8, 8, 110, 198, "① 張裂性交界", "←  →", red),
            (125, 8, 110, 198, "② 聚合性交界", "→  ←", blue),
            (242, 8, 110, 198, "③ 錯動性交界", "↑  ↓", teal),
        ]
        for x, y, w, h, t, arrs, col in panels:
            rect(x, y, w, h, bg, col, 1.2, 5)
            txt(x + w / 2, 24, t, col, 10.5)
            txt(x + w / 2, 39, arrs, col, 11.5)
        # 1. Divergent
        rect(14, 72, 42, 24, rock, ink, 1.2, 1)
        rect(70, 72, 42, 24, rock, ink, 1.2, 1)
        poly([(56, 128), (63, 66), (70, 128)], red_l, red, 1.2)
        arrow(63, 122, 63, 76, red, 1.6)
        arrow(50, 62, 22, 62, red, 1.5)
        arrow(76, 62, 104, 62, red, 1.5)
        txt(63, 146, "地形：中洋脊/裂谷", ink, 8.8)
        txt(63, 162, "岩質：玄武岩質", red, 8.8)
        txt(63, 178, "斷層：正斷層", ink, 8.8)
        txt(63, 194, "例：大西洋中洋脊", mut, 8.4, 600)
        # 2. Convergent
        poly([(131, 74), (176, 74), (206, 124), (192, 128), (168, 92), (131, 92)], rock, ink, 1.2)
        poly([(178, 76), (205, 58), (229, 64), (229, 96), (186, 96)], amber_l, brown, 1.2)
        arrow(136, 62, 166, 62, blue, 1.5)
        arrow(224, 52, 194, 52, blue, 1.5)
        txt(180, 146, "地形：海溝/島弧/山脈", ink, 8.8)
        txt(180, 162, "岩質：安山岩質", blue, 8.8)
        txt(180, 178, "斷層：逆斷層", ink, 8.8)
        txt(180, 194, "例：臺灣、喜馬拉雅", mut, 8.4, 600)
        # 3. Transform (top-down shear)
        rect(252, 56, 40, 68, amber_s, ink, 1.2, 2)
        rect(298, 56, 40, 68, rock, ink, 1.2, 2)
        line(295, 50, 295, 130, teal, 2.0, "4 2")
        arrow(272, 114, 272, 66, teal, 1.8)
        arrow(318, 66, 318, 114, teal, 1.8)
        txt(297, 146, "地形：錯動斷層谷", ink, 8.8)
        txt(297, 162, "特徵：少火山多淺震", teal, 8.8)
        txt(297, 178, "斷層：平移斷層", ink, 8.8)
        txt(297, 194, "例：聖安德里斯斷層", mut, 8.4, 600)

    elif kind == "e02_fold_faults":
        boxes = [
            (8, 8, 168, 96, "① 褶皺（深處擠壓 →←）"),
            (184, 8, 168, 96, "② 逆斷層（淺處擠壓 →←）"),
            (8, 112, 168, 96, "③ 正斷層（拉張 ←→）"),
            (184, 112, 168, 96, "④ 平移斷層（水平錯動）"),
        ]
        for x, y, w, h, t in boxes:
            rect(x, y, w, h, bg, rock_d, 1.0, 5)
            txt(x + w / 2, y + 15, t, amber, 9.8)
        # 1. Fold
        for dy, col in [(0, amber_l), (14, rock), (28, amber_s)]:
            path(f"M26 {54+dy} Q58 {32+dy} 90 {54+dy} T154 {54+dy}", ink, 1.5)
        arrow(16, 66, 36, 66, red, 1.6)
        arrow(168, 66, 148, 66, red, 1.6)
        txt(92, 96, "高溫高壓・可塑性佳・不斷裂", mut, 8.5, 600)
        # 2. Reverse fault: fault dips down-right (\), hanging wall is RIGHT block moving UP-LEFT!
        poly([(198, 52), (254, 52), (274, 92), (198, 92)], amber_s, ink, 1.2)  # footwall left
        poly([(256, 38), (336, 38), (336, 82), (276, 82)], amber_l, brown, 1.2)  # hanging wall right pushed up
        line(248, 30, 282, 96, red, 2.0)
        arrow(284, 72, 266, 44, red, 1.6)
        txt(224, 76, "下盤", ink, 9)
        txt(306, 62, "上盤上移", red, 9)
        # 3. Normal fault: fault dips down-right (\), hanging wall is RIGHT block moving DOWN-RIGHT!
        poly([(22, 138), (78, 138), (98, 194), (22, 194)], amber_s, ink, 1.2)
        poly([(84, 156), (160, 156), (160, 194), (102, 194)], blue_l, blue, 1.2)
        line(72, 128, 106, 198, blue, 2.0)
        arrow(86, 140, 102, 168, blue, 1.6)
        txt(48, 170, "下盤", ink, 9)
        txt(130, 178, "上盤下移", blue, 9)
        # 4. Strike-slip fault (3D block view)
        poly([(204, 154), (262, 136), (294, 148), (236, 168)], amber_s, ink, 1.2)
        poly([(244, 172), (302, 152), (338, 164), (280, 186)], teal_l, teal, 1.2)
        line(232, 172, 306, 146, teal, 2.0)
        arrow(226, 156, 256, 145, teal, 1.6)
        arrow(312, 164, 282, 175, teal, 1.6)
        txt(268, 200, "岩層水平相對錯動", mut, 8.6, 600)

    elif kind == "e02_taiwan_plates":
        txt(180, 14, "臺灣板塊碰撞與南北雙向隱沒", amber, 12)
        # Sea backdrop
        rect(14, 22, 332, 184, blue_s, blue, 1.1, 6)
        # Taiwan island silhouette (schematic N-S)
        poly([(164, 52), (186, 62), (194, 96), (184, 142), (170, 174), (156, 164), (144, 124), (146, 82)], green_l, green, 1.5)
        # Longitudinal Valley fault line inside east Taiwan
        line(184, 78, 172, 150, red, 2.2)
        # Central Mountain Range vs Coastal Range
        txt(162, 108, "中央", green, 8.5)
        txt(162, 118, "山脈", green, 8.5)
        txt(218, 126, "海岸山脈", red, 8.8)
        line(198, 123, 184, 118, red, 1.0)
        # Ryukyu Trench (NE): Philippine Sea Plate subducts NORTH under Eurasian!
        path("M194 64 Q248 56 324 58", blue, 2.2)
        for tx in (225, 260, 295):
            poly([(tx-4, 58), (tx+4, 58), (tx, 50)], blue, blue, 0.5)
        arrow(260, 96, 260, 66, red, 2.0)
        txt(272, 42, "北側：琉球海溝", blue, 9.5)
        txt(278, 82, "菲在下（向北隱沒）", red, 9.2)
        # Manila Trench (South): Eurasian Plate subducts EAST under Philippine Sea!
        path("M162 174 Q158 188 158 202", blue, 2.2)
        for ty in (182, 194):
            poly([(160, ty-4), (160, ty+4), (168, ty)], blue, blue, 0.5)
        arrow(108, 186, 154, 186, brown, 2.0)
        txt(78, 174, "南側：馬尼拉海溝", blue, 9.5)
        txt(82, 198, "歐在下（向東隱沒）", brown, 9.2)
        # Plate names & convergence arrow
        txt(68, 72, "歐亞板塊", brown, 11.5)
        txt(68, 87, "（大陸側）", mut, 9)
        txt(278, 152, "菲律賓海板塊", red, 11)
        arrow(254, 138, 206, 118, red, 2.2)
        txt(280, 168, "（向西北推擠）", red, 9)
        txt(116, 146, "花東縱谷", red, 9.5)
        line(142, 144, 175, 132, red, 1.0)

    elif kind == "e02_earthquake":
        txt(180, 14, "震源、震央、震源深度與規模／震度", amber, 11.5)
        # Surface top slab (3D parallelogram)
        poly([(26, 62), (96, 30), (334, 30), (264, 62)], amber_s, brown, 1.2)
        # Front underground cross-section
        poly([(26, 62), (264, 62), (264, 186), (26, 186)], bg, brown, 1.2)
        poly([(264, 62), (334, 30), (334, 154), (264, 186)], rock, brown, 1.1)
        # Tilted fault plane inside front cross-section
        line(110, 62, 192, 186, red, 2.4)
        txt(215, 174, "斷層面", red, 9.5)
        # Hypocenter (focus) on fault plane
        fx, fy = 152, 126
        circ(fx, fy, 7, red, ink, 1.2)
        txt(fx - 26, fy + 4, "震源", red, 10.5)
        # Vertical dashed depth line up to epicenter
        ex, ey = 152, 48
        line(fx, fy - 7, ex, ey + 5, blue, 1.6, "4 2")
        txt(fx + 32, 96, "震源深度", blue, 9.8)
        # Epicenter + concentric intensity ellipses on surface
        ell(ex, ey, 64, 14, "none", amber, 1.1, 'stroke-dasharray="3 2"')
        ell(ex, ey, 36, 8, "none", red, 1.2)
        circ(ex, ey, 4.5, amber, ink, 1.1)
        txt(ex, ey - 20, "震央（正上方地表）", red, 9.6)
        # Two stations
        circ(ex + 30, ey + 2, 3, ink, ink, 1)
        txt(ex + 54, ey + 14, "甲(震度大)", ink, 8.4)
        circ(ex + 96, ey - 4, 3, ink, ink, 1)
        txt(ex + 114, ey - 10, "乙(震度小)", mut, 8.6)
        # Bottom summary strip
        rect(14, 192, 332, 20, amber_s, amber, 1.0, 4)
        txt(180, 205, "一次地震只有 1 個規模（能量）；震度隨距離與地質而異（0～7 級）", ink, 9.2)

    elif kind == "e02_strata_order":
        txt(180, 14, "疊置定律與截切定律：事件先後判讀", amber, 11.5)
        # Cross-section box
        rect(18, 28, 210, 162, bg, ink, 1.3, 2)
        # Bottom 3 layers cut by magma dike (4) and fault (5)
        # Left of fault (x: 18..126), Right of fault shifted UP by 16px (x: 126..228)
        # Layer 1 (oldest, bottom limestone)
        poly([(18, 190), (18, 154), (118, 154), (106, 190)], blue_s, ink, 1.0)
        poly([(106, 190), (124, 138), (228, 138), (228, 190)], blue_s, ink, 1.0)
        # Layer 2 (shale)
        poly([(18, 154), (18, 116), (130, 116), (118, 154)], rock, ink, 1.0)
        poly([(124, 138), (136, 100), (228, 100), (228, 138)], rock, ink, 1.0)
        # Layer 3 (sandstone)
        poly([(18, 116), (18, 76), (144, 76), (130, 116)], amber_s, ink, 1.0)
        poly([(136, 100), (150, 60), (228, 60), (228, 100)], amber_s, ink, 1.0)
        # Magma dike (4) cutting 1,2,3 and ALSO offset by fault (5)!
        poly([(62, 190), (74, 190), (104, 126), (92, 126)], red_l, red, 1.2)
        poly([(114, 112), (126, 112), (146, 62), (134, 62)], red_l, red, 1.2)
        # Fault line (5) cutting dike and 1,2,3
        line(158, 42, 100, 190, red, 2.4)
        # Top unconformity erosion wavy line + youngest gravel layer (6)
        path("M18 52 Q52 46 86 52 T154 52 T228 52 L228 28 L18 28 Z", brown, 1.3, amber_l)
        txt(52, 175, "① 石灰岩", blue, 9.2)
        txt(52, 138, "② 頁岩", ink, 9.2)
        txt(52, 98, "③ 砂岩", brown, 9.2)
        txt(82, 162, "④岩脈", red, 8.8)
        txt(166, 76, "⑤斷層", red, 9)
        txt(122, 43, "⑥ 侵蝕後再沉積（最新）", brown, 9.2)
        # Right step guide
        rect(236, 28, 114, 162, amber_s, amber, 1.1, 5)
        txt(293, 45, "由老到新順序", amber, 10)
        steps = ["① 石灰岩(最底)", "② 頁岩沉積", "③ 砂岩沉積", "④ 岩脈侵入切穿", "⑤ 斷層切斷岩脈", "⑥ 侵蝕＋最上層"]
        for idx, st in enumerate(steps):
            txt(244, 68 + idx * 20, st, ink, 9.2, 700, "start")
        txt(180, 206, "口訣：被切斷的比較老，切別人的比較新！", red, 9.8)

    elif kind == "e02_geo_timeline":
        txt(180, 14, "地質年代簡表與代表性標準化石", amber, 12)
        eras = [
            (24, 38, "新生代（0.66 億年前～今）", "哺乳類、被子植物、人類", amber_l, amber),
            (66, 42, "中生代（2.5～0.66 億年前）", "恐龍（大型爬蟲類）、菊石、裸子植物", teal_l, teal),
            (112, 48, "古生代（5.4～2.5 億年前）", "三葉蟲（海洋）、魚類、兩生類、蕨類", blue_l, blue),
            (164, 38, "前寒武紀（46～5.4 億年前）", "原始單細胞生物、藍綠菌（化石稀少）", rock, rock_d),
        ]
        for y, h, title_e, bio_e, fill, col in eras:
            rect(18, y, 160, h, fill, col, 1.2, 4)
            rect(178, y, 166, h, bg, col, 1.2, 4)
            txt(98, y + h / 2 + 4, title_e, col, 9.4)
            txt(261, y + h / 2 + 4, bio_e, ink, 9.4)
        arrow(10, 198, 10, 28, ink, 1.6)
        txt(180, 211, "標準化石條件：生存年代短、地理分布廣、數量多、特徵明顯", mut, 9, 600)

    # =========================================================================
    # E03: 宇宙尺度、日月地運動與潮汐月相（11 張）
    # =========================================================================
    elif kind == "e03_universe_scale":
        txt(180, 14, "宇宙階層由大到小與天文距離單位", amber, 12)
        # Nested concentric rounded boxes (left-aligned hierarchy)
        levels = [
            (14, 24, 332, 134, bg, ink, "宇宙（含數千億個星系）"),
            (26, 44, 308, 108, blue_s, blue, "星系｜例：銀河系（直徑約 10 萬光年，含千億恆星）"),
            (38, 66, 284, 80, amber_s, amber, "恆星系統｜例：太陽系（日地平均距離＝1 AU）"),
            (52, 88, 256, 52, teal_l, teal, "行星｜繞恆星公轉（例：地球、木星）"),
            (70, 110, 220, 24, "#ffffff", brown, "衛星｜繞行星公轉（例：月球）"),
        ]
        for x, y, w, h, fl, col, lbl in levels:
            rect(x, y, w, h, fl, col, 1.2, 6)
            txt(x + w / 2, y + 15, lbl, col, 9.5)
        # Bottom unit box
        rect(14, 166, 162, 42, amber_s, amber, 1.1, 5)
        txt(95, 182, "天文單位（AU）", amber, 10)
        txt(95, 198, "日地均距 ≈ 1.5 億 km（太陽系）", ink, 8.8)
        rect(184, 166, 162, 42, blue_s, blue, 1.1, 5)
        txt(265, 182, "光年（ly）＝距離單位！", blue, 10)
        txt(265, 198, "光走 1 年 ≈ 9.46 兆 km（星際）", ink, 8.8)

    elif kind == "e03_solar_system":
        txt(180, 14, "太陽系八大行星與小天體（由內到外）", amber, 11.5)
        rect(10, 22, 340, 126, bg, ink, 1.1, 6)
        # Sun arc on left
        path("M10 38 A48 48 0 0 1 10 132 Z", sun, 1.5, sun_l)
        txt(26, 88, "太陽", sun, 9.5)
        # 8 planets: (x, r, name, is_rock)
        planets = [
            (62, 4, "水", True), (82, 6, "金", True), (104, 6.5, "地", True), (125, 5, "火", True),
            (196, 17, "木", False), (242, 13, "土", False), (284, 9.5, "天", False), (322, 9.5, "海", False)
        ]
        # Asteroid belt between Mars and Jupiter
        for ay in range(38, 136, 11):
            circ(154 + (ay % 7) - 3, ay, 1.8, rock_d, ink, 0.5)
        txt(154, 34, "小行星帶", mut, 8.5)
        for px, pr, nm, rocky in planets:
            circ(px, 85, pr, amber_l if rocky else blue_l, brown if rocky else blue, 1.2)
            if nm == "土":
                ell(px, 85, 22, 5, "none", amber, 1.4)
            txt(px, 85 + pr + 13, nm, ink, 9.5)
        # Brackets for Terrestrial vs Jovian
        line(54, 126, 132, 126, brown, 1.4)
        txt(93, 140, "類地：岩石・密大體小", brown, 9)
        line(178, 126, 336, 126, blue, 1.4)
        txt(257, 140, "類木：氣體冰・密小體大有環", blue, 9)
        # Bottom inset: Comet tail always points away from Sun
        rect(10, 155, 340, 52, amber_s, amber, 1.1, 5)
        circ(46, 181, 12, sun_l, sun, 1.4)
        txt(46, 185, "日", sun, 10)
        for cx, cy in [(112, 168), (146, 186), (112, 198)]:
            ang = math.atan2(cy - 181, cx - 46)
            tx, ty = cx + 32 * math.cos(ang), cy + 32 * math.sin(ang)
            line(cx, cy, tx, ty, blue, 3.0, "3 2")
            circ(cx, cy, 4, blue_l, blue, 1.1)
        txt(258, 174, "彗星：冰塊＋塵埃構成", ink, 9.8)
        txt(258, 190, "受太陽風吹拂，彗尾永遠背向太陽！", red, 9.4)

    elif kind == "e03_seasons_orbit":
        txt(180, 14, "地球公轉與四季成因（北極上空逆時針俯視）", amber, 11)
        # Orbit ellipse
        ell(180, 112, 124, 62, "none", blue, 1.4, 'stroke-dasharray="5 3"')
        # Counterclockwise arrows on orbit
        arrow(120, 62, 106, 67, blue, 1.6)
        arrow(110, 158, 126, 164, blue, 1.6)
        arrow(244, 160, 258, 153, blue, 1.6)
        arrow(252, 66, 236, 60, blue, 1.6)
        # Sun at center
        circ(180, 112, 16, sun_l, sun, 1.6)
        txt(180, 116, "太陽", sun, 10)
        # 4 Earth positions with consistent 23.5° right-tilted axis (/)
        # Left = Summer Solstice (6/22), Bottom = Autumn Equinox (9/23), Right = Winter Solstice (12/22), Top = Spring Equinox (3/21)
        earths = [
            (56, 112, "夏至 6/22", "直射北回歸線", True, "left"),
            (180, 174, "秋分 9/23", "直射赤道(12h)", False, "bot"),
            (304, 112, "冬至 12/22", "直射南回歸線", True, "right"),
            (180, 50, "春分 3/21", "直射赤道(12h)", False, "top"),
        ]
        for ex, ey, t1, t2, show_shade, pos in earths:
            circ(ex, ey, 14, blue_l, ink, 1.2)
            # Night half away from Sun
            if pos == "left":
                path(f"M{ex} {ey-14} A14 14 0 0 0 {ex} {ey+14} Z", ink, 0.8, rock_d)
            elif pos == "right":
                path(f"M{ex} {ey-14} A14 14 0 0 1 {ex} {ey+14} Z", ink, 0.8, rock_d)
            # Tilted axis 23.5 deg toward top-right (dx=+7, dy=-17)
            line(ex - 7, ey + 17, ex + 7, ey - 17, red, 1.6)
            txt(ex + 11, ey - 15, "N", red, 8.5)
            if pos == "left":
                txt(52, 82, t1, red, 9.8)
                txt(52, 142, t2, ink, 8.8)
                arrow(160, 112, 76, 112, sun, 1.6)
            elif pos == "right":
                txt(308, 82, t1, blue, 9.8)
                txt(308, 142, t2, ink, 8.8)
                arrow(200, 112, 284, 112, sun, 1.6)
            elif pos == "top":
                txt(238, 36, t1, teal, 9.5)
                txt(238, 48, t2, mut, 8.5)
            else:
                txt(242, 194, t1, teal, 9.5)
                txt(242, 206, t2, mut, 8.5)
        txt(180, 143, "自轉軸傾 23.5°（恆指北極星）", mut, 8.8, 600)

    elif kind == "e03_direct_oblique":
        # Left: Latitude migration of subsolar point across seasons
        rect(8, 8, 206, 198, bg, rock_d, 1.0, 5)
        txt(111, 23, "太陽直射緯度的年度變化", amber, 10.5)
        # 3 latitude lines
        line(24, 58, 204, 58, red, 1.1, "3 2")
        line(24, 106, 204, 106, ink, 1.3)
        line(24, 154, 204, 154, blue, 1.1, "3 2")
        txt(184, 52, "北回歸線 23.5°N", red, 8.2)
        txt(190, 100, "赤道 0°", ink, 8.4)
        txt(184, 166, "南回歸線 23.5°S", blue, 8.2)
        # Taiwan marker at 23.5N
        ell(142, 58, 4, 9, green_l, green, 1.2)
        txt(142, 43, "臺灣", green, 8.8)
        # Sine wave curve: Spring(36,106) -> Summer(74,58) -> Autumn(112,106) -> Winter(150,154) -> Spring(188,106)
        pts = []
        for i in range(41):
            t = i / 40.0
            x = 34 + t * 152
            y = 106 - 48 * math.sin(t * 2 * math.pi)
            pts.append(f"{x:.1f} {y:.1f}")
        path("M" + " L".join(pts), sun, 2.2)
        for sx, sy, lbl in [(34, 106, "春分"), (72, 58, "夏至"), (110, 106, "秋分"), (148, 154, "冬至")]:
            circ(sx, sy, 3.8, sun, ink, 1.0)
            txt(sx, 184, lbl, ink, 9)
        txt(111, 198, "南北回歸線之間：一年直射 2 次", mut, 8.5, 600)
        # Right: Direct vs Oblique sunlight energy
        rect(222, 8, 130, 198, bg, rock_d, 1.0, 5)
        txt(287, 23, "直射 vs 斜射能量", amber, 10.5)
        # Direct (top)
        poly([(268, 36), (306, 36), (306, 86), (268, 86)], sun_l, sun, 1.1)
        line(242, 86, 334, 86, brown, 2.2)
        arrow(287, 40, 287, 82, sun, 1.6)
        txt(287, 100, "直射：面積小・能量集中", red, 8.8)
        # Oblique (bottom)
        poly([(292, 118), (330, 118), (288, 174), (234, 174)], sun_l, sun, 1.1)
        line(230, 174, 342, 174, brown, 2.2)
        arrow(310, 122, 268, 170, sun, 1.6)
        txt(287, 188, "斜射：面積大・能量分散", blue, 8.8)
        txt(287, 200, "→ 冬季氣溫較低", mut, 8.4, 600)

    elif kind == "e03_sunpath_taiwan":
        txt(180, 14, "臺灣（北回歸線 23.5°N）四季太陽視運動軌跡", amber, 11)
        cx, cy = 180, 152
        rx, ry = 128, 32
        # Horizon ellipse
        ell(cx, cy, rx, ry, amber_s, ink, 1.4)
        # Celestial dome semicircle
        path(f"M{cx-rx} {cy} A{rx} {rx*0.86:.1f} 0 0 1 {cx+rx} {cy}", rock_d, 1.2, "none", 'stroke-dasharray="4 3"')
        # Compass labels (N on right, S on left, E front-bottom, W back-top)
        line(cx - rx, cy, cx + rx, cy, mut, 0.9, "3 2")
        line(cx, cy - ry, cx, cy + ry, mut, 0.9, "3 2")
        txt(cx - rx - 12, cy + 4, "南", ink, 11)
        txt(cx + rx + 12, cy + 4, "北", ink, 11)
        txt(cx, cy + ry + 13, "東（日出側）", ink, 9.5)
        txt(cx - 10, cy - ry - 6, "西", mut, 9.2)
        # Observer + zenith line
        circ(cx, cy, 3.5, ink, ink, 1)
        line(cx, cy, cx, cy - 106, mut, 1.0, "3 3")
        txt(cx, cy - 117, "天頂(90°)", red, 9.2)
        # 3 sun arcs:
        # Summer solstice: rises NE (front-right), transits Zenith (cx, cy-106), sets NW
        path(f"M{cx+44} {cy+29} Q{cx+28} {cy-106} {cx} {cy-106} Q{cx-20} {cy-106} {cx+44} {cy-29}", red, 2.2)
        circ(cx, cy - 106, 4.5, sun_l, red, 1.4)
        txt(cx + 56, cy - 92, "夏至（直射天頂）", red, 9.5)
        # Equinox: rises due E (cx, cy+ry), transits 66.5°S (cx-38, cy-96), sets due W
        path(f"M{cx} {cy+ry} Q{cx-44} {cy-98} {cx-38} {cy-96} Q{cx-40} {cy-96} {cx} {cy-ry}", amber, 2.0)
        circ(cx - 38, cy - 96, 4.5, sun_l, amber, 1.3)
        txt(cx - 88, cy - 92, "春/秋分(偏南)", amber, 9.2)
        # Winter solstice: rises SE (cx-46, cy+29), transits 43°S (cx-76, cy-68), sets SW
        path(f"M{cx-46} {cy+29} Q{cx-88} {cy-72} {cx-76} {cy-68} Q{cx-80} {cy-68} {cx-46} {cy-29}", blue, 2.0)
        circ(cx - 76, cy - 68, 4.5, blue_l, blue, 1.3)
        txt(cx - 120, cy - 52, "冬至(最偏南)", blue, 9.2)
        # Bottom key
        txt(180, 208, "正午竿影方向：夏至幾乎無影｜其餘季節太陽偏南→竿影偏北（冬至最長）", mut, 8.8, 600)

    elif kind == "e03_sunpath_latitudes":
        # 3 side-by-side mini domes: Equator, Tropic of Capricorn, North Pole
        panels = [
            (6, "① 赤道（0°）", "全年晝夜各 12h"),
            (124, "② 南回歸線（23.5°S）", "12/22 夏至直射天頂"),
            (242, "③ 北極點（90°N）", "夏半年永晝・冬永夜"),
        ]
        for x0, title_p, foot_p in panels:
            rect(x0, 8, 112, 198, bg, rock_d, 1.0, 5)
            txt(x0 + 56, 24, title_p, amber, 9.8)
            cx, cy, r = x0 + 56, 134, 42
            ell(cx, cy, r, 12, amber_s, ink, 1.2)
            path(f"M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}", rock_d, 1.0, "none", 'stroke-dasharray="3 2"')
            txt(cx - r - 6, cy + 3, "南", mut, 8.2)
            txt(cx + r + 6, cy + 3, "北", mut, 8.2)
            txt(cx, 194, foot_p, ink, 8.6)
        # 1. Equator: vertical arcs symmetric N/S of zenith
        cx, cy = 62, 134
        path(f"M{cx} {cy+12} Q{cx} {cy-42} {cx} {cy-42} Q{cx} {cy-42} {cx} {cy-12}", amber, 1.9)
        path(f"M{cx+16} {cy+11} Q{cx+22} {cy-38} {cx+16} {cy-11}", red, 1.8)
        path(f"M{cx-16} {cy+11} Q{cx-22} {cy-38} {cx-16} {cy-11}", blue, 1.8)
        txt(cx, 78, "春秋分直射", amber, 8.5)
        txt(cx + 26, 98, "6月", red, 8)
        txt(cx - 26, 98, "12月", blue, 8)
        txt(cx, 174, "正午半年偏北、半年偏南", mut, 8.2, 600)
        # 2. Tropic of Capricorn (mirror of Taiwan: arcs lean NORTH!)
        cx, cy = 180, 134
        path(f"M{cx-16} {cy+11} Q{cx} {cy-42} {cx-16} {cy-11}", red, 2.0)  # Dec 22 zenith
        path(f"M{cx} {cy+12} Q{cx+18} {cy-36} {cx} {cy-12}", amber, 1.8)
        path(f"M{cx+16} {cy+11} Q{cx+34} {cy-24} {cx+16} {cy-11}", blue, 1.8)
        txt(cx - 10, 82, "12/22直射", red, 8.4)
        txt(cx + 24, 102, "6/22偏北", blue, 8.2)
        txt(cx, 174, "正午太陽恆偏北・影偏南", mut, 8.2, 600)
        # 3. North Pole: horizontal parallel rings!
        cx, cy = 298, 134
        ell(cx, cy - 20, 36, 9, "none", red, 2.0)
        ell(cx, cy, 42, 12, "none", amber, 1.7)
        ell(cx, cy + 16, 36, 9, "none", blue, 1.5, 'stroke-dasharray="3 2"')
        txt(cx, 98, "夏至(永晝)", red, 8.5)
        txt(cx, 166, "冬至(地平下永夜)", blue, 8.2)
        txt(cx, 178, "太陽繞地平線平行轉", mut, 8.2, 600)

    elif kind == "e03_moon_phases":
        txt(180, 14, "月相成因與朔、望、上弦、下弦（北極俯視）", amber, 11)
        cx, cy = 148, 112
        # Moon orbit
        circ(cx, cy, 62, "none", blue, 1.3, 'stroke-dasharray="4 3"')
        arrow(cx - 46, cy - 42, cx - 54, cy - 30, blue, 1.5)
        # Earth at center (right half lit by sunlight from RIGHT!)
        circ(cx, cy, 20, blue_l, ink, 1.3)
        path(f"M{cx} {cy-20} A20 20 0 0 0 {cx} {cy+20} Z", ink, 0.8, rock_d)
        txt(cx, cy + 4, "北極", "#ffffff" if not stu else ink, 9)
        # Sunlight arrows from right
        for sy in (78, 112, 146):
            arrow(342, sy, 294, sy, sun, 2.0)
        txt(318, 66, "太陽光", sun, 10.5)
        # 4 Moons: ALWAYS lit on RIGHT half facing Sun!
        moons = [
            (cx + 62, cy, "初一 新月(朔)", "全暗不可見", 248, 112),
            (cx, cy - 62, "初七八 上弦月", "亮西側(右半)", 148, 30),
            (cx - 62, cy, "十五 滿月(望)", "全圓最亮", 46, 112),
            (cx, cy + 62, "廿二三 下弦月", "亮東側(左半)", 148, 196),
        ]
        for mx, my, t1, t2, lx, ly in moons:
            circ(mx, my, 12, sun_l, ink, 1.2)
            path(f"M{mx} {my-12} A12 12 0 0 0 {mx} {my+12} Z", ink, 0.8, ink)
        # Clean labels + Earth-observer appearance mini-icons
        txt(254, 96, "初一 新月(朔)", ink, 9.2)
        txt(254, 130, "全暗", mut, 8.6)
        txt(148, 33, "初七八 上弦月（亮西/右半）", red, 9.4)
        txt(44, 96, "十五 滿月(望)", amber, 9.2)
        txt(44, 130, "整晚可見", mut, 8.6)
        txt(148, 195, "廿二三 下弦月（亮東/左半）", blue, 9.4)
        # Ground-view mini icons at corners
        # Upper right: First quarter icon (right lit)
        circ(286, 36, 9, ink, ink, 1.0)
        path("M286 27 A9 9 0 0 1 286 45 Z", ink, 0.8, sun_l)
        txt(322, 40, "上弦見貌", red, 8.8)
        # Lower right: Last quarter icon (left lit)
        circ(286, 186, 9, ink, ink, 1.0)
        path("M286 177 A9 9 0 0 0 286 195 Z", ink, 0.8, sun_l)
        txt(322, 190, "下弦見貌", blue, 8.8)

    elif kind == "e03_moon_clock":
        txt(180, 14, "月相出沒時刻速查盤（地球逆時針自轉）", amber, 11.5)
        cx, cy = 148, 112
        # Sunlight from right
        for sy in (84, 112, 140):
            arrow(342, sy, 302, sy, sun, 1.8)
        txt(322, 72, "太陽光", sun, 10)
        # Earth circle + counterclockwise arrow
        circ(cx, cy, 42, blue_s, ink, 1.4)
        path(f"M{cx} {cy-42} A42 42 0 0 0 {cx} {cy+42} Z", ink, 0.8, rock)
        curve_arrow(cx + 12, cy - 12, cx, cy - 22, cx - 14, cy - 8, red, 1.6)
        txt(cx, cy + 5, "北極", ink, 9.5)
        # 4 observer times on Earth rim
        times = [
            (cx + 42, cy, "12:00", "正午", +18, 4),
            (cx, cy - 42, "18:00", "黃昏", 0, -10),
            (cx - 42, cy, "00:00", "午夜", -22, 4),
            (cx, cy + 42, "06:00", "清晨", 0, 14),
        ]
        for tx, ty, hr, nm, dx, dy in times:
            circ(tx, ty, 3.5, red, ink, 1.0)
            txt(tx + dx, ty + dy, hr, red, 8.8)
        # Outer moon positions
        mpos = [
            (cx + 82, cy, "新月", "6升18落"),
            (cx, cy - 78, "上弦", "12升0落"),
            (cx - 82, cy, "滿月", "18升6落"),
            (cx, cy + 78, "下弦", "0升12落"),
        ]
        for mx, my, nm, rs in mpos:
            circ(mx, my, 9, sun_l, ink, 1.1)
            path(f"M{mx} {my-9} A9 9 0 0 0 {mx} {my+9} Z", ink, 0.7, ink)
            if mx > cx:
                txt(mx + 28, my - 4, nm, ink, 9)
                txt(mx + 28, my + 8, rs, mut, 8)
            elif mx < cx:
                txt(mx - 28, my - 4, nm, ink, 9)
                txt(mx - 28, my + 8, rs, mut, 8)
            elif my < cy:
                txt(mx + 46, my + 3, f"{nm}({rs})", red, 8.8)
            else:
                txt(mx + 46, my + 3, f"{nm}({rs})", blue, 8.8)
        txt(180, 208, "判讀法：站該時刻點，頭頂＝中天、順轉方向＝東、逆轉方向＝西", mut, 8.6, 600)

    elif kind == "e03_tides_spring_neap":
        # Top: Spring tide; Bottom: Neap tide
        rect(8, 8, 344, 95, bg, red, 1.1, 5)
        txt(106, 24, "大潮（農曆初一、十五）潮差最大", red, 10.5)
        # Tidal bulge elongated horizontally
        ell(136, 62, 46, 22, blue_l, blue, 1.3)
        circ(136, 62, 16, green_l, ink, 1.2)
        txt(136, 66, "地", ink, 9.5)
        # Full moon left, New moon right, Sun far right
        circ(56, 62, 8, sun_l, ink, 1.1)
        txt(56, 82, "滿月(十五)", ink, 8.8)
        circ(216, 62, 8, rock_d, ink, 1.1)
        txt(216, 82, "新月(初一)", ink, 8.8)
        circ(304, 62, 22, sun_l, sun, 1.5)
        txt(304, 66, "太陽", sun, 10.5)
        line(64, 62, 90, 62, red, 1.3, "3 2")
        line(182, 62, 208, 62, red, 1.3, "3 2")
        line(224, 62, 282, 62, red, 1.3, "3 2")
        txt(136, 96, "日、地、月成一直線 → 引潮力疊加", red, 9.2)

        rect(8, 110, 344, 98, bg, blue, 1.1, 5)
        txt(16, 124, "小潮（初七八、廿二三）潮差最小", blue, 9.8, 700, "start")
        ell(136, 168, 22, 24, blue_l, blue, 1.3)
        circ(136, 168, 14, green_l, ink, 1.2)
        txt(136, 172, "地", ink, 9.5)
        # First & last quarter above & below
        circ(136, 134, 6.5, sun_l, ink, 1.1)
        txt(178, 138, "上弦(初七八)", ink, 8.5)
        circ(136, 200, 6.5, sun_l, ink, 1.1)
        txt(178, 202, "下弦(廿二三)", ink, 8.5)
        circ(304, 168, 22, sun_l, sun, 1.5)
        txt(304, 172, "太陽", sun, 10.5)
        line(158, 168, 282, 168, blue, 1.3, "3 2")
        txt(222, 160, "夾角 90° 部分抵消", blue, 9.0)

    elif kind == "e03_tides_delay":
        txt(180, 14, "潮汐週期與每日延遲 25 分／50 分成因", amber, 11.5)
        # Top: Day 1 vs Day 2 geometry
        rect(10, 22, 164, 92, bg, rock_d, 1.0, 5)
        txt(92, 36, "第 1 天（滿潮時刻）", ink, 9.5)
        circ(66, 74, 22, blue_l, ink, 1.3)
        poly([(88, 74), (98, 70), (98, 78)], red, red, 0.8)  # flag
        line(66, 74, 148, 74, mut, 1.1, "3 2")
        circ(148, 74, 9, sun_l, ink, 1.1)
        txt(66, 78, "地", ink, 9.5)
        txt(148, 94, "月球", ink, 8.8)

        rect(182, 22, 168, 92, bg, red, 1.1, 5)
        txt(266, 36, "第 2 天（24 小時後）", red, 9.5)
        circ(234, 74, 22, blue_l, ink, 1.3)
        line(234, 74, 332, 74, mut, 1.0, "3 2")
        line(234, 74, 326, 48, red, 1.2, "3 2")
        circ(326, 48, 9, sun_l, ink, 1.1)
        poly([(255, 68), (264, 62), (266, 70)], red, red, 0.8)
        curve_arrow(278, 74, 282, 65, 276, 61, red, 1.5)
        txt(308, 92, "多轉約 50 分", red, 9.2)
        txt(234, 78, "地", ink, 9.5)

        # Bottom: Tidal curve over 25 hours
        rect(10, 120, 340, 88, bg, blue, 1.0, 5)
        line(28, 194, 336, 194, ink, 1.2)
        line(28, 194, 28, 130, ink, 1.2)
        pts = []
        for i in range(61):
            t = i / 60.0  # 0 to 25h
            x = 34 + t * 292
            y = 162 - 22 * math.cos(t * 2 * math.pi * (25.0 / 12.42))
            pts.append(f"{x:.1f} {y:.1f}")
        path("M" + " L".join(pts), blue, 2.0)
        # Mark highs and lows
        txt(44, 136, "滿潮1", red, 8.6)
        txt(110, 191, "乾潮1", teal, 8.6)
        txt(180, 136, "滿潮2", red, 8.6)
        txt(250, 191, "乾潮2", teal, 8.6)
        txt(322, 136, "隔日滿潮", red, 8.6)
        arrow(52, 146, 168, 146, red, 1.3)
        txt(110, 158, "間隔 12 時 25 分", red, 8.8)
        txt(256, 158, "滿→乾 ≈ 6 時 12.5 分", teal, 8.8)

    elif kind == "e03_eclipses":
        # Top: Solar Eclipse (Total vs Annular)
        rect(8, 6, 344, 98, bg, amber, 1.1, 5)
        txt(180, 21, "日食（農曆初一｜日—月—地）：日全食 vs 日環食", amber, 10.2)
        circ(36, 62, 22, sun_l, sun, 1.5)
        txt(36, 66, "太陽", sun, 9.5)
        circ(146, 62, 8, rock_d, ink, 1.2)
        txt(146, 84, "月球", ink, 8.8)
        # Umbra cone from Sun tangent to Moon meeting near x=228
        poly([(36, 40), (146, 54), (228, 62), (146, 70), (36, 84)], amber_s, mut, 0.8, 'opacity="0.5"')
        poly([(146, 54), (228, 62), (146, 70)], rock_d, ink, 0.8)  # umbra
        # Near Earth position (total) & Far Earth position (annular)
        circ(218, 62, 12, blue_l, blue, 1.2)
        txt(218, 86, "月較近→日全食", red, 8.8)
        circ(282, 62, 12, blue_l, blue, 1.2, 'stroke-dasharray="3 2"')
        line(146, 54, 282, 68, mut, 0.9, "3 2")
        line(146, 70, 282, 56, mut, 0.9, "3 2")
        txt(296, 86, "月較遠→日環食", blue, 8.8)
        txt(180, 99, "因白道面與黃道面夾 5°，並非每月皆發生日月食", mut, 8.4, 600)

        # Bottom: Total Lunar Eclipse & Blood Moon
        rect(8, 110, 344, 98, bg, red, 1.1, 5)
        txt(180, 125, "月全食與血月（農曆十五｜日—地—月）", red, 10.2)
        circ(36, 166, 20, sun_l, sun, 1.5)
        txt(36, 170, "太陽", sun, 9.5)
        # Earth with atmosphere ring
        circ(162, 166, 20, blue_s, blue, 1.1, 'stroke-dasharray="3 2"')
        circ(162, 166, 14, blue_l, ink, 1.2)
        txt(162, 170, "地", ink, 9.5)
        # Earth umbra shadow cone
        poly([(162, 152), (318, 158), (318, 174), (162, 180)], rock, mut, 0.9)
        # Refracted red rays bending through atmosphere onto Moon
        line(56, 148, 162, 148, red, 1.4)
        line(162, 148, 276, 166, red, 1.5)
        line(56, 184, 162, 184, red, 1.4)
        line(162, 184, 276, 166, red, 1.5)
        circ(282, 166, 9, red_l, red, 1.4)
        txt(282, 189, "血月(本影內)", red, 9)
        txt(222, 143, "大氣散射藍光、折射紅光", red, 8.8)

    # =========================================================================
    # E04: 大氣層、天氣系統與全球氣候變遷（8 張）
    # =========================================================================
    elif kind == "e04_atmosphere_layers":
        txt(180, 14, "大氣垂直分層（依氣溫隨高度變化劃分）", amber, 11.5)
        # Left chart: Height (0-100km) vs Temp (-90 to +30C)
        x0, y0, w, h = 44, 26, 198, 162
        # Shaded bands
        bands = [
            (26, 40, bg, "增溫層（極光）", amber),
            (66, 40, blue_s, "中氣層（流星）", blue),
            (106, 52, teal_l, "平流層（臭氧層・客機）", teal),
            (158, 30, amber_s, "對流層（雲雨天氣）", brown),
        ]
        for by, bh, bfl, blbl, bcol in bands:
            rect(x0, by, w, bh, bfl, rock_d, 0.7, 0)
            txt(x0 + w - 4, by + bh / 2 + 3, blbl, bcol, 8.4, 700, "end")
        # Axes
        arrow(x0, y0 + h, x0 + w + 8, y0 + h, ink, 1.4)
        arrow(x0, y0 + h, x0, y0 - 4, ink, 1.4)
        txt(22, 34, "高度", ink, 8.8)
        txt(22, 46, "(km)", mut, 8.2)
        for km, py in [(0, 188), (12, 158), (50, 106), (80, 66)]:
            txt(36, py + 3, str(km), mut, 8.4, 600, "end")
        txt(x0 + w / 2, 206, "氣溫（°C）低 ← → 高", ink, 9.2)
        # Temperature zigzag curve: (0km,+15C)->(12km,-55C)->(50km,0C)->(80km,-90C)->(100km,+20C)
        path("M164 188 L88 158 L142 106 L62 66 L154 28", red, 2.4)
        # Right inset: Dry air composition
        rect(252, 26, 98, 162, bg, rock_d, 1.0, 5)
        txt(301, 43, "乾燥空氣組成", blue, 9.8)
        rect(266, 54, 70, 72, blue_l, blue, 1.1, 2)
        txt(301, 93, "N<tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'> 78%</tspan>", blue, 10)
        rect(266, 126, 70, 24, teal_l, teal, 1.1, 2)
        txt(301, 142, "O<tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'> 21%</tspan>", teal, 9.5)
        rect(266, 150, 70, 14, amber_l, amber, 1.0, 2)
        txt(301, 160, "Ar 等 1%", amber, 8.4)
        txt(301, 179, "氣壓隨高度單調遞減", red, 8.2)

    elif kind == "e04_humidity_cloud":
        # Left: Saturation water vapor curve
        rect(8, 8, 188, 198, bg, rock_d, 1.0, 5)
        txt(102, 23, "飽和水氣量曲線與凝結", amber, 10.2)
        arrow(32, 176, 184, 176, ink, 1.3)
        arrow(32, 176, 32, 34, ink, 1.3)
        txt(172, 190, "溫度(°C)", ink, 8.8)
        txt(56, 42, "水氣含量", ink, 8.8)
        # Exponential curve
        path("M36 168 Q112 162 168 48", blue, 2.2)
        txt(154, 44, "飽和線", blue, 8.8)
        txt(144, 55, "(100%)", blue, 8.2)
        # Point A (unsaturated) -> cool left to B -> cool further to C (condensation!)
        ax, ay = 148, 118
        bx, by = 114, 118
        cx, cy = 84, 148
        circ(ax, ay, 3.8, red, ink, 1.0)
        txt(ax + 10, ay + 4, "A", red, 9.5)
        arrow(ax - 4, ay, bx + 4, by, teal, 1.6)
        txt(131, 112, "降溫", teal, 8.5)
        circ(bx, by, 3.8, blue, ink, 1.0)
        txt(bx - 8, by - 6, "達飽和", blue, 8.5)
        # Drop down showing condensed water
        line(bx, by, cx, by, mut, 1.0, "3 2")
        arrow(cx, by + 2, cx, cy - 3, red, 1.8)
        txt(62, 134, "析出成雲雨", red, 8.5)
        txt(102, 200, "溫度愈高，飽和水氣量愈大", mut, 8.5, 600)

        # Right: Rising air parcel forms cloud
        rect(202, 8, 150, 198, bg, blue, 1.0, 5)
        txt(277, 23, "空氣上升成雲四步驟", blue, 10.2)
        # Cloud at top
        path("M238 66 C226 66 224 52 238 50 C244 38 268 38 274 48 C288 44 300 56 292 66 Z", blue, 1.4, blue_l)
        txt(264, 59, "凝結成雲", blue, 9.2)
        # Rising expanding parcels
        circ(254, 168, 11, amber_l, amber, 1.2)
        txt(254, 171, "暖", amber, 8.8)
        arrow(254, 155, 254, 128, red, 1.7)
        circ(254, 112, 15, blue_s, blue, 1.2)
        txt(254, 115, "膨脹", blue, 8.8)
        arrow(254, 95, 254, 70, blue, 1.7)
        txt(312, 168, "① 上升", ink, 9)
        txt(312, 144, "② 氣壓降", ink, 9)
        txt(312, 120, "③ 膨脹降溫", blue, 9)
        txt(312, 96, "④ 達飽和", red, 9)
        txt(277, 196, "反之：下沉壓縮增溫→晴朗", amber, 8.8)

    elif kind == "e04_isobars_hl":
        txt(180, 14, "北半球高氣壓（H）與低氣壓（L）氣流與天氣", amber, 11)
        # Left: High pressure H (clockwise outward + downward sink)
        rect(8, 22, 168, 184, bg, blue, 1.2, 5)
        txt(92, 38, "高氣壓 H（晴朗乾燥）", blue, 10.5)
        for r, pval in [(44, "1016"), (26, "1024")]:
            circ(92, 98, r, "none", blue, 1.2)
            txt(92, 98 - r + 10, pval, mut, 8.2)
        txt(92, 102, "H", blue, 14, 800)
        # 4 Clockwise OUTWARD curved arrows!
        curve_arrow(102, 76, 124, 76, 134, 96, blue, 1.7)     # top-right -> clockwise out
        curve_arrow(114, 108, 114, 130, 94, 140, blue, 1.7)   # bottom-right -> clockwise out
        curve_arrow(82, 120, 60, 120, 50, 100, blue, 1.7)     # bottom-left -> clockwise out
        curve_arrow(70, 88, 70, 66, 90, 56, blue, 1.7)        # top-left -> clockwise out
        # Vertical cross section below
        arrow(92, 152, 92, 178, blue, 2.0)
        arrow(86, 182, 52, 182, blue, 1.5)
        arrow(98, 182, 132, 182, blue, 1.5)
        txt(136, 168, "下沉氣流", blue, 9)
        txt(92, 198, "順時針流出・中心下沉增溫", blue, 9)

        # Right: Low pressure L (counterclockwise inward + upward rise)
        rect(184, 22, 168, 184, bg, red, 1.2, 5)
        txt(268, 38, "低氣壓 L（雲雨陰溼）", red, 10.5)
        for r, pval in [(44, "1004"), (26, "996")]:
            circ(268, 98, r, "none", red, 1.2)
            txt(268, 98 - r + 10, pval, mut, 8.2)
        txt(268, 102, "L", red, 14, 800)
        # 4 Counterclockwise INWARD curved arrows!
        curve_arrow(312, 96, 304, 74, 282, 74, red, 1.7)      # right -> CCW in to top
        curve_arrow(270, 54, 246, 62, 246, 84, red, 1.7)      # top -> CCW in to left
        curve_arrow(224, 100, 232, 122, 254, 122, red, 1.7)   # left -> CCW in to bottom
        curve_arrow(266, 142, 290, 134, 290, 112, red, 1.7)   # bottom -> CCW in to right
        # Vertical cross section below
        arrow(226, 182, 260, 182, red, 1.5)
        arrow(310, 182, 276, 182, red, 1.5)
        arrow(268, 180, 268, 152, red, 2.0)
        txt(312, 168, "上升氣流", red, 9)
        txt(268, 198, "逆時針流入・中心上升成雲", red, 9)

    elif kind == "e04_fronts_profile":
        panels = [
            (8, 8, 110, 198, "① 冷鋒（藍三角）", blue),
            (125, 8, 110, 198, "② 暖鋒（紅半圓）", red),
            (242, 8, 110, 198, "③ 滯留鋒（梅雨）", teal),
        ]
        for x, y, w, h, t, col in panels:
            rect(x, y, w, h, bg, col, 1.1, 5)
            txt(x + w / 2, 23, t, col, 9.6)
        # 1. Cold front symbol + profile
        line(24, 38, 102, 38, blue, 1.8)
        for tx in (38, 62, 86):
            poly([(tx-5, 38), (tx+5, 38), (tx, 46)], blue, blue, 0.5)
        line(14, 146, 112, 146, ink, 1.3)
        poly([(14, 146), (14, 100), (54, 112), (72, 146)], blue_l, blue, 1.3)
        arrow(24, 134, 58, 134, blue, 1.6)
        curve_arrow(96, 134, 78, 114, 62, 84, red, 1.6)
        path("M48 84 C42 74 58 64 68 72 C80 64 94 76 84 86 Z", blue, 1.2, "#ffffff")
        for rx in (52, 60, 68):
            line(rx, 88, rx - 3, 108, blue, 1.1, "3 2")
        txt(36, 126, "冷", blue, 9.5)
        txt(96, 126, "暖", red, 9.5)
        txt(63, 166, "冷推暖・劇烈抬升", ink, 8.8)
        txt(63, 182, "鋒後短時強陣雨", blue, 8.8)
        txt(63, 197, "過境後降溫轉北風", mut, 8.3, 600)
        # 2. Warm front symbol + profile
        line(141, 38, 219, 38, red, 1.8)
        for tx in (155, 179, 203):
            path(f"M{tx-5} 38 A5 5 0 0 1 {tx+5} 38 Z", red, 0.6, red)
        line(131, 146, 229, 146, ink, 1.3)
        poly([(176, 146), (229, 116), (229, 146)], blue_l, blue, 1.2)
        curve_arrow(140, 132, 168, 118, 206, 94, red, 1.6)
        path("M158 92 C154 84 176 80 198 84 C216 82 224 92 214 96 Z", mut, 1.1, "#ffffff")
        for rx in (176, 188, 200, 212):
            line(rx, 98, rx - 2, 118, blue, 1.0, "3 2")
        txt(150, 138, "暖", red, 9.5)
        txt(212, 138, "冷", blue, 9.5)
        txt(180, 166, "暖緩爬冷上方", ink, 8.8)
        txt(180, 182, "鋒前連續小雨", red, 8.8)
        txt(180, 197, "過境後氣溫回升", mut, 8.3, 600)
        # 3. Stationary front symbol + balanced clash
        line(258, 38, 336, 38, teal, 1.8)
        poly([(272, 38), (282, 38), (277, 46)], blue, blue, 0.5)
        path("M292 38 A5 5 0 0 1 302 38 Z", red, 0.6, red)
        poly([(312, 38), (322, 38), (317, 46)], blue, blue, 0.5)
        rect(252, 74, 42, 46, blue_l, blue, 1.2, 4)
        txt(273, 101, "冷氣團", blue, 9.2)
        rect(300, 74, 42, 46, red_l, red, 1.2, 4)
        txt(321, 101, "暖氣團", red, 9.2)
        arrow(264, 130, 292, 130, blue, 1.7)
        arrow(330, 130, 302, 130, red, 1.7)
        txt(297, 166, "冷暖勢力相當", ink, 8.8)
        txt(297, 182, "滯留鋒徘徊降雨", teal, 8.8)
        txt(297, 197, "臺灣 5～6 月梅雨", mut, 8.3, 600)

    elif kind == "e04_taiwan_seasons":
        # Left: Winter NE monsoon; Right: Summer SW monsoon + Mei-yu/Typhoon
        rect(8, 8, 168, 198, bg, blue, 1.2, 5)
        txt(92, 24, "冬季：大陸冷氣團・東北季風", blue, 9.8)
        # Schematic NW mainland + Taiwan
        poly([(16, 34), (96, 34), (82, 84), (48, 114), (16, 114)], rock, mut, 1.0)
        txt(44, 62, "大陸冷高壓", blue, 9.2)
        txt(44, 78, "H", blue, 14, 800)
        # Taiwan
        poly([(124, 104), (138, 114), (134, 152), (122, 162), (112, 140)], green_l, green, 1.4)
        line(126, 110, 124, 154, brown, 2.0)  # mountain ridge
        # NE monsoon arrows
        arrow(160, 74, 134, 102, blue, 2.0)
        arrow(166, 98, 140, 126, blue, 2.0)
        txt(144, 68, "東北季風", blue, 9.2)
        txt(144, 144, "北東迎風", blue, 8.6)
        txt(144, 156, "陰溼地形雨", blue, 8.6)
        txt(62, 144, "西南部背風", amber, 8.8)
        txt(62, 156, "乾燥少雨", amber, 8.8)
        txt(92, 186, "冷鋒過境：降溫＋風轉東北", ink, 8.8)
        txt(92, 199, "強冷空氣南下→寒流", mut, 8.4, 600)

        rect(184, 8, 168, 198, bg, red, 1.2, 5)
        txt(268, 24, "夏季：太平洋暖氣團・西南季風", red, 9.6)
        poly([(192, 34), (266, 34), (254, 80), (222, 108), (192, 108)], rock, mut, 1.0)
        txt(222, 66, "大陸低壓 L", red, 9)
        # Taiwan
        poly([(278, 104), (292, 114), (288, 152), (276, 162), (266, 140)], green_l, green, 1.4)
        # Pacific High on right
        circ(332, 136, 18, amber_l, amber, 1.2)
        txt(332, 140, "H", amber, 13, 800)
        # SW monsoon arrows
        arrow(226, 166, 260, 140, red, 2.0)
        arrow(242, 174, 272, 150, red, 2.0)
        txt(224, 148, "西南季風", red, 9.2)
        txt(268, 186, "春末夏初：滯留鋒（梅雨）", teal, 8.8)
        txt(268, 199, "夏秋：颱風＋午後雷陣雨", red, 8.8)

    elif kind == "e04_weather_map_practice":
        # Clean redraw of teacher's p.28 East Asia weather map with stations 甲乙丙丁戊己
        txt(180, 14, "地面天氣圖實戰判讀（氣團・風向・溫度・降雨）", amber, 10.8)
        rect(12, 22, 336, 184, blue_s, ink, 1.2, 4)
        # Mainland China (left shaded) + Korea + Japan + Taiwan
        poly([(12, 22), (144, 22), (132, 54), (156, 78), (138, 118), (122, 154), (82, 178), (12, 186)], rock, mut, 1.0)
        poly([(188, 22), (206, 22), (218, 66), (202, 74), (190, 52)], rock, mut, 1.0)  # Korea
        poly([(252, 74), (294, 42), (312, 48), (274, 88), (254, 92)], rock, mut, 1.0)  # Japan
        poly([(146, 162), (154, 170), (150, 194), (142, 188), (140, 170)], green_l, green, 1.2)  # Taiwan
        # H system in NW + isobars
        txt(36, 46, "H", blue, 15, 800)
        txt(36, 60, "1024", blue, 8.6)
        path("M12 82 Q72 78 88 22", ink, 1.1)
        path("M12 132 Q126 118 148 22", ink, 1.1)
        # L system near Korea/Japan + closed isobars
        ell(242, 86, 24, 18, "none", ink, 1.2)
        ell(234, 96, 52, 38, "none", ink, 1.1)
        ell(224, 108, 82, 58, "none", ink, 1.0)
        txt(242, 90, "L", red, 14, 800)
        # Cold front extending SW from L through Taiwan
        path("M238 92 Q196 138 112 192", blue, 2.2)
        for fx, fy in [(216, 114), (186, 142), (156, 164), (128, 182)]:
            poly([(fx, fy), (fx+8, fy-5), (fx+9, fy+5)], blue, blue, 0.5)
        # Warm front extending SE from L
        path("M248 88 Q276 92 308 106", red, 2.2)
        for fx, fy in [(268, 92), (292, 100)]:
            path(f"M{fx-5} {fy-1} A5 5 0 0 1 {fx+5} {fy+2} Z", red, 0.6, red)
        # 6 stations 甲乙丙丁戊己
        stations = [
            (136, 92, "甲", -13, 4),
            (176, 92, "乙", -13, 4),
            (218, 92, "丙", -13, 4),
            (304, 86, "丁", 13, 4),
            (174, 142, "戊", -13, 4),
            (242, 146, "己", 0, 14),
        ]
        for sx, sy, nm, dx, dy in stations:
            circ(sx, sy, 3.8, "#ffffff", ink, 1.4)
            txt(sx + dx, sy + dy, nm, ink, 10.5, 800)
        txt(280, 196, "冷鋒往東南移動", blue, 9)

    elif kind == "e04_typhoon_foehn":
        # Left: NH Typhoon structure (CCW spiral + eye)
        rect(8, 8, 152, 198, bg, red, 1.1, 5)
        txt(84, 24, "北半球颱風（強烈低壓）", red, 10)
        cx, cy = 84, 104
        # Spiral arms CCW inward
        for deg0 in (0, 90, 180, 270):
            pts = []
            for k in range(18):
                r = 52 - k * 2.2
                a = math.radians(deg0 - k * 14)
                pts.append(f"{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
            path("M" + " L".join(pts), red, 1.8)
        circ(cx, cy, 11, "#ffffff", red, 1.5)
        txt(cx, cy + 4, "眼", red, 9.5)
        txt(84, 174, "眼區：下沉無風雨・氣壓最低", ink, 8.6)
        txt(84, 189, "眼牆：最強狂風暴雨（逆時針）", red, 8.6)

        # Right: Windward rain & Leeward Foehn wind across Central Mountain Range
        rect(168, 8, 184, 198, bg, blue, 1.1, 5)
        txt(260, 24, "迎風面地形雨 vs 背風面焚風", blue, 10)
        poly([(176, 172), (258, 72), (344, 172)], amber_s, brown, 1.5)
        txt(260, 156, "中央山脈", brown, 9.8)
        # Moist air rising on left (windward)
        arrow(182, 148, 224, 98, blue, 2.0)
        path("M192 84 C184 84 184 70 198 68 C206 58 228 60 232 70 C242 68 248 80 238 86 Z", blue, 1.2, blue_l)
        for rx in (198, 210, 222):
            line(rx, 88, rx - 3, 114, blue, 1.2, "3 2")
        txt(214, 54, "迎風面：上升降雨", blue, 8.8)
        # Dry air descending on right (leeward -> Foehn)
        arrow(284, 92, 330, 148, red, 2.0)
        txt(312, 86, "背風面：下沉", red, 9)
        txt(314, 100, "乾熱（焚風）", red, 9.2)
        txt(260, 192, "空氣翻山失水氣 → 背風下沉壓縮增溫", mut, 8.5, 600)

    elif kind == "e04_greenhouse_warming":
        txt(180, 14, "溫室效應機制與全球暖化（108 課綱核心）", amber, 11.2)
        rect(12, 22, 336, 134, bg, rock_d, 1.0, 5)
        # Atmosphere band + Earth ground
        rect(14, 62, 332, 34, blue_s, blue, 1.0, 0, 'stroke-dasharray="4 3"')
        txt(300, 82, "大氣溫室氣體", blue, 8.8)
        txt(300, 93, "CO<tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'>・CH</tspan><tspan dy='2' font-size='72%'>4</tspan><tspan dy='-2'>・H</tspan><tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'>O</tspan>", blue, 8.2)
        rect(14, 132, 332, 22, amber_l, brown, 1.2, 0)
        txt(180, 147, "地球表面（吸收太陽短波後，放出長波紅外線輻射）", brown, 9)
        # Sun at top-left
        circ(48, 42, 14, sun_l, sun, 1.5)
        txt(48, 46, "太陽", sun, 9.2)
        # Shortwave radiation penetrating straight down
        arrow(58, 54, 106, 130, sun, 2.2)
        txt(68, 112, "短波穿透", sun, 9.2)
        # Surface longwave rising & absorbed/re-radiated downward by GHGs!
        arrow(168, 130, 168, 82, red, 2.0)
        txt(144, 114, "地表長波", red, 9)
        circ(196, 78, 10, red_l, red, 1.2)
        txt(196, 81, "吸收", red, 8.2)
        arrow(196, 90, 196, 130, red, 2.0)
        txt(228, 114, "再輻射回地表", red, 8.8)
        arrow(224, 68, 242, 34, mut, 1.3)
        txt(268, 42, "部分散逸太空", mut, 8.4)
        # Bottom myth-buster box: Greenhouse vs Ozone hole
        rect(12, 162, 164, 46, red_l, red, 1.1, 5)
        txt(94, 178, "全球暖化（對流層保溫過強）", red, 9.2)
        txt(94, 196, "主因：CO<tspan dy='2' font-size='72%'>2</tspan><tspan dy='-2'> 等溫室氣體激增</tspan>", ink, 8.8)
        rect(184, 162, 164, 46, teal_l, teal, 1.1, 5)
        txt(266, 178, "臭氧層破洞（≠全球暖化！）", teal, 9.2)
        txt(266, 196, "主因：氟氯碳化物→紫外線增加", ink, 8.6)

    else:
        raise ValueError(f"Unknown earth figure kind: {kind}")

    return f'<svg viewBox="0 0 {vw} {vh}" width="100%" xmlns="http://www.w3.org/2000/svg">{"".join(out)}</svg>'
