#!/usr/bin/env python3
"""
物理男孩｜會考前 60 天總複習講義 PDF 產生器（V2：A4 每頁 3 張投影片＋12 題歷屆會考）
- 直接讀取 ../exam_bank/*.json 歷屆會考題庫（103–115 年），不再重複找題
- 單一資料源產出：教師講解版（全彩＋紅字填答）＆ 學生講義版（100% 純灰階影印友善＋挖空格）
- 一般單元為 6 頁 A4。C01 含粗鹽精製與製氧實驗，共 7 頁 A4。P03 另增一張凹透鏡投影片和兩格學生作圖練習，共 7 頁 A4。
"""

import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

from units import bio_B01, bio_B02, bio_B03, bio_B04, bio_B05, bio_B06

from assets.book3_figures import lens_practice, periodic_sheet
from units import book3, earth, bio_lower, bio_B07, bio_B08, bio_B09, bio_B10, bio_B11, bio_B12

BASE_DIR = Path(__file__).resolve().parent
REPO_DIR = BASE_DIR.parent
BANK_DIR = REPO_DIR / "exam_bank"
FIG_DIR = BANK_DIR / "figures"
OUT_DIR = BASE_DIR / "output"
ASSETS_DIR = BASE_DIR / "assets"
HTML_DIR = BASE_DIR / "html"
WORKSPACE_MIRROR_OUT = REPO_DIR.parent / "exam60_handouts" / "output"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

_SUB_MAP = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
_SUP_MAP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")


def fmt_sci(text: str) -> str:
    """Convert Unicode sub/superscripts and Chinese physics subscripts into crisp HTML <sub>/<sup>."""
    if not text:
        return text
    # Convert runs of Unicode subscripts -> <sub>...</sub>
    text = re.sub(r"[₀₁₂₃₄₅₆₇₈₉]+", lambda m: f"<sub>{m.group(0).translate(_SUB_MAP)}</sub>", text)
    # Convert runs of Unicode superscripts -> <sup>...</sup>
    text = re.sub(r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+", lambda m: f"<sup>{m.group(0).translate(_SUP_MAP)}</sup>", text)
    # Convert Chinese physics subscripts like F甲, F乙, F丙, a甲, a乙, m甲, m乙
    text = re.sub(r"([Famv])([甲乙丙丁])", r"\1<sub>\2</sub>", text)
    return text


def fmt_svg(text: str) -> str:
    """Convert Unicode sub/superscripts inside SVG <text> into real <tspan> sub/superscripts."""
    text = re.sub(
        r"[₀₁₂₃₄₅₆₇₈₉]+",
        lambda m: f'<tspan dy="2.2" font-size="72%">{m.group(0).translate(_SUB_MAP)}</tspan><tspan dy="-2.2">&#8203;</tspan>',
        text,
    )
    text = re.sub(
        r"[⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+",
        lambda m: f'<tspan dy="-2.6" font-size="72%">{m.group(0).translate(_SUP_MAP)}</tspan><tspan dy="2.6">&#8203;</tspan>',
        text,
    )
    return text


def get_palette(mode: str, theme: str) -> dict:
    if mode == "student":
        return {
            "primary": "#1F2937",
            "primary_dark": "#111827",
            "primary_soft": "#F3F4F6",
            "primary_mid": "#D1D5DB",
            "primary_border": "#6B7280",
            "accent": "#374151",
            "accent_soft": "#F9FAFB",
            "accent_border": "#9CA3AF",
            "ans": "#111827",
            "ans_bg": "transparent",
            "ink": "#111827",
            "muted": "#4B5563",
            "line": "#111827",
            "line2": "#4B5563",
            "grid": "#D1D5DB",
            "fill_pos": "#E5E7EB",
            "fill_neg": "#F3F4F6",
            "warn": "#374151",
            "warn_bg": "#F3F4F6",
            "box_bg": "#F9FAFB",
        }
    if theme == "chem":
        return {
            "primary": "#0F6B5E",
            "primary_dark": "#0B4F46",
            "primary_soft": "#ECFDF5",
            "primary_mid": "#A7F3D0",
            "primary_border": "#34D399",
            "accent": "#B45309",
            "accent_soft": "#FFFBEB",
            "accent_border": "#F59E0B",
            "ans": "#C81E1E",
            "ans_bg": "#FEF2F2",
            "ink": "#0F172A",
            "muted": "#475569",
            "line": "#0F6B5E",
            "line2": "#D97706",
            "grid": "#CBD5E1",
            "fill_pos": "#CCFBF1",
            "fill_neg": "#FEF3C7",
            "warn": "#B45309",
            "warn_bg": "#FFFBEB",
            "box_bg": "#F8FAFC",
        }
    if theme == "bio":
        return {
            "primary": "#15803D",
            "primary_dark": "#14532D",
            "primary_soft": "#F0FDF4",
            "primary_mid": "#BBF7D0",
            "primary_border": "#4ADE80",
            "accent": "#0F766E",
            "accent_soft": "#F0FDFA",
            "accent_border": "#2DD4BF",
            "ans": "#C81E1E",
            "ans_bg": "#FEF2F2",
            "ink": "#0F172A",
            "muted": "#475569",
            "line": "#15803D",
            "line2": "#0F766E",
            "grid": "#CBD5E1",
            "fill_pos": "#DCFCE7",
            "fill_neg": "#FEF3C7",
            "warn": "#B45309",
            "warn_bg": "#FFFBEB",
            "box_bg": "#F8FAFC",
        }
    if theme == "earth":
        return {
            "primary": "#B45309",
            "primary_dark": "#78350F",
            "primary_soft": "#FFFBEB",
            "primary_mid": "#FDE68A",
            "primary_border": "#F59E0B",
            "accent": "#1D4ED8",
            "accent_soft": "#EFF6FF",
            "accent_border": "#60A5FA",
            "ans": "#C81E1E",
            "ans_bg": "#FEF2F2",
            "ink": "#0F172A",
            "muted": "#475569",
            "line": "#B45309",
            "line2": "#1D4ED8",
            "grid": "#CBD5E1",
            "fill_pos": "#FEF3C7",
            "fill_neg": "#DBEAFE",
            "warn": "#B45309",
            "warn_bg": "#FFFBEB",
            "box_bg": "#F8FAFC",
        }
    return {
        "primary": "#1D4ED8",
        "primary_dark": "#1E3A8A",
        "primary_soft": "#EFF6FF",
        "primary_mid": "#BFDBFE",
        "primary_border": "#60A5FA",
        "accent": "#0F766E",
        "accent_soft": "#F0FDFA",
        "accent_border": "#2DD4BF",
        "ans": "#C81E1E",
        "ans_bg": "#FEF2F2",
        "ink": "#0F172A",
        "muted": "#475569",
        "line": "#1D4ED8",
        "line2": "#D97706",
        "grid": "#CBD5E1",
        "fill_pos": "#DBEAFE",
        "fill_neg": "#FEE2E2",
        "warn": "#B45309",
        "warn_bg": "#FFFBEB",
        "box_bg": "#F8FAFC",
    }


def blk(answer: str, mode: str, width_em: float = 4.0) -> str:
    cls = "blank ans" if mode == "teacher" else "blank stu"
    text = answer if mode == "teacher" else "&nbsp;"
    return f'<span class="{cls}" style="min-width:{width_em}em;">{text}</span>'


def think_box(label: str, question: str, answer_html: str, mode: str) -> str:
    if mode == "teacher":
        body = f'<div class="think-q">{question}</div><div class="think-a">{answer_html}</div>'
    else:
        body = f'<div class="think-q">{question}</div><div class="think-write-line"></div>'
    return f'''
    <div class="think-box">
      <div class="think-label">{label}</div>
      <div class="think-body">{body}</div>
    </div>'''


def build_css(p: dict, mode: str) -> str:
    if mode == "teacher":
        # 16:9 Widescreen GoodNotes Slide Deck (254mm x 142.875mm, 1 slide per page!)
        return f"""
    @page {{
      size: 254mm 142.875mm;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #fff;
      color: {p['ink']};
      font-family: "PingFang TC", "Noto Sans TC", "Heiti TC", "Microsoft JhengHei", sans-serif;
      font-size: 11.4pt;
      line-height: 1.48;
    }}
    sub, sup {{
      font-size: 72%;
      line-height: 0;
      position: relative;
      vertical-align: baseline;
      font-weight: inherit;
    }}
    sup {{ top: -0.42em; }}
    sub {{ bottom: -0.26em; }}

    .slide-page {{
      width: 254mm;
      height: 142.875mm;
      padding: 7.5mm 12mm 6mm 12mm;
      display: flex;
      flex-direction: column;
      background: #fff;
      page-break-after: always;
      overflow: hidden;
    }}
    .slide-page:last-child {{ page-break-after: auto; }}

    .page-header {{
      height: 7.5mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1.5pt solid {p['primary']};
      padding-bottom: 1.4mm;
      margin-bottom: 2.8mm;
      font-size: 9.5pt;
    }}
    .hdr-left {{ display: flex; align-items: center; gap: 7px; font-weight: 600; }}
    .hdr-brand {{ font-weight: 800; color: {p['primary_dark']}; letter-spacing: 0.4px; }}
    .hdr-sep {{ color: #94A3B8; font-weight: 400; }}
    .unit-pill {{
      background: {p['primary_soft']};
      color: {p['primary_dark']};
      border: 0.8pt solid {p['primary_border']};
      border-radius: 4px;
      padding: 1px 8px;
      font-size: 9pt;
      font-weight: 700;
    }}
    .hdr-right {{ display: flex; align-items: center; gap: 6px; font-size: 9.2pt; }}
    .hdr-teacher-tag {{ color: {p['ans']}; font-weight: 800; }}

    .slide {{
      flex: 1;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }}
    .slide-hdr {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 3mm;
      padding-bottom: 1.8mm;
      border-bottom: 1pt solid #E2E8F0;
    }}
    .slide-hdr-left {{ display: flex; align-items: center; gap: 9px; }}
    .slide-hdr-right {{ display: flex; align-items: center; gap: 10px; }}
    .slide-num {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 30px;
      height: 24px;
      border-radius: 5px;
      background: {p['primary']};
      color: #fff;
      font-size: 11.5pt;
      font-weight: 800;
      flex-shrink: 0;
    }}
    .slide-title {{
      font-size: 15.5pt;
      font-weight: 800;
      color: {p['ink']};
      letter-spacing: 0.2px;
    }}
    .badge-tag {{
      font-size: 9.2pt;
      font-weight: 700;
      color: {p['primary_dark']};
      background: {p['primary_soft']};
      border: 0.7pt solid {p['primary_mid']};
      border-radius: 99px;
      padding: 1.5px 10px;
      white-space: nowrap;
    }}
    .hdr-ans {{
      font-size: 11pt;
      font-weight: 800;
      white-space: nowrap;
    }}

    .slide-content {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 2.6mm;
    }}

    .blank {{
      display: inline-block;
      padding: 0 5px;
      margin: 0 2px;
      text-align: center;
      line-height: 1.25;
      vertical-align: baseline;
    }}
    .blank.ans {{
      color: {p['ans']};
      font-weight: 800;
      background: {p['ans_bg']};
      border-bottom: 1.5pt solid {p['ans']};
      border-radius: 2px 2px 0 0;
    }}

    .tbl {{
      width: 100%;
      border-collapse: collapse;
      font-size: 10.6pt;
    }}
    .tbl th {{
      background: {p['primary_soft']};
      color: {p['primary_dark']};
      font-weight: 700;
      padding: 5.5px 8px;
      border-top: 1.4pt solid {p['primary']};
      border-bottom: 1pt solid {p['primary_border']};
      text-align: center;
    }}
    .tbl td {{
      padding: 5.5px 8px;
      border-bottom: 0.6pt solid #CBD5E1;
      vertical-align: middle;
      text-align: center;
    }}
    .tbl td.left, .tbl th.left {{ text-align: left; }}
    .tbl tr:last-child td {{ border-bottom: 1.1pt solid #94A3B8; }}
    .highlight-row td {{ background: {p['ans_bg']}; font-weight: 700; }}

    .lead-line {{
      font-size: 11pt;
      font-weight: 600;
      color: {p['ink']};
      background: {p['box_bg']};
      border: 0.8pt solid #CBD5E1;
      border-radius: 6px;
      padding: 5px 11px;
    }}
    .two-col {{ display: grid; grid-template-columns: 1fr 1fr; gap: 10px; align-items: stretch; }}
    .two-col-64 {{ display: grid; grid-template-columns: 1.38fr 1fr; gap: 10px; align-items: center; }}
    .card {{ border: 0.8pt solid #CBD5E1; border-radius: 6px; padding: 7px 10px; background: #fff; }}
    .card-soft {{ border: 0.8pt solid {p['primary_mid']}; border-radius: 6px; padding: 7px 10px; background: {p['primary_soft']}; }}
    .card-title {{ font-size: 10.8pt; font-weight: 800; color: {p['primary_dark']}; margin-bottom: 3px; }}
    .bullet-list {{ margin: 0; padding-left: 16px; font-size: 10.4pt; line-height: 1.48; }}
    .bullet-list li {{ margin-bottom: 2.5px; }}
    .note-strip {{
      font-size: 10pt;
      color: {p['muted']};
      background: {p['warn_bg']};
      border-left: 3pt solid {p['warn']};
      padding: 4.5px 10px;
      border-radius: 0 4px 4px 0;
    }}
    .note-strip b {{ color: {p['ink']}; }}

    .think-box {{
      margin-top: auto;
      display: flex;
      align-items: flex-start;
      gap: 10px;
      background: {p['box_bg']};
      border-left: 4pt solid {p['primary']};
      border-top: 0.6pt solid #E2E8F0;
      border-right: 0.6pt solid #E2E8F0;
      border-bottom: 0.6pt solid #E2E8F0;
      border-radius: 0 6px 6px 0;
      padding: 6.5px 12px;
    }}
    .think-label {{
      font-size: 10.2pt;
      font-weight: 800;
      color: {p['primary_dark']};
      white-space: nowrap;
      padding-top: 1px;
      min-width: 56px;
    }}
    .think-body {{ flex: 1; font-size: 10.4pt; line-height: 1.45; }}
    .think-q {{ font-weight: 700; color: {p['ink']}; }}
    .think-a {{ color: {p['ans']}; font-weight: 600; margin-top: 2px; }}

    .cap-stem {{ font-size: 11.2pt; line-height: 1.5; color: {p['ink']}; }}
    .cap-opts {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 4px 14px;
      font-size: 10.8pt;
      margin-top: 6px;
    }}
    .cap-opts.one-col {{ grid-template-columns: 1fr; gap: 3.5px; }}
    .cap-opts.four-col {{ grid-template-columns: repeat(4, 1fr); gap: 8px; }}

    .cap-fig {{
      display: block;
      max-width: 100%;
      width: auto;
      height: auto;
      object-fit: contain;
      margin: 0 auto;
      border-radius: 4px;
    }}
    .cap-fig-box {{
      display: flex;
      justify-content: center;
      align-items: center;
      background: #fff;
      border: 0.8pt solid #CBD5E1;
      border-radius: 6px;
      padding: 6px 8px;
    }}

    .page-footer {{
      height: 6.5mm;
      border-top: 0.9pt solid #CBD5E1;
      margin-top: 2.2mm;
      padding-top: 1.4mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 8.8pt;
      color: {p['muted']};
    }}
    .slide-pg-badge {{
      display: inline-block;
      background: {p['primary_soft']};
      color: {p['primary_dark']};
      border: 0.7pt solid {p['primary_mid']};
      border-radius: 4px;
      padding: 0.5px 9px;
      font-weight: 800;
      font-size: 9.2pt;
      letter-spacing: 0.4px;
    }}
    .svg-wrap {{
      width: 100%;
      display: flex;
      justify-content: center;
      align-items: center;
    }}
    svg {{
      display: block;
      font-family: "PingFang TC", "Noto Sans TC", "Heiti TC", sans-serif;
    }}
    .slide-page .svg-wrap svg {{
      max-height: 255px;
      height: auto !important;
      width: 100%;
    }}
    .slide-page .cap-fig {{
      max-height: 215px !important;
    }}
    .slide-page .teach-fig {{
      max-height: 282px !important;
    }}
    .slide-page .teach-fig-wide {{
      max-height: 188px !important;
    }}
    .slide-page .teach-fig-strip {{
      max-height: 154px !important;
    }}
    .slide-page .teach-fig-atlas {{
      max-height: 300px !important;
    }}
    .slide-page .cap-fig-below {{
      max-height: 155px !important;
    }}
    .slide-page .cap-fig-opts {{
      max-height: 185px !important;
    }}
    """

    # Student Mode: A4 Portrait, 3 slides per page, 100% pure grayscale
    student_extra = """
        .slide-num { background: #fff !important; color: #111827 !important; border: 1.3pt solid #111827 !important; }
        .badge-tag { background: #F3F4F6 !important; color: #1F2937 !important; border: 0.7pt solid #9CA3AF !important; }
        .tbl th { background: #E5E7EB !important; color: #111827 !important; }
        .highlight-row td { background: transparent !important; font-weight: 400 !important; }
        .unit-pill { background: #F3F4F6 !important; color: #111827 !important; border: 0.8pt solid #4B5563 !important; }
        """
    return f"""
    @page {{
      size: A4 portrait;
      margin: 0;
    }}
    * {{
      box-sizing: border-box;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }}
    html, body {{
      margin: 0;
      padding: 0;
      background: #fff;
      color: {p['ink']};
      font-family: "PingFang TC", "Noto Sans TC", "Heiti TC", "Microsoft JhengHei", sans-serif;
      font-size: 9pt;
      line-height: 1.42;
    }}
    sub, sup {{
      font-size: 72%;
      line-height: 0;
      position: relative;
      vertical-align: baseline;
      font-weight: inherit;
    }}
    sup {{ top: -0.42em; }}
    sub {{ bottom: -0.26em; }}

    .cap-fig {{
      display: block;
      max-width: 100%;
      width: auto;
      height: auto;
      object-fit: contain;
      margin: 0 auto;
      border-radius: 3px;
    }}
    .cap-fig-box {{
      display: flex;
      justify-content: center;
      align-items: center;
      background: #fff;
      border: 0.6pt solid #CBD5E1;
      border-radius: 4px;
      padding: 3px 5px;
    }}
    .cap-fig.bw {{
      filter: grayscale(100%) contrast(1.06);
    }}

    .a4-page {{
      width: 210mm;
      height: 297mm;
      padding: 6.5mm 10.5mm 5.5mm 10.5mm;
      display: flex;
      flex-direction: column;
      background: #fff;
      page-break-after: always;
      overflow: hidden;
    }}
    .a4-page:last-child {{ page-break-after: auto; }}

    /* Top Running Header */
    .page-header {{
      height: 6.5mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1.4pt solid {p['ink']};
      padding-bottom: 1.2mm;
      margin-bottom: 2mm;
      font-size: 8.4pt;
    }}
    .hdr-left {{ display: flex; align-items: center; gap: 6px; font-weight: 600; }}
    .hdr-brand {{ font-weight: 800; letter-spacing: 0.4px; }}
    .hdr-sep {{ color: #94A3B8; font-weight: 400; }}
    .unit-pill {{
      background: {p['primary_soft']};
      color: {p['primary_dark']};
      border: 0.7pt solid {p['primary_border']};
      border-radius: 3px;
      padding: 0.5px 6px;
      font-size: 8pt;
      font-weight: 700;
    }}
    .hdr-right {{ display: flex; align-items: center; gap: 5px; font-size: 8.3pt; }}
    .hdr-teacher-tag {{ color: {p['ans']}; font-weight: 700; }}
    .hdr-student-fields {{ color: #1F2937; font-weight: 500; }}
    .hdr-student-fields .u {{
      display: inline-block; border-bottom: 0.8pt solid #374151; width: 32px; margin: 0 4px 0 2px;
    }}
    .hdr-student-fields .u-name {{ width: 48px; }}

    /* 3-up Body */
    .page-body {{
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}

    .slide {{
      height: 87.5mm;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      padding: 0.3mm 0;
    }}

    .slide-divider {{
      border: none;
      border-top: 1pt dashed #94A3B8;
      margin: 1.7mm 0;
      height: 0;
    }}

    /* Slide Header */
    .slide-hdr {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 1.7mm;
      padding-bottom: 1.1mm;
      border-bottom: 0.8pt solid #E2E8F0;
    }}
    .slide-hdr-left {{ display: flex; align-items: center; gap: 6px; }}
    .slide-hdr-right {{ display: flex; align-items: center; gap: 8px; }}
    .slide-num {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 22px;
      height: 18px;
      border-radius: 3.5px;
      background: {p['primary']};
      color: #fff;
      font-size: 9pt;
      font-weight: 800;
      flex-shrink: 0;
    }}
    .slide-title {{
      font-size: 11.4pt;
      font-weight: 800;
      color: {p['ink']};
      letter-spacing: 0.15px;
    }}
    .badge-tag {{
      font-size: 7.6pt;
      font-weight: 700;
      color: {p['primary_dark']};
      background: {p['primary_soft']};
      border: 0.6pt solid {p['primary_mid']};
      border-radius: 99px;
      padding: 0.8px 7px;
      white-space: nowrap;
    }}
    .hdr-ans {{
      font-size: 8.6pt;
      font-weight: 700;
      white-space: nowrap;
    }}

    .slide-content {{
      flex: 1;
      display: flex;
      flex-direction: column;
      gap: 1.6mm;
    }}

    /* Blanks */
    .blank {{
      display: inline-block;
      padding: 0 3.5px;
      margin: 0 1.5px;
      text-align: center;
      line-height: 1.2;
      vertical-align: baseline;
    }}
    .blank.ans {{
      color: {p['ans']};
      font-weight: 800;
      background: {p['ans_bg']};
      border-bottom: 1.2pt solid {p['ans']};
      border-radius: 2px 2px 0 0;
    }}
    .blank.stu {{
      color: transparent;
      border-bottom: 1.1pt solid #111827;
    }}

    /* Compact Tables */
    .tbl {{
      width: 100%;
      border-collapse: collapse;
      font-size: 8.3pt;
    }}
    .tbl th {{
      background: {p['primary_soft']};
      color: {p['primary_dark']};
      font-weight: 700;
      padding: 3px 5px;
      border-top: 1.1pt solid {p['primary']};
      border-bottom: 0.8pt solid {p['primary_border']};
      text-align: center;
    }}
    .tbl td {{
      padding: 2.8px 5px;
      border-bottom: 0.5pt solid #CBD5E1;
      vertical-align: middle;
      text-align: center;
    }}
    .tbl td.left, .tbl th.left {{ text-align: left; }}
    .tbl tr:last-child td {{ border-bottom: 0.9pt solid #94A3B8; }}
    .highlight-row td {{ background: {p['ans_bg']}; font-weight: 700; }}

    .lead-line {{
      font-size: 8.7pt;
      font-weight: 600;
      color: {p['ink']};
      background: {p['box_bg']};
      border: 0.6pt solid #CBD5E1;
      border-radius: 4px;
      padding: 3px 8px;
    }}
    .two-col {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px;
      align-items: stretch;
    }}
    .two-col-64 {{
      display: grid;
      grid-template-columns: 1.38fr 1fr;
      gap: 7px;
      align-items: center;
    }}
    .card {{
      border: 0.7pt solid #CBD5E1;
      border-radius: 5px;
      padding: 4px 7px;
      background: #fff;
    }}
    .card-soft {{
      border: 0.7pt solid {p['primary_mid']};
      border-radius: 5px;
      padding: 4px 7px;
      background: {p['primary_soft']};
    }}
    .card-title {{
      font-size: 8.5pt;
      font-weight: 800;
      color: {p['primary_dark']};
      margin-bottom: 2px;
    }}
    .bullet-list {{
      margin: 0;
      padding-left: 13px;
      font-size: 8.3pt;
      line-height: 1.38;
    }}
    .bullet-list li {{ margin-bottom: 1.5px; }}
    .note-strip {{
      font-size: 8.1pt;
      color: {p['muted']};
      background: {p['warn_bg']};
      border-left: 2.3pt solid {p['warn']};
      padding: 2.5px 7px;
      border-radius: 0 3px 3px 0;
    }}
    .note-strip b {{ color: {p['ink']}; }}

    /* Compact Think / Key Box */
    .think-box {{
      margin-top: auto;
      display: flex;
      align-items: flex-start;
      gap: 7px;
      background: {p['box_bg']};
      border-left: 3pt solid {p['primary']};
      border-top: 0.5pt solid #E2E8F0;
      border-right: 0.5pt solid #E2E8F0;
      border-bottom: 0.5pt solid #E2E8F0;
      border-radius: 0 4px 4px 0;
      padding: 3.8px 8px;
    }}
    .think-label {{
      font-size: 8.1pt;
      font-weight: 800;
      color: {p['primary_dark']};
      white-space: nowrap;
      padding-top: 0.5px;
      min-width: 42px;
    }}
    .think-body {{ flex: 1; font-size: 8.3pt; line-height: 1.36; }}
    .think-q {{ font-weight: 700; color: {p['ink']}; }}
    .think-a {{ color: {p['ans']}; font-weight: 600; margin-top: 1.5px; }}
    .think-write-line {{
      height: 13px;
      border-bottom: 0.75pt solid #9CA3AF;
      margin-top: 1.5px;
    }}

    /* CAP Exam Styling */
    .cap-stem {{
      font-size: 8.7pt;
      line-height: 1.42;
      color: {p['ink']};
    }}
    .cap-opts {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 2px 10px;
      font-size: 8.5pt;
      margin-top: 2px;
    }}
    .cap-opts.one-col {{ grid-template-columns: 1fr; gap: 1.5px; }}
    .cap-opts.four-col {{ grid-template-columns: repeat(4, 1fr); gap: 4px; }}

    /* Footer */
    .page-footer {{
      height: 5mm;
      border-top: 0.7pt solid #CBD5E1;
      margin-top: 1.5mm;
      padding-top: 1mm;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 7.8pt;
      color: {p['muted']};
    }}

    .svg-wrap {{
      width: 100%;
      display: flex;
      justify-content: center;
      align-items: center;
    }}
    svg {{
      display: block;
      font-family: "PingFang TC", "Noto Sans TC", "Heiti TC", sans-serif;
    }}
    {student_extra}
    """


# ==============================================================================
# TEACHING SVGs (Compact 3-up Proportions, 100% Textbook-Simple)
# ==============================================================================

def svg_concept_map(title: str, rows: list, p: dict, mode: str, theme: str) -> str:
    c_mut = p["muted"]
    c_ink = p["ink"]
    if mode == "student":
        fills = ["#F3F4F6"] * 4
        strokes = ["#374151"] * 4
        root_fill = "#1F2937"
    elif theme == "chem":
        fills = ["#ECFDF5", "#FFFBEB", "#EFF6FF", "#F5F3FF"]
        strokes = ["#0F6B5E", "#D97706", "#2563EB", "#7C3AED"]
        root_fill = "#0F2942"
    elif theme == "bio":
        fills = ["#F0FDF4", "#ECFDF5", "#FFFBEB", "#EFF6FF"]
        strokes = ["#15803D", "#0F766E", "#D97706", "#2563EB"]
        root_fill = "#14532D"
    elif theme == "earth":
        fills = ["#FFFBEB", "#EFF6FF", "#F0FDFA", "#FEF2F2"]
        strokes = ["#B45309", "#1D4ED8", "#0F766E", "#DC2626"]
        root_fill = "#78350F"
    else:
        fills = ["#EFF6FF", "#F0FDFA", "#FFFBEB", "#F5F3FF"]
        strokes = ["#1D4ED8", "#0F766E", "#D97706", "#7C3AED"]
        root_fill = "#1E3A8A"

    ys = [24, 68, 112, 156]
    nodes = []
    for idx, (tag, mid, heading, sub) in enumerate(rows):
        y = ys[idx]
        nodes.append(f'''
          <line x1="122" y1="90" x2="146" y2="90" stroke="{c_mut}" stroke-width="1.4"/>
          <line x1="146" y1="24" x2="146" y2="156" stroke="{c_mut}" stroke-width="1.4"/>
          <line x1="146" y1="{y}" x2="168" y2="{y}" stroke="{c_mut}" stroke-width="1.4"/>
          <rect x="168" y="{y-15}" width="104" height="30" rx="5" fill="{fills[idx]}" stroke="{strokes[idx]}" stroke-width="1.2"/>
          <text x="220" y="{y+4}" text-anchor="middle" font-size="11" font-weight="700" fill="{c_ink}">{fmt_svg(tag)}</text>
          <line x1="272" y1="{y}" x2="338" y2="{y}" stroke="{strokes[idx]}" stroke-width="1.2" marker-end="url(#arrCM)"/>
          <text x="304" y="{y-4}" text-anchor="middle" font-size="8.8" font-weight="600" fill="{c_mut}">{fmt_svg(mid)}</text>
          <text x="348" y="{y-2}" font-size="11.2" font-weight="700" fill="{c_ink}">{fmt_svg(heading)}</text>
          <text x="348" y="{y+12}" font-size="9.2" fill="{c_mut}">{fmt_svg(sub)}</text>
          <line x1="348" y1="{y+18}" x2="684" y2="{y+18}" stroke="#E2E8F0" stroke-width="0.7"/>
        ''')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 180" width="100%" height="184">
        <defs>
          <marker id="arrCM" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c_mut}"/>
          </marker>
        </defs>
        <rect x="6" y="60" width="116" height="60" rx="9" fill="{root_fill}"/>
        <text x="64" y="87" text-anchor="middle" font-size="14.5" font-weight="800" fill="#fff">{title}</text>
        <text x="64" y="105" text-anchor="middle" font-size="9.2" fill="#CBD5E1">108 課綱核心</text>
        {''.join(nodes)}
      </svg>
    </div>'''


def svg_chem_classify_flow(p: dict, mode: str) -> str:
    b1_bg, b1_bd = p["primary_soft"], p["primary"]
    b2_bg, b2_bd = p["accent_soft"], p["accent"]
    ink, mut = p["ink"], p["muted"]
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 54" width="100%" height="50">
        <defs>
          <marker id="arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{mut}"/>
          </marker>
        </defs>
        <rect x="4" y="9" width="110" height="36" rx="5" fill="{b1_bg}" stroke="{b1_bd}" stroke-width="1.2"/>
        <text x="59" y="25" text-anchor="middle" font-size="10.8" font-weight="800" fill="{ink}">含碳的物質</text>
        <text x="59" y="38" text-anchor="middle" font-size="8.4" fill="{mut}">先辨別元素／化合物</text>
        <line x1="114" y1="27" x2="142" y2="27" stroke="{mut}" stroke-width="1.3" marker-end="url(#arr2)"/>
        <rect x="145" y="4" width="166" height="46" rx="5" fill="#fff" stroke="{mut}" stroke-width="1.1" stroke-dasharray="4,2"/>
        <text x="228" y="20" text-anchor="middle" font-size="9.8" font-weight="700" fill="{ink}">是「純碳元素」或「例外」嗎？</text>
        <text x="228" y="34" text-anchor="middle" font-size="8.4" fill="{mut}">{fmt_svg("石墨 C、CO／CO₂、碳酸鹽、")}</text>
        <text x="228" y="45" text-anchor="middle" font-size="8.4" fill="{mut}">碳酸氫鹽、氰化物</text>
        <line x1="311" y1="16" x2="364" y2="16" stroke="{b2_bd}" stroke-width="1.3" marker-end="url(#arr2)"/>
        <text x="337" y="12" text-anchor="middle" font-size="8.8" font-weight="700" fill="{b2_bd}">是</text>
        <rect x="367" y="4" width="318" height="22" rx="4" fill="{b2_bg}" stroke="{b2_bd}" stroke-width="1.1"/>
        <text x="526" y="19" text-anchor="middle" font-size="9.8" font-weight="700" fill="{ink}">非有機化合物（純碳為元素；其餘為無機化合物）</text>
        <line x1="311" y1="39" x2="364" y2="39" stroke="{b1_bd}" stroke-width="1.3" marker-end="url(#arr2)"/>
        <text x="337" y="35" text-anchor="middle" font-size="8.8" font-weight="700" fill="{b1_bd}">否</text>
        <rect x="367" y="29" width="318" height="22" rx="4" fill="{b1_bg}" stroke="{b1_bd}" stroke-width="1.1"/>
        <text x="526" y="44" text-anchor="middle" font-size="9.8" font-weight="700" fill="{ink}">{fmt_svg("有機化合物（如甲烷 CH₄、乙醇、乙酸、糖類）")}</text>
      </svg>
    </div>'''


def svg_ester_textbook_flow(p: dict, mode: str) -> str:
    c1, c1bg, c2, c2bg = p["primary"], p["primary_soft"], p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    top_layer = "#FDE68A" if mode == "teacher" else "#D1D5DB"
    bot_layer = "#DBEAFE" if mode == "teacher" else "#F3F4F6"
    t_cat = "濃硫酸（催化劑）" if mode == "teacher" else "＿＿＿＿（催化劑）"
    t_est = "酯（乙酸乙酯）" if mode == "teacher" else "＿＿＿＿＿＿"
    t_wat = "水" if mode == "teacher" else "＿＿"
    t_up = "上層：酯（密度小、不溶水）" if mode == "teacher" else "上層：＿＿（密度＿）"
    c_fill = ans if mode == "teacher" else ink
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 96" width="100%" height="94">
        <defs>
          <marker id="arrE" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <rect x="4" y="10" width="146" height="74" rx="6" fill="{c1bg}" stroke="{c1}" stroke-width="1.2"/>
        <text x="77" y="28" text-anchor="middle" font-size="9.2" font-weight="700" fill="{c1}">① 反應物混合</text>
        <text x="77" y="49" text-anchor="middle" font-size="11.5" font-weight="800" fill="{ink}">有機酸 ＋ 醇</text>
        <text x="77" y="67" text-anchor="middle" font-size="9" fill="{mut}">例：乙酸 ＋ 乙醇</text>

        <line x1="152" y1="47" x2="260" y2="47" stroke="{c1}" stroke-width="1.6" marker-end="url(#arrE)"/>
        <text x="206" y="28" text-anchor="middle" font-size="9.4" font-weight="800" fill="{c_fill}">{t_cat}</text>
        <text x="206" y="41" text-anchor="middle" font-size="8.4" fill="{mut}">加快反應速率</text>
        <text x="206" y="62" text-anchor="middle" font-size="9.2" font-weight="700" fill="{ink}">隔水加熱</text>
        <text x="206" y="75" text-anchor="middle" font-size="8.2" fill="{mut}">（乙醇易燃，忌明火）</text>

        <rect x="264" y="10" width="152" height="74" rx="6" fill="{c2bg}" stroke="{c2}" stroke-width="1.2"/>
        <text x="340" y="28" text-anchor="middle" font-size="9.2" font-weight="700" fill="{c2}">② 酯化生成物</text>
        <text x="340" y="50" text-anchor="middle" font-size="11.2" font-weight="800" fill="{c_fill}">{t_est} ＋ {t_wat}</text>
        <text x="340" y="68" text-anchor="middle" font-size="9" fill="{mut}">具特殊花果香味</text>

        <line x1="418" y1="47" x2="452" y2="47" stroke="{c1}" stroke-width="1.6" marker-end="url(#arrE)"/>
        <text x="435" y="39" text-anchor="middle" font-size="8.3" fill="{mut}">倒入</text>
        <text x="435" y="60" text-anchor="middle" font-size="8.3" fill="{mut}">冷水</text>

        <rect x="456" y="6" width="230" height="84" rx="6" fill="#fff" stroke="#94A3B8" stroke-width="1"/>
        <text x="571" y="21" text-anchor="middle" font-size="9.2" font-weight="700" fill="{ink}">③ 靜置分層（課本簡圖）</text>
        <rect x="470" y="30" width="52" height="18" fill="{top_layer}" stroke="{ink}" stroke-width="1.1"/>
        <rect x="470" y="48" width="52" height="32" fill="{bot_layer}" stroke="{ink}" stroke-width="1.1"/>
        <line x1="522" y1="39" x2="534" y2="39" stroke="{ink}" stroke-width="1"/>
        <text x="537" y="42" font-size="9.2" font-weight="700" fill="{c_fill}">{t_up}</text>
        <line x1="522" y1="64" x2="534" y2="64" stroke="{mut}" stroke-width="1"/>
        <text x="537" y="67" font-size="9" fill="{mut}">下層：水層（含未反應物）</text>
      </svg>
    </div>'''


def svg_soap_textbook_flow(p: dict, mode: str) -> str:
    c1, c1bg, c2, c2bg = p["primary"], p["primary_soft"], p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    c_fill = ans if mode == "teacher" else ink
    oil_fill = "#FDE68A" if mode == "teacher" else "#D1D5DB"
    head_fill = "#0F6B5E" if mode == "teacher" else "#1F2937"
    t_solv = "酒精（助溶劑）" if mode == "teacher" else "酒精（＿＿＿）"
    t_prod = "肥皂 ＋ 甘油" if mode == "teacher" else "＿＿ ＋ ＿＿"
    t_salt = "飽和食鹽水（鹽析）" if mode == "teacher" else "飽和食鹽水（＿＿）"

    micelle_parts = []
    cx, cy, r_oil = 544, 102, 15
    for i in range(10):
        ang = i * (2 * math.pi / 10)
        x1, y1 = cx + (r_oil - 1.5) * math.cos(ang), cy + (r_oil - 1.5) * math.sin(ang)
        x2, y2 = cx + (r_oil + 11.5) * math.cos(ang), cy + (r_oil + 11.5) * math.sin(ang)
        micelle_parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{ink}" stroke-width="1.2"/>'
            f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="3.1" fill="{head_fill}"/>'
        )

    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 138" width="100%" height="136">
        <defs>
          <marker id="arrS" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <rect x="4" y="4" width="136" height="48" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.2"/>
        <text x="72" y="20" text-anchor="middle" font-size="8.8" font-weight="700" fill="{c1}">① 皂化反應物</text>
        <text x="72" y="40" text-anchor="middle" font-size="11" font-weight="800" fill="{ink}">油脂 ＋ 氫氧化鈉</text>

        <line x1="142" y1="28" x2="236" y2="28" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrS)"/>
        <text x="189" y="19" text-anchor="middle" font-size="8.8" font-weight="800" fill="{c_fill}">{t_solv}</text>
        <text x="189" y="42" text-anchor="middle" font-size="8.3" fill="{mut}">加熱攪拌至黏稠</text>

        <rect x="240" y="4" width="144" height="48" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.2"/>
        <text x="312" y="20" text-anchor="middle" font-size="8.8" font-weight="700" fill="{c2}">② 生成物</text>
        <text x="312" y="37" text-anchor="middle" font-size="10.8" font-weight="800" fill="{c_fill}">{t_prod}</text>
        <text x="312" y="48" text-anchor="middle" font-size="7.8" fill="{mut}">（脂肪酸鈉）</text>

        <line x1="386" y1="28" x2="488" y2="28" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrS)"/>
        <text x="437" y="19" text-anchor="middle" font-size="8.8" font-weight="800" fill="{c_fill}">{t_salt}</text>
        <text x="437" y="42" text-anchor="middle" font-size="8.2" fill="{mut}">肥皂難溶於食鹽水</text>

        <rect x="492" y="4" width="194" height="48" rx="5" fill="#fff" stroke="{ink}" stroke-width="1.1"/>
        <text x="589" y="20" text-anchor="middle" font-size="8.8" font-weight="700" fill="{ink}">③ 分離結果</text>
        <text x="589" y="35" text-anchor="middle" font-size="9.4" font-weight="700" fill="{ink}">肥皂浮於上層（濾出）</text>
        <text x="589" y="47" text-anchor="middle" font-size="8.2" fill="{mut}">甘油易溶於水，留在下層</text>

        <rect x="4" y="62" width="682" height="72" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="16" y="79" font-size="9.6" font-weight="800" fill="{c1}">肥皂去污原理（課本簡圖）</text>
        <circle cx="38" cy="102" r="6.5" fill="{head_fill}"/>
        <path d="M44.5,102 Q53,96 62,102 T80,102 T98,102" fill="none" stroke="{ink}" stroke-width="1.7"/>
        <text x="36" y="124" text-anchor="middle" font-size="8.4" font-weight="700" fill="{c_fill}">{"親水端" if mode=="teacher" else "＿＿端"}</text>
        <text x="86" y="124" text-anchor="middle" font-size="8.4" font-weight="700" fill="{c_fill}">{"親油端" if mode=="teacher" else "＿＿端"}</text>

        <line x1="114" y1="102" x2="140" y2="102" stroke="{mut}" stroke-width="1.2" marker-end="url(#arrS)"/>
        <text x="150" y="85" font-size="9.2" font-weight="700" fill="{ink}">1. 親油端（長鏈）朝內：插入油污，抓住油脂。</text>
        <text x="150" y="103" font-size="9.2" font-weight="700" fill="{ink}">2. 親水端（圓頭）朝外：與水分子結合。</text>
        <text x="150" y="121" font-size="8.9" fill="{mut}">3. 搓洗後油污被包覆成小油滴，隨水沖走！</text>

        <circle cx="{cx}" cy="{cy}" r="{r_oil}" fill="{oil_fill}" stroke="{c2}" stroke-width="1.1"/>
        <text x="{cx}" y="{cy+3.5}" text-anchor="middle" font-size="9" font-weight="800" fill="{ink}">油滴</text>
        {''.join(micelle_parts)}
        <text x="612" y="97" font-size="8.5" font-weight="700" fill="{ink}">← 親水端朝外</text>
        <text x="612" y="112" font-size="8.5" fill="{mut}">← 親油端朝內</text>
      </svg>
    </div>'''


def svg_polymer_structure(p: dict, mode: str) -> str:
    c1, c1bg, c2, c2bg = p["primary"], p["primary_soft"], p["accent"], p["accent_soft"]
    ink, mut, ans = p["ink"], p["muted"], p["ans"]
    c_fill = ans if mode == "teacher" else ink
    m_fill = "#DBEAFE" if mode == "teacher" else "#F3F4F6"
    m_bd = "#2563EB" if mode == "teacher" else "#374151"
    monomers = [(26, 26), (48, 19), (70, 30), (34, 46), (58, 48), (80, 44)]
    m_svg = "".join(f'<circle cx="{x}" cy="{y}" r="6.5" fill="{m_fill}" stroke="{m_bd}" stroke-width="1.1"/>' for x, y in monomers)
    chain_svg = []
    for row_y in (24, 46):
        xs = [196, 224, 252, 280, 308, 336]
        chain_svg.append(f'<line x1="{xs[0]}" y1="{row_y}" x2="{xs[-1]}" y2="{row_y}" stroke="{c1}" stroke-width="1.8"/>')
        for x in xs:
            chain_svg.append(f'<circle cx="{x}" cy="{row_y}" r="6.2" fill="{c1bg}" stroke="{c1}" stroke-width="1.2"/>')
    net_svg = []
    nxs = [466, 502, 538, 574, 610]
    nys = [22, 46]
    for ry in nys:
        net_svg.append(f'<line x1="{nxs[0]}" y1="{ry}" x2="{nxs[-1]}" y2="{ry}" stroke="{c2}" stroke-width="1.8"/>')
    for x in nxs:
        net_svg.append(f'<line x1="{x}" y1="{nys[0]}" x2="{x}" y2="{nys[1]}" stroke="{c2}" stroke-width="1.8"/>')
    for ry in nys:
        for x in nxs:
            net_svg.append(f'<circle cx="{x}" cy="{ry}" r="6.2" fill="{c2bg}" stroke="{c2}" stroke-width="1.2"/>')
    lbl_chain = "鏈狀聚合物（熱塑性）" if mode == "teacher" else "＿＿聚合物（＿＿性）"
    lbl_net = "網狀聚合物（熱固性）" if mode == "teacher" else "＿＿聚合物（＿＿性）"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 76" width="100%" height="74">
        <defs>
          <marker id="arrP" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{mut}"/>
          </marker>
        </defs>
        <rect x="4" y="4" width="98" height="68" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="1"/>
        {m_svg}
        <text x="53" y="65" text-anchor="middle" font-size="9" font-weight="700" fill="{ink}">小分子（單體）</text>
        <line x1="106" y1="36" x2="160" y2="36" stroke="{mut}" stroke-width="1.5" marker-end="url(#arrP)"/>
        <text x="133" y="29" text-anchor="middle" font-size="8.8" font-weight="700" fill="{ink}">聚合反應</text>
        <rect x="166" y="4" width="200" height="68" rx="5" fill="{c1bg}" stroke="{c1}" stroke-width="1.1"/>
        {''.join(chain_svg)}
        <text x="266" y="65" text-anchor="middle" font-size="9.4" font-weight="800" fill="{c_fill}">{lbl_chain}</text>
        <text x="396" y="41" text-anchor="middle" font-size="10.5" font-weight="800" fill="{mut}">VS</text>
        <rect x="426" y="4" width="260" height="68" rx="5" fill="{c2bg}" stroke="{c2}" stroke-width="1.1"/>
        {''.join(net_svg)}
        <text x="556" y="65" text-anchor="middle" font-size="9.4" font-weight="800" fill="{c_fill}">{lbl_net}</text>
      </svg>
    </div>'''


def svg_disp_vs_dist(p: dict, mode: str) -> str:
    c1, c2, ink, mut = p["primary"], p["accent"], p["ink"], p["muted"]
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 58" width="100%" height="54">
        <defs>
          <marker id="arrD" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <rect x="4" y="3" width="682" height="52" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="1"/>
        <path d="M 60,39 Q 130,6 200,26 T 340,39" fill="none" stroke="{c2}" stroke-width="1.9" stroke-dasharray="5,3"/>
        <text x="196" y="16" text-anchor="middle" font-size="9.2" font-weight="700" fill="{c2}">路徑長（實際走過的總長，無方向）</text>
        <line x1="65" y1="39" x2="332" y2="39" stroke="{c1}" stroke-width="2.2" marker-end="url(#arrD)"/>
        <text x="198" y="52" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c1}">位移 Δx ＝ 終點位置 － 起點位置（有方向）</text>
        <circle cx="60" cy="39" r="4" fill="{ink}"/>
        <text x="46" y="43" text-anchor="end" font-size="9.6" font-weight="800" fill="{ink}">起點 A</text>
        <circle cx="340" cy="39" r="4" fill="{ink}"/>
        <text x="350" y="43" font-size="9.6" font-weight="800" fill="{ink}">終點 B</text>
        <line x1="412" y1="10" x2="412" y2="48" stroke="#CBD5E1" stroke-width="1"/>
        <text x="426" y="25" font-size="9.4" font-weight="800" fill="{ink}">▸ 必記關係：</text>
        <text x="426" y="43" font-size="9.4" font-weight="700" fill="{c1}">路徑長 ≧ 位移大小</text>
        <text x="534" y="43" font-size="8.5" fill="{mut}">（單向直線才相等）</text>
      </svg>
    </div>'''


def svg_ticker_tape(p: dict, mode: str) -> str:
    c1, ink, mut, ans = p["primary"], p["ink"], p["muted"], p["ans"]
    c_fill = ans if mode == "teacher" else ink
    strips = [
        ("① 等速度運動" if mode == "teacher" else "① ＿＿＿＿運動", "點距相等", [85, 142, 199, 256, 313, 370]),
        ("② 加速運動" if mode == "teacher" else "② ＿＿運動", "點距愈來愈大", [68, 154, 224, 280, 322, 352, 372]),
        ("③ 減速運動" if mode == "teacher" else "③ ＿＿運動", "點距愈來愈小", [72, 92, 122, 164, 220, 290, 372]),
    ]
    rows_svg = []
    ys = [24, 57, 90]
    for idx, (label, desc, xs) in enumerate(strips):
        y = ys[idx]
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{ink}"/>' for x in xs)
        rows_svg.append(f'''
          <rect x="44" y="{y-10}" width="350" height="20" rx="2" fill="#F8FAFC" stroke="#64748B" stroke-width="0.9"/>
          {dots}
          <line x1="402" y1="{y}" x2="438" y2="{y}" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrT)"/>
          <text x="448" y="{y-1}" font-size="9.6" font-weight="800" fill="{c_fill}">{label}</text>
          <text x="448" y="{y+10}" font-size="8.2" fill="{mut}">（{desc}）</text>
        ''')
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 108" width="100%" height="104">
        <defs>
          <marker id="arrT" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
            <path d="M0,1 L9,5 L0,9 z" fill="{c1}"/>
          </marker>
        </defs>
        <text x="44" y="10" font-size="8.4" font-weight="700" fill="{mut}">後打（較晚）</text>
        <text x="394" y="10" text-anchor="end" font-size="8.4" font-weight="700" fill="{mut}">先打（最早）</text>
        <text x="420" y="10" text-anchor="middle" font-size="8.4" font-weight="700" fill="{c1}">拉動方向</text>
        {''.join(rows_svg)}
      </svg>
    </div>'''


def svg_motion_three_graphs(p: dict, mode: str) -> str:
    c1, c2, ink, mut, ans = p["primary"], p["accent"], p["ink"], p["muted"], p["ans"]
    fill_pos = p["fill_pos"]
    c_fill = ans if mode == "teacher" else ink

    def axes(ox, oy, w, h, yl, xl="t"):
        return f'''
          <line x1="{ox}" y1="{oy}" x2="{ox+w}" y2="{oy}" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrG)"/>
          <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-h}" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrG)"/>
          <text x="{ox-4}" y="{oy-h+3}" text-anchor="end" font-size="9" font-weight="700" fill="{ink}">{yl}</text>
          <text x="{ox+w+2}" y="{oy+3}" font-size="9" font-weight="700" fill="{ink}">{xl}</text>
        '''

    t_area = "面積＝位移" if mode == "teacher" else "面積＝＿＿"
    t_g = fmt_svg("g＝9.8 m/s²") if mode == "teacher" else fmt_svg("g＝＿＿ m/s²")
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 158" width="100%" height="152">
        <defs>
          <marker id="arrG" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M0,1 L8,5 L0,9 z" fill="{ink}"/>
          </marker>
        </defs>
        <rect x="4" y="3" width="682" height="72" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="0.9"/>
        <rect x="4" y="3" width="110" height="72" rx="5" fill="{p['primary_soft']}" stroke="{c1}" stroke-width="0.9"/>
        <text x="59" y="28" text-anchor="middle" font-size="10.2" font-weight="800" fill="{p['primary_dark']}">等速度運動</text>
        <text x="59" y="44" text-anchor="middle" font-size="8.4" fill="{mut}">合力 ＝ 0</text>
        <text x="59" y="58" text-anchor="middle" font-size="8.4" fill="{mut}">速度不變 (Δv＝0)</text>

        {axes(148, 62, 118, 46, "x")}
        <line x1="148" y1="52" x2="254" y2="19" stroke="{c1}" stroke-width="2"/>
        <text x="206" y="72" text-anchor="middle" font-size="8.2" font-weight="700" fill="{c1}">斜直線（斜率＝v）</text>

        {axes(330, 62, 118, 46, "v")}
        <rect x="330" y="32" width="98" height="30" fill="{fill_pos}"/>
        <line x1="330" y1="32" x2="428" y2="32" stroke="{c1}" stroke-width="2"/>
        <text x="379" y="50" text-anchor="middle" font-size="8.6" font-weight="800" fill="{c_fill}">{t_area}</text>
        <text x="388" y="72" text-anchor="middle" font-size="8.2" font-weight="700" fill="{c1}">水平線（v 固定）</text>

        {axes(512, 62, 118, 46, "a")}
        <line x1="512" y1="62" x2="616" y2="62" stroke="{c2}" stroke-width="2.8"/>
        <text x="564" y="52" text-anchor="middle" font-size="8.8" font-weight="800" fill="{c2}">a ＝ 0</text>
        <text x="570" y="72" text-anchor="middle" font-size="8.2" fill="{mut}">貼在時間軸上</text>

        <rect x="4" y="81" width="682" height="74" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="0.9"/>
        <rect x="4" y="81" width="110" height="74" rx="5" fill="{p['accent_soft']}" stroke="{c2}" stroke-width="0.9"/>
        <text x="59" y="104" text-anchor="middle" font-size="10" font-weight="800" fill="{ink}">等加速度運動</text>
        <text x="59" y="118" text-anchor="middle" font-size="8.8" font-weight="700" fill="{c2}">（例：自由落體）</text>
        <text x="59" y="133" text-anchor="middle" font-size="8.2" fill="{mut}">{fmt_svg("受定力・v₀＝0 落下")}</text>

        {axes(148, 142, 128, 48, "v")}
        <polygon points="148,142 256,142 256,99" fill="{fill_pos}"/>
        <line x1="148" y1="142" x2="256" y2="99" stroke="{c1}" stroke-width="2"/>
        <text x="222" y="133" text-anchor="middle" font-size="8.4" font-weight="800" fill="{c_fill}">{t_area}</text>
        <text x="210" y="152" text-anchor="middle" font-size="8.2" font-weight="700" fill="{c1}">斜直線（斜率＝a）</text>

        {axes(338, 142, 118, 48, "a")}
        <line x1="338" y1="111" x2="442" y2="111" stroke="{c2}" stroke-width="2.1"/>
        <text x="390" y="104" text-anchor="middle" font-size="8.6" font-weight="800" fill="{c_fill}">{t_g}</text>
        <text x="396" y="152" text-anchor="middle" font-size="8.2" font-weight="700" fill="{c2}">水平線（a 固定不變）</text>

        <rect x="484" y="88" width="194" height="60" rx="5" fill="{p['box_bg']}" stroke="#CBD5E1" stroke-width="0.8"/>
        <text x="493" y="103" font-size="9" font-weight="800" fill="{ink}">▸ 自由落體 108 課綱核心</text>
        <text x="493" y="118" font-size="8.4" fill="{ink}">• 只受重力，每秒速度增 9.8 m/s</text>
        <text x="493" y="132" font-size="8.4" fill="{ink}">• 真空中輕重物體同時落地</text>
        <text x="493" y="144" font-size="8" fill="{mut}">（不考三大代數公式與鉛直上拋）</text>
      </svg>
    </div>'''


def svg_shuttle_run(p: dict, mode: str) -> str:
    c1, c2, ink, mut, ans = p["primary"], p["accent"], p["ink"], p["muted"], p["ans"]
    pos_fill, neg_fill = p["fill_pos"], p["fill_neg"]
    c_fill = ans if mode == "teacher" else ink
    t_turn1 = "折返點" if mode == "teacher" else "＿＿點"
    t_turn2 = "v=0 折返" if mode == "teacher" else "v=0 ＿＿"
    return f'''
    <div class="svg-wrap">
      <svg viewBox="0 0 690 120" width="100%" height="114">
        <defs>
          <marker id="arrSh" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M0,1 L8,5 L0,9 z" fill="{ink}"/>
          </marker>
          <marker id="arrUp" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M0,1 L8,5 L0,9 z" fill="{c1}"/>
          </marker>
          <marker id="arrDn" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M0,1 L8,5 L0,9 z" fill="{c2}"/>
          </marker>
        </defs>
        <rect x="4" y="4" width="112" height="112" rx="5" fill="{p['box_bg']}" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="60" y="18" text-anchor="middle" font-size="9.2" font-weight="800" fill="{ink}">折返跑路線</text>
        <line x1="18" y1="28" x2="102" y2="28" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="3,2"/>
        <line x1="18" y1="96" x2="102" y2="96" stroke="#94A3B8" stroke-width="0.9" stroke-dasharray="3,2"/>
        <line x1="35" y1="92" x2="35" y2="34" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrUp)"/>
        <line x1="47" y1="32" x2="47" y2="90" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrDn)"/>
        <text x="41" y="109" text-anchor="middle" font-size="8.2" font-weight="700" fill="{mut}">第 1 趟</text>
        <line x1="73" y1="92" x2="73" y2="34" stroke="{c1}" stroke-width="1.5" marker-end="url(#arrUp)"/>
        <line x1="85" y1="32" x2="85" y2="90" stroke="{c2}" stroke-width="1.5" marker-end="url(#arrDn)"/>
        <text x="79" y="109" text-anchor="middle" font-size="8.2" font-weight="700" fill="{mut}">第 2 趟</text>

        <rect x="124" y="4" width="272" height="112" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="260" y="18" text-anchor="middle" font-size="9.4" font-weight="800" fill="{c1}">x-t 圖：看「尖峰轉折」</text>
        <line x1="152" y1="98" x2="378" y2="98" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrSh)"/>
        <line x1="152" y1="98" x2="152" y2="28" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrSh)"/>
        <text x="146" y="34" text-anchor="end" font-size="8.8" font-weight="700" fill="{ink}">x</text>
        <text x="382" y="101" font-size="8.8" font-weight="700" fill="{ink}">t</text>
        <polyline points="152,98 204,40 256,98 308,40 360,98" fill="none" stroke="{c1}" stroke-width="2"/>
        <circle cx="204" cy="40" r="3.2" fill="{c_fill}"/>
        <circle cx="308" cy="40" r="3.2" fill="{c_fill}"/>
        <text x="204" y="32" text-anchor="middle" font-size="8.4" font-weight="800" fill="{c_fill}">{t_turn1}</text>
        <text x="308" y="32" text-anchor="middle" font-size="8.4" font-weight="800" fill="{c_fill}">{t_turn1}</text>
        <text x="260" y="110" text-anchor="middle" font-size="8" fill="{mut}">回到起點 x＝0（1 趟位移＝0）</text>

        <rect x="404" y="4" width="282" height="112" rx="5" fill="#fff" stroke="#CBD5E1" stroke-width="0.9"/>
        <text x="545" y="18" text-anchor="middle" font-size="9.4" font-weight="800" fill="{c2}">v-t 圖：看「穿越時間軸」</text>
        <line x1="430" y1="64" x2="668" y2="64" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrSh)"/>
        <line x1="430" y1="106" x2="430" y2="26" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrSh)"/>
        <text x="424" y="32" text-anchor="end" font-size="8.8" font-weight="700" fill="{ink}">v</text>
        <text x="672" y="67" font-size="8.8" font-weight="700" fill="{ink}">t</text>
        <polygon points="430,64 456,34 482,64" fill="{pos_fill}"/>
        <polygon points="482,64 508,94 534,64" fill="{neg_fill}"/>
        <polygon points="534,64 560,34 586,64" fill="{pos_fill}"/>
        <polygon points="586,64 612,94 638,64" fill="{neg_fill}"/>
        <polyline points="430,64 456,34 482,64 508,94 534,64 560,34 586,64 612,94 638,64" fill="none" stroke="{c2}" stroke-width="1.9"/>
        <text x="456" y="57" text-anchor="middle" font-size="8.2" font-weight="800" fill="{c1}">去(+)</text>
        <text x="508" y="80" text-anchor="middle" font-size="8.2" font-weight="800" fill="{c2}">回(-)</text>
        <text x="560" y="57" text-anchor="middle" font-size="8.2" font-weight="800" fill="{c1}">去(+)</text>
        <text x="612" y="80" text-anchor="middle" font-size="8.2" font-weight="800" fill="{c2}">回(-)</text>
        <circle cx="482" cy="64" r="3" fill="{c_fill}"/>
        <circle cx="586" cy="64" r="3" fill="{c_fill}"/>
        <text x="502" y="37" font-size="8" font-weight="800" fill="{c_fill}">{t_turn2}</text>
        <line x1="499" y1="40" x2="484" y2="60" stroke="{c_fill}" stroke-width="0.8" stroke-dasharray="2,2"/>
      </svg>
    </div>'''


def svg_same_shape_graph(kind: str, p: dict, mode: str) -> str:
    c = p["primary"] if kind == "x" else p["accent"]
    ink = p["ink"]
    yl = "位置 x" if kind == "x" else "速度 v"
    return f'''
      <svg viewBox="0 0 210 100" width="100%" height="88">
        <defs>
          <marker id="arrK{kind}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
            <path d="M0,1 L8,5 L0,9 z" fill="{ink}"/>
          </marker>
        </defs>
        <line x1="32" y1="84" x2="196" y2="84" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrK{kind})"/>
        <line x1="32" y1="84" x2="32" y2="12" stroke="{ink}" stroke-width="1.2" marker-end="url(#arrK{kind})"/>
        <text x="36" y="14" font-size="9.2" font-weight="800" fill="{ink}">{yl}</text>
        <text x="192" y="96" text-anchor="end" font-size="8.8" font-weight="700" fill="{ink}">時間 t</text>
        <line x1="80" y1="24" x2="80" y2="84" stroke="#CBD5E1" stroke-width="0.8" stroke-dasharray="3,2"/>
        <line x1="132" y1="24" x2="132" y2="84" stroke="#CBD5E1" stroke-width="0.8" stroke-dasharray="3,2"/>
        <polyline points="32,64 80,24 132,24 184,66" fill="none" stroke="{c}" stroke-width="2.2"/>
        <circle cx="56" cy="44" r="8.5" fill="#fff" stroke="{c}" stroke-width="1.1"/>
        <text x="56" y="47.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c}">1</text>
        <circle cx="106" cy="24" r="8.5" fill="#fff" stroke="{c}" stroke-width="1.1"/>
        <text x="106" y="27.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c}">2</text>
        <circle cx="158" cy="45" r="8.5" fill="#fff" stroke="{c}" stroke-width="1.1"/>
        <text x="158" y="48.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="{c}">3</text>
      </svg>'''


# ==============================================================================
# CAP PAST EXAM SLIDE RENDERER (100% Original Official CAP Figures!)
# ==============================================================================

def render_cap_slide(slide_num: int, q: dict, p: dict, mode: str) -> str:
    b = lambda ans, w=2.2: blk(ans, mode, w)
    fig_name = q.get("figure")
    fig_layout = q.get("figure_layout", "side")
    img_cls = "cap-fig bw" if mode == "student" else "cap-fig"

    stem_html = fmt_sci(q["stem"]).replace("\n", "<br>")
    key_q_html = fmt_sci(q["key_question"])
    key_a_html = fmt_sci(q["key_answer"])

    table_html = ""
    if q.get("table"):
        tbl = q["table"]
        ths = "".join(f"<th>{fmt_sci(h)}</th>" for h in tbl["headers"])
        rows_html = []
        hl = tbl.get("highlight_row")
        for r_idx, r in enumerate(tbl["rows"]):
            cls = ' class="highlight-row"' if (mode == "teacher" and hl == r_idx) else ""
            tds = "".join(f"<td>{fmt_sci(c)}</td>" for c in r)
            rows_html.append(f"<tr{cls}>{tds}</tr>")
        table_html = f'<table class="tbl" style="width:94%;margin:1px auto;"><thead><tr>{ths}</tr></thead><tbody>{"".join(rows_html)}</tbody></table>'

    opts = q.get("options") or []
    opts_html = ""
    if opts:
        max_opt_len = max(len(o) for o in opts)
        if max_opt_len <= 9 and fig_layout not in ("side_wide",):
            opt_cls = "cap-opts four-col"
        elif max_opt_len <= 18 and fig_layout in (None, "below"):
            opt_cls = "cap-opts"
        else:
            opt_cls = "cap-opts one-col"
        opts_html = f'<div class="{opt_cls}">' + "".join(f"<div>{fmt_sci(o)}</div>" for o in opts) + "</div>"

    if fig_name:
        fig_uri = (FIG_DIR / fig_name).resolve().as_uri()
        if fig_layout == "below_options":
            # Official graphic options (A)(B)(C)(D) right below stem (e.g. CAP 109 Q24)
            body_main = f'''
            <div class="cap-stem">{stem_html}</div>
            <div class="cap-fig-box" style="padding:3px 6px;">
              <img class="{img_cls} cap-fig-opts" src="{fig_uri}" style="max-height:112px;">
            </div>'''
        elif fig_layout == "below":
            # Wide figure below stem + options below figure (e.g. CAP 109 Q29)
            body_main = f'''
            <div class="cap-stem">{stem_html}</div>
            <div class="cap-fig-box" style="padding:2px 6px;">
              <img class="{img_cls} cap-fig-below" src="{fig_uri}" style="max-height:92px;">
            </div>
            {opts_html}'''
        elif fig_layout == "side_wide":
            # Wide figure on right (e.g. CAP 114 Q21, CAP 106 Q51)
            body_main = f'''
            <div style="display:grid;grid-template-columns:1.12fr 1.08fr;gap:7px;align-items:center;">
              <div>
                <div class="cap-stem">{stem_html}</div>
                {opts_html}
              </div>
              <div class="cap-fig-box">
                <img class="{img_cls}" src="{fig_uri}" style="max-height:132px;">
              </div>
            </div>'''
        else:
            # Standard side-by-side figure on right
            body_main = f'''
            <div style="display:grid;grid-template-columns:1.32fr 0.92fr;gap:8px;align-items:center;">
              <div>
                <div class="cap-stem">{stem_html}</div>
                {opts_html}
              </div>
              <div class="cap-fig-box">
                <img class="{img_cls}" src="{fig_uri}" style="max-height:134px;">
              </div>
            </div>'''
    else:
        body_main = f'''
        <div class="cap-stem">{stem_html}</div>
        {table_html}
        {opts_html}'''

    return f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left">
          <span class="slide-num">{slide_num:02d}</span>
          <span class="slide-title">{q['year']} 年國中教育會考自然科｜{fmt_sci(q['topic'])}</span>
        </div>
        <div class="slide-hdr-right">
          <span class="badge-tag">第 {q['number']} 題</span>
          <span class="hdr-ans">答案：{b(q['answer'], 2.2)}</span>
        </div>
      </div>
      <div class="slide-content">
        {body_main}
        {think_box("解題關鍵", key_q_html, key_a_html, mode)}
      </div>
    </div>'''


# ==============================================================================
# TEACHING SLIDES FOR BOTH UNITS (6 Slides = 2 A4 Pages Each)
# ==============================================================================

def build_chem_teaching_slides(mode: str) -> list:
    p = get_palette(mode, "chem")
    b = lambda ans, w=3.8: blk(ans, mode, w)

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">有機化學｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {svg_concept_map("有機化學", [
            ("① 辨別物質", "看組成與例外", "有機化合物必含碳（C）", "CO、CO₂、碳酸鹽雖含碳，卻屬無機化合物"),
            ("② 四大常見類", "認識生活代表", "烷類（烴）、醇類、有機酸、酯類", "甲烷燃料、乙醇殺菌、乙酸食醋、酯類果香"),
            ("③ 兩大反應", "看條件與產物", "酯化生成酯＋水；皂化製成肥皂＋甘油", "濃硫酸催化酯化；酒精助溶、食鹽水鹽析製肥皂"),
            ("④ 塑膠與材料", "看微觀結構", "單體聚合形成鏈狀／網狀聚合物", "熱塑性（鏈狀）可回收；熱固性（網狀）不可熔"),
        ], p, mode, "chem")}
        {think_box("先想想", "甲烷（CH<sub>4</sub>）和二氧化碳（CO<sub>2</sub>）都含碳，只看有沒有「碳」，能分出有機與無機嗎？", "不能。甲烷是有機化合物；二氧化碳屬於「碳的氧化物」，是含碳的無機化合物。", mode)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">含碳就一定是有機化合物嗎？</span></div>
        <span class="badge-tag">定義與分類</span>
      </div>
      <div class="slide-content">
        <div class="lead-line">有機化合物一定含有 {b("碳（C）", 4.0)}，但含碳的物質 {b("不一定", 3.8)} 是有機化合物。（簡易加熱：糖／麵粉焦黑，食鹽仍白）</div>
        {svg_chem_classify_flow(p, mode)}
        <table class="tbl">
          <thead>
            <tr><th style="width:24%">物質</th><th style="width:44%">組成線索</th><th style="width:32%">分類</th></tr>
          </thead>
          <tbody>
            <tr><td>石墨（C）</td><td>只由碳一種元素組成</td><td>{b("元素（非化合物）", 6.6)}</td></tr>
            <tr><td>二氧化碳（CO<sub>2</sub>）</td><td>碳的氧化物（四大例外）</td><td>{b("無機化合物", 5.6)}</td></tr>
            <tr><td>碳酸鈣（CaCO<sub>3</sub>）</td><td>碳酸鹽類（四大例外）</td><td>{b("無機化合物", 5.6)}</td></tr>
            <tr><td>甲烷（CH<sub>4</sub>）</td><td>由碳、氫兩種元素組成</td><td>{b("有機化合物", 5.6)}</td></tr>
          </tbody>
        </table>
        {think_box("換你判斷", "有人說「有機化合物一定含氧（O）」，請從上表舉一個反例！", "甲烷（CH<sub>4</sub>）只含碳和氫、不含氧，但仍屬於有機化合物。", mode)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">生活中常見的四類有機化合物</span></div>
        <span class="badge-tag">四大常見類</span>
      </div>
      <div class="slide-content">
        <table class="tbl">
          <thead>
            <tr><th style="width:14%">類別</th><th style="width:24%">組成與性質重點</th><th style="width:23%">常見代表物質</th><th style="width:39%">生活應用與會考關鍵</th></tr>
          </thead>
          <tbody>
            <tr><td><b>烷類（烴）</b></td><td>只含 {b("碳、氫", 3.2)}；難溶於水</td><td>甲烷 CH<sub>4</sub>、丙烷、丁烷</td><td class="left">天然氣主成分為 {b("甲烷", 2.8)}；桶裝瓦斯為丙烷、丁烷。</td></tr>
            <tr><td><b>醇類</b></td><td>水溶液呈 {b("中性", 2.8)}、非電解質</td><td>乙醇 C<sub>2</sub>H<sub>5</sub>OH、甲醇</td><td class="left">俗稱酒精，{b("75%", 2.5)} 殺菌效果佳；甲醇有劇毒。</td></tr>
            <tr><td><b>有機酸</b></td><td>水溶液呈 {b("弱酸性", 3.4)}、弱電解質</td><td>乙酸 CH<sub>3</sub>COOH、甲酸</td><td class="left">俗稱醋酸（食醋 3～5%）；使藍石蕊試紙變紅。</td></tr>
            <tr><td><b>酯類</b></td><td>{b("不溶於水", 3.8)}、密度比水小</td><td>乙酸乙酯、動植物油脂</td><td class="left">水果天然香氣來源；動植物 {b("油脂", 2.8)} 亦屬大分子酯。</td></tr>
          </tbody>
        </table>
        <div class="note-strip"><b>會考易錯對比：</b>乙醇與乙酸都含 C、H、O，但乙醇水溶液呈<b>中性</b>（不導電），乙酸才呈<b>弱酸性</b>（可導電）！</div>
        {think_box("觀念檢核", "甲烷完全燃燒會產生哪兩種物質？氧氣不足時為什麼很危險？", "完全燃燒產生二氧化碳（CO<sub>2</sub>）與水（H<sub>2</sub>O）；氧氣不足會產生劇毒的一氧化碳（CO）。", mode)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">酯化反應｜花果香味怎麼來？</span></div>
        <span class="badge-tag">酯化反應</span>
      </div>
      <div class="slide-content">
        {svg_ester_textbook_flow(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 反應條件必考 2 重點</div>
            <ul class="bullet-list">
              <li><b>濃硫酸</b>擔任 {b("催化劑", 3.6)}，加快反應速率。</li>
              <li>乙醇易燃，須採 {b("隔水加熱", 4.0)}，避免明火。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ 產物「酯」的 3 大特徵</div>
            <ul class="bullet-list">
              <li>{b("不溶於水", 3.8)} 且密度比水 {b("小", 2.0)} → 浮上層。</li>
              <li>具 {b("花果香味", 3.8)}；口訣：甲酸＋乙醇→{b("甲酸乙酯", 3.8)}。</li>
            </ul>
          </div>
        </div>
        {think_box("想一想", "若酯化反應「沒有加濃硫酸」，其他條件相同，反應還能發生嗎？短時間產量如何？", "仍可發生，但反應速率很慢，因此短時間內產生的酯會明顯較少。", mode)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">皂化反應與肥皂去污原理</span></div>
        <span class="badge-tag">皂化與清潔</span>
      </div>
      <div class="slide-content">
        {svg_soap_textbook_flow(p, mode)}
        <div class="lead-line" style="font-size:8.4pt;">
          ① <b>酒精</b>是 {b("助溶劑", 3.4)}（非催化劑，幫助油鹼混合）　② <b>飽和食鹽水</b>降低肥皂溶解度使肥皂析出，稱 {b("鹽析", 3.0)}
        </div>
        {think_box("會考追問", "酯化與皂化都會用到「乙醇（酒精）」，兩者中乙醇扮演的角色有什麼不同？", "酯化反應中乙醇是「反應物」；皂化反應中乙醇是「助溶劑」（不直接變成肥皂）。", mode)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">聚合物與常見塑膠</span></div>
        <span class="badge-tag">聚合物材料</span>
      </div>
      <div class="slide-content">
        {svg_polymer_structure(p, mode)}
        <table class="tbl">
          <thead>
            <tr><th style="width:16%">分類</th><th style="width:23%">類型</th><th style="width:33%">特性與受熱表現</th><th style="width:28%">生活常見代表</th></tr>
          </thead>
          <tbody>
            <tr><td rowspan="2"><b>依來源</b></td><td>{b("天然聚合物", 4.6)}</td><td class="left">自然界生物體內生成</td><td class="left">澱粉、纖維素、蛋白質</td></tr>
            <tr><td>{b("合成聚合物", 4.6)}</td><td class="left">人工以石化小分子聚合</td><td class="left">塑膠（PE、PP、PET）</td></tr>
            <tr><td rowspan="2"><b>依結構</b></td><td>鏈狀（熱塑性）</td><td class="left">加熱 {b("會軟化熔化", 4.4)}、<b>可回收</b></td><td class="left">PE 袋、PP 容器、PET 瓶</td></tr>
            <tr><td>網狀（熱固性）</td><td class="left">加熱 {b("不熔化", 3.2)}、不可熔化回收</td><td class="left">輪胎、電木、尿素樹脂</td></tr>
          </tbody>
        </table>
        {think_box("易錯提醒", "葡萄糖、胺基酸和水，屬於聚合物嗎？為什麼？", "不是！葡萄糖（澱粉的單體）和胺基酸（蛋白質的單體）都是「小分子」，不是聚合物。", mode)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]


def build_phys_teaching_slides(mode: str) -> list:
    p = get_palette(mode, "phys")
    b = lambda ans, w=3.8: blk(ans, mode, w)

    s01 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">01</span><span class="slide-title">直線運動｜全單元架構總覽</span></div>
        <span class="badge-tag">單元概念圖</span>
      </div>
      <div class="slide-content">
        {svg_concept_map("直線運動", [
            ("① 位置與位移", "起終點 vs 軌跡", "位移有方向（Δx＝x₂－x₁）；路徑長看總長", "單向直線運動時，位移大小才等於路徑長"),
            ("② 速度與速率", "某段 vs 瞬間", "平均看某段時間；瞬時看某個時間點", "速度配位移（有方向）；速率配路徑長（無方向）"),
            ("③ 加速度與紙帶", "看速度怎麼變", "a＝Δv／Δt；同向加速、反向減速", "打點計時器紙帶：點距相等→等速；漸寬→加速"),
            ("④ 運動圖形判讀", "108 課綱核心", "x-t 斜率＝速度；v-t 斜率＝加速度、面積＝位移", "必殺折返跑與三段折線對照（不背三大公式）"),
        ], p, mode, "phys")}
        {think_box("先想想", "小明沿 400 公尺操場跑完剛好一圈回到起點，他的「路徑長」和「位移」各是多少？", "路徑長＝400 公尺；因為起點與終點重合，位移＝0 公尺！", mode)}
      </div>
    </div>'''

    s02 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">02</span><span class="slide-title">位移 vs 路徑長・速度 vs 速率</span></div>
        <span class="badge-tag">核心名詞</span>
      </div>
      <div class="slide-content">
        {svg_disp_vs_dist(p, mode)}
        <table class="tbl">
          <thead>
            <tr><th style="width:14%">比較對象</th><th style="width:26%">有方向（向量）</th><th style="width:27%">無方向（純量）</th><th style="width:33%">時間意義（口訣）</th></tr>
          </thead>
          <tbody>
            <tr><td><b>位置變化</b></td><td>{b("位移", 3.0)}（Δx＝x<sub>2</sub>－x<sub>1</sub>）</td><td>{b("路徑長", 3.6)}（總軌跡長）</td><td class="left">折返時位移抵消，路徑長累加</td></tr>
            <tr><td><b>某段時間</b></td><td style="white-space:nowrap;">平均速度＝{b("位移", 2.6)}／時間</td><td style="white-space:nowrap;">平均速率＝{b("路徑長", 3.0)}／時間</td><td class="left">看「<b>某段時間</b>」內的整體快慢</td></tr>
            <tr><td><b>某個瞬間</b></td><td>{b("瞬時速度", 4.0)}</td><td>{b("瞬時速率", 4.0)}</td><td class="left">看「<b>某個時間點</b>」的快慢（時速表）</td></tr>
          </tbody>
        </table>
        {think_box("換你判斷", "112 會考概念：400 公尺田徑賽跑中，最先跑完一圈的選手，一定是「平均速率」還是「平均速度」最大？", "一定是「平均速率」最大！因為每人路徑長皆為 400 m、時間最短者平均速率最大；環形跑道位移近乎 0。", mode)}
      </div>
    </div>'''

    s03 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">03</span><span class="slide-title">加速度與打點計時器紙帶</span></div>
        <span class="badge-tag">加速度判讀</span>
      </div>
      <div class="slide-content">
        <div class="two-col-64">
          <div class="lead-line" style="font-size:8.5pt;">
            平均加速度 <b>a＝(v<sub>2</sub>－v<sub>1</sub>)／Δt</b>（m/s<sup>2</sup>）｜單位時間速度變化量
          </div>
          <div class="card-soft" style="padding:3px 7px;font-size:8.3pt;">
            • v、a 同向 → {b("加速", 2.8)}　• v、a 反向 → {b("減速", 2.8)}
          </div>
        </div>
        {svg_ticker_tape(p, mode)}
        <div class="note-strip"><b>紙帶口訣：</b>每格時間間隔固定，點距愈大速度愈快；若相鄰點距「等量增加」，即為<b>等加速度運動</b>！</div>
        {think_box("易錯提醒", "加速度是「負值（a ＜ 0）」，就一定代表物體在「減速」嗎？", "不一定！若物體原本向負方向運動（v ＜ 0）且 a ＜ 0，兩者「同方向」，反而會愈來愈快（反向加速）！", mode)}
      </div>
    </div>'''

    s04 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">04</span><span class="slide-title">等速度 vs 等加速度（含自由落體）</span></div>
        <span class="badge-tag">三圖對照</span>
      </div>
      <div class="slide-content">
        {svg_motion_three_graphs(p, mode)}
        <div class="lead-line" style="font-size:8.5pt;">
          ▸ <b>看圖鐵則：</b><b>x-t 圖</b>斜率＝{b("速度", 2.8)}；<b>v-t 圖</b>斜率＝{b("加速度", 3.4)}，與時間軸圍成面積＝{b("位移", 2.8)}。
        </div>
        {think_box("108 課綱必考", "鐵球和羽毛在「真空管」中同時由靜止釋放，哪一個先落地？為什麼？", "同時落地！真空中沒有空氣阻力，兩者重力加速度皆為 g（9.8 m/s<sup>2</sup>），落下快慢與質量無關。", mode)}
      </div>
    </div>'''

    s05 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">05</span><span class="slide-title">圖形考題（一）折返跑怎麼看？</span></div>
        <span class="badge-tag">必考折返圖</span>
      </div>
      <div class="slide-content">
        {svg_shuttle_run(p, mode)}
        <div class="two-col">
          <div class="card">
            <div class="card-title">▸ 怎麼找「折返」的瞬間？</div>
            <ul class="bullet-list">
              <li><b>x-t 圖</b>：由上升變下降的 {b("轉折點", 3.4)}。</li>
              <li><b>v-t 圖</b>：穿越時間軸（{b("v＝0", 2.6)} 且變號）。</li>
            </ul>
          </div>
          <div class="card">
            <div class="card-title">▸ v-t 圖怎麼算位移與路徑長？</div>
            <ul class="bullet-list">
              <li><b>總位移</b>＝上方面積 {b("減（－）", 3.4)} 下方面積。</li>
              <li><b>總路徑長</b>＝上方面積 {b("加（＋）", 3.4)} 下方面積。</li>
            </ul>
          </div>
        </div>
        {think_box("破除迷思", "在 v-t 圖中，線段從最高點「往下斜」但仍在時間軸上方（v ＞ 0），這時已經折返了嗎？", "還沒！只要 v ＞ 0 就還在向正方向「減速前進」；必須穿越 t 軸變負值才真正折返！", mode)}
      </div>
    </div>'''

    s06 = f'''
    <div class="slide">
      <div class="slide-hdr">
        <div class="slide-hdr-left"><span class="slide-num">06</span><span class="slide-title">圖形考題（二）長得一樣，意思完全不同！</span></div>
        <span class="badge-tag">終極陷阱對照</span>
      </div>
      <div class="slide-content">
        <div class="two-col">
          <div class="card" style="padding:3.5px 6px;">
            <div class="card-title">左圖：位置－時間（x-t 圖）</div>
            <div style="display:grid;grid-template-columns:1.15fr 0.95fr;gap:3px;align-items:center;">
              {svg_same_shape_graph("x", p, mode)}
              <div style="font-size:8.4pt;line-height:1.75;">
                <b>①</b> {b("等速度前進", 4.8)}<br>
                <b>②</b> {b("靜止不動", 4.8)}<br>
                <b>③</b> {b("等速度折返", 4.8)}
              </div>
            </div>
          </div>
          <div class="card" style="padding:3.5px 6px;">
            <div class="card-title">右圖：速度－時間（v-t 圖）</div>
            <div style="display:grid;grid-template-columns:1.15fr 0.95fr;gap:3px;align-items:center;">
              {svg_same_shape_graph("v", p, mode)}
              <div style="font-size:8.4pt;line-height:1.75;">
                <b>①</b> {b("等加速前進", 4.8)}<br>
                <b>②</b> {b("等速度前進", 4.8)}<br>
                <b>③</b> {b("等減速前進", 4.8)}
              </div>
            </div>
          </div>
        </div>
        <div class="note-strip">
          <b>v-t 面積算位移（長方形／三角形／梯形）：</b>由靜止等加速 4 秒達 12 m/s，再等速 3 秒 → 位移＝{b("24", 2.0)}＋{b("36", 2.0)}＝{b("60", 2.2)} m。
        </div>
        {think_box("看圖第一步", "考卷上看到折線圖，動筆前最重要的一秒鐘動作是什麼？", "先圈出「縱軸是 x 還是 v」！同樣一條水平線，在 x-t 圖是「靜止」，在 v-t 圖卻是「等速度運動」。", mode)}
      </div>
    </div>'''

    return [s01, s02, s03, s04, s05, s06]


# ==============================================================================
# UNIT ASSEMBLY
# - Teacher mode: 16:9 GoodNotes, one slide per page.
# - Student mode: A4 portrait, three blocks per page.
# ==============================================================================

def build_unit_slides(unit_id: str, theme: str, teach_fn, mode: str) -> list:
    p = get_palette(mode, theme)
    teach_slides = teach_fn(mode)

    bank = json.loads((BANK_DIR / f"{unit_id}.json").read_text(encoding="utf-8"))
    selected_qs = [q for q in bank["questions"] if q.get("selected_for_handout")]
    assert len(selected_qs) == 12, f"Expected 12 selected CAP questions for {unit_id}, got {len(selected_qs)}"

    cap_slides = [
        render_cap_slide(idx, q, p, mode)
        for idx, q in enumerate(selected_qs, start=len(teach_slides) + 1)
    ]
    return teach_slides + cap_slides


def render_html(lesson_code: str, unit_name: str, theme: str, mode: str, all_slides: list) -> str:
    p = get_palette(mode, theme)
    css = build_css(p, mode)
    lower = lesson_code in book3.UNITS or lesson_code in earth.UNITS or lesson_code in ("B07", "B08", "B09", "B10", "B11", "B12")
    if lower:
        css += bio_lower.style(mode)

    if lesson_code in book3.UNITS:
        css += book3.style(mode, lesson_code)
    if lesson_code in earth.UNITS:
        css += earth.style(mode)
    if mode == "teacher":
        total = len(all_slides)
        page_blocks = []
        for idx, slide_html in enumerate(all_slides, start=1):
            section_label = "核心觀念講解" if idx <= total - 12 else "歷屆會考真題演練（104–115）"
            page_blocks.append(f'''
            <section class="slide-page">
              <header class="page-header">
                <div class="hdr-left">
                  <span class="hdr-brand">物理男孩</span>
                  <span class="hdr-sep">｜</span>
                  <span>會考前 60 天・自然科總複習</span>
                  <span class="unit-pill">{lesson_code} {unit_name}</span>
                </div>
                <div class="hdr-right">
                  <span class="hdr-teacher-tag">教師投影片版（GoodNotes）</span>
                  <span class="hdr-sep">／</span>
                  <span>紅字為學生講義填答內容</span>
                </div>
              </header>
              {slide_html}
              <footer class="page-footer">
                <span>{lesson_code} {unit_name} ｜ {section_label}</span>
                <span class="slide-pg-badge">頁碼 {idx:02d} / {total:02d}</span>
              </footer>
            </section>''')
        title = f"{lesson_code}_{unit_name}_教師投影片版"
    else:
        footers = [
            f"{lesson_code} {unit_name} ／ 核心觀念（上）",
            f"{lesson_code} {unit_name} ／ 核心觀念（下）",
            f"{lesson_code} {unit_name} ／ 歷屆會考演練（一）",
            f"{lesson_code} {unit_name} ／ 歷屆會考演練（二）",
            f"{lesson_code} {unit_name} ／ 歷屆會考演練（三）",
            f"{lesson_code} {unit_name} ／ 歷屆會考演練（四）",
        ]
        student_blocks = all_slides
        if lesson_code == "C01":
            assert len(all_slides) == 21
            footers[:2] = [f"{lesson_code} {unit_name} ／ {section}" for section in
                           ("物質分類與變化", "空氣與粗鹽精製", "製氧實驗與溶液濃度")]
        if lesson_code == "P03":
            # 色光頁後留兩格同尺度的作圖題，四頁會考題維持三題一頁。
            assert len(all_slides)==19
            student_blocks = all_slides[:7] + [lens_practice(False), lens_practice(True)] + all_slides[7:]
            footers[:2] = [f"{lesson_code} {unit_name} ／ {section}" for section in
                           ("光的直進與反射", "折射與透鏡成像", "色光與透鏡作圖")]
        if lesson_code in earth.UNITS:
            teach_footers = [f"{lesson_code} {unit_name} ／ {sec}" for sec in earth.STUDENT_FOOTERS[lesson_code]]
            footers = teach_footers + footers[2:]
        pages = [(footers[i // 3], student_blocks[i : i + 3]) for i in range(0, len(student_blocks), 3)]
        total = len(pages)
        hdr_right = '<span class="hdr-student-fields">學生講義　班級<span class="u"></span>座號<span class="u"></span>姓名<span class="u u-name"></span></span>'
        page_blocks = []
        for idx, (footer_topic, slides_3) in enumerate(pages, start=1):
            body_inner = '\n<hr class="slide-divider">\n'.join(slides_3)
            page_blocks.append(f'''
            <section class="a4-page">
              <header class="page-header">
                <div class="hdr-left">
                  <span class="hdr-brand">物理男孩</span>
                  <span class="hdr-sep">｜</span>
                  <span>會考前 60 天・自然科總複習</span>
                  <span class="unit-pill">{lesson_code} {unit_name}</span>
                </div>
                <div class="hdr-right">{hdr_right}</div>
              </header>
              <main class="page-body">
                {body_inner}
              </main>
              <footer class="page-footer">
                <span>{footer_topic}</span>
                <span>108 課綱精簡・104–115 會考精選　第 {idx} / {total} 頁</span>
              </footer>
            </section>''')
        title = f"{lesson_code}_{unit_name}_學生講義版"

    doc = f"""<!doctype html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <style>{css}</style>
</head>
<body>
  {''.join(page_blocks)}
</body>
</html>"""
    if lower:
        doc = doc.replace("歷屆會考真題演練（104–115）", "國中教育會考自然科｜心測中心")
        doc = doc.replace("108 課綱精簡・104–115 會考精選", "國中教育會考自然科・心測中心")
        if lesson_code in book3.UNITS:
            doc = re.sub(r"([MS])([甲乙丙])", r"\1<sub>\2</sub>", doc)
            doc = re.sub(r"N([XYZ])", r"N<sub>\1</sub>", doc)
        return bio_lower.finish(doc, mode)
    return doc


def html_to_pdf(html_path: Path, pdf_path: Path):
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--user-data-dir=/tmp/chrome-handout-v3",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0 or not pdf_path.exists():
        raise RuntimeError(f"Chrome PDF failed for {html_path}:\n{res.stderr}")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    if WORKSPACE_MIRROR_OUT.parent.exists():
        WORKSPACE_MIRROR_OUT.mkdir(parents=True, exist_ok=True)

    # Remove legacy 01_/02_ filenames so output folder only contains official 36-lesson codes
    for old_dir in ([OUT_DIR, WORKSPACE_MIRROR_OUT] if WORKSPACE_MIRROR_OUT.exists() else [OUT_DIR]):
        for old_pdf in old_dir.glob("0[12]_*.pdf"):
            old_pdf.unlink()

    helpers = {
        "get_palette": get_palette,
        "blk": blk,
        "think_box": think_box,
        "svg_concept_map": svg_concept_map,
        "fmt_sci": fmt_sci,
        "fmt_svg": fmt_svg,
        "assets_dir": ASSETS_DIR,
    }

    jobs = [
        ("B01", "bio_B01", "生命科學緒論與顯微鏡", "bio", lambda m: bio_B01.build_teaching_slides(m, helpers)),
        ("B02", "bio_B02", "細胞與組成生物的層次", "bio", lambda m: bio_B02.build_teaching_slides(m, helpers)),
        ("B03", "bio_B03", "養分、酵素與消化作用", "bio", lambda m: bio_B03.build_teaching_slides(m, helpers)),
        ("B04", "bio_B04", "生物的運輸與免疫防禦", "bio", lambda m: bio_B04.build_teaching_slides(m, helpers)),
        ("B05", "bio_B05", "神經、內分泌與感應行為", "bio", lambda m: bio_B05.build_teaching_slides(m, helpers)),
        ("B06", "bio_B06", "呼吸、排泄與恆定性", "bio", lambda m: bio_B06.build_teaching_slides(m, helpers)),
        ("B07", "bio_B07", "細胞分裂與生物生殖", "bio", lambda m: bio_B07.build_teaching_slides(m, helpers)),
        ("B08", "bio_B08", "遺傳法則與生物技術", "bio", lambda m: bio_B08.build_teaching_slides(m, helpers)),
        ("B09", "bio_B09", "化石與生物演化", "bio", lambda m: bio_B09.build_teaching_slides(m, helpers)),
        ("B10", "bio_B10", "生物的分類與多樣性", "bio", lambda m: bio_B10.build_teaching_slides(m, helpers)),
        ("B11", "bio_B11", "生態系與能量流動", "bio", lambda m: bio_B11.build_teaching_slides(m, helpers)),
        ("B12", "bio_B12", "人類與環境永續", "bio", lambda m: bio_B12.build_teaching_slides(m, helpers)),
        *[(code, f"{theme}_{code}", name, theme, lambda m, c=code: book3.build(c, m, helpers))
          for code,name in book3.UNITS.items() for theme in ["phys" if code[0]=="P" else "chem"]],
        *[(code, f"earth_{code}", name, "earth", lambda m, c=code: earth.build(c, m, helpers))
          for code, name in earth.UNITS.items()],
        ("C07", "chem_organic", "有機化學", "chem", build_chem_teaching_slides),
        ("P07", "phys_linear_motion", "直線運動", "phys", build_phys_teaching_slides),
    ]

    targets = set(sys.argv[1:])
    if targets:
        jobs = [j for j in jobs if j[0] in targets or j[1] in targets]

    for code, unit_id, unit_name, theme, teach_fn in jobs:
        if code == "C02":
            reference = BASE_DIR / "reference"
            reference.mkdir(exist_ok=True)
            poster_html = HTML_DIR / "C02_中文元素週期表_A4橫式.html"
            poster_html.write_text(periodic_sheet(), encoding="utf-8")
            html_to_pdf(poster_html, reference / (poster_html.stem + ".pdf"))
        for mode, suffix in [("teacher", "教師投影片版"), ("student", "學生講義版")]:
            all_slides = build_unit_slides(unit_id, theme, teach_fn, mode)
            html_str = render_html(code, unit_name, theme, mode, all_slides)
            html_path = HTML_DIR / f"{code}_{unit_name}_{suffix}.html"
            pdf_path = OUT_DIR / f"{code}_{unit_name}_{suffix}.pdf"
            html_path.write_text(html_str, encoding="utf-8")
            html_to_pdf(html_path, pdf_path)
            if WORKSPACE_MIRROR_OUT.exists():
                shutil.copy2(pdf_path, WORKSPACE_MIRROR_OUT / pdf_path.name)
            pg_count = len(all_slides) if mode == "teacher" else (len(all_slides) + 2) // 3
            size_kb = pdf_path.stat().st_size / 1024
            print(f"[OK] {pdf_path.name} ({pg_count} pages, {size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
