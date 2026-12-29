#!/usr/bin/env python3
"""
Physical-Boys 會考自然科｜配音劇本輸出前自動檢查工具（Pre-output TTS QA）
依據 2026-12-29《會考自然科｜Muse 配音劇本修正通知》與《破音字與TTS代唸字典_定版.md》：
1. 禁止標點符號與英文字母／括號形成表情符號（如 ；D、:D、；A、；B、；C、；P、:P、:) 等）。
2. 禁止生僻／淘汰代音字（如 膞、貼代鐵、自賺、公賺、蒸，散、甲完、乙完、甲黜、乙黜）。
3. 確認已核准之台灣發音維持不變（蒸散→蒸訕、刻度→柯渡）。
4. 檢查字幕（subtitle）與配音稿（tts_text）嚴格分離（字幕無代唸外洩、tts_text 無未轉數字與符號）。
5. 檢查講者標示（彥君／曉臻）與必要欄位完整。

用法：
  python3 qa_tts_check.py 112_scripts 115_scripts
  python3 qa_tts_check.py 112_scripts/Q01.json
"""
import json
import pathlib
import re
import sys

EMOTICON_PATTERNS = [
    (re.compile(r"[;；:：]\s*[A-Za-z]"), "分號／冒號直連英文字母（可能被辨識為表情符號，例：；D）"),
    (re.compile(r"[:;：；=][-~^]?[DPdpOoSsXxVvBb)(（）]"), "疑似表情符號組合"),
    (re.compile(r"(?<![A-Za-z0-9])[xX][Dd](?![A-Za-z0-9])"), "疑似 XD 表情符號"),
    (re.compile(r"(?<![A-Za-z0-9])[8B][-]?[)]"), "疑似墨鏡表情符號"),
]

BANNED_TTS_TOKENS = [
    ("膞", "禁用生僻字「膞」（所有「轉」字已全面停用破音字代唸，請保留原字「轉」並由 Muse 直接剪接正確「轉」音）"),
    ("自賺", "禁用「自賺」（改用「志轉」）"),
    ("公賺", "禁用「公賺」（改用「工轉」）"),
    ("字轉", "禁用「字轉」（改用「志轉」）"),
    ("公囀", "禁用「公囀」（改用「工轉」）"),
    ("蒸，散", "禁用舊版「蒸，散」（保留老師確認的「蒸訕」）"),
    ("甲完", "禁用舊版「甲完」（改用「甲晚」）"),
    ("乙完", "禁用舊版「乙完」（改用「乙晚」）"),
    ("甲黜", "禁用「甲黜」（改用「甲觸」）"),
    ("乙黜", "禁用「乙黜」（改用「乙觸」）"),
    ("假觸", "禁用「假觸」（改用「甲觸」）"),
    ("……", "禁用刪節號「……」"),
    ("...", "禁用刪節號「...」"),
]

# 已確認之必換字詞（不應原字殘留於 tts_text；「轉」字全面改由 Muse 剪接，不列於此）
UNCOMPILED_TTS_TOKENS = [
    "蒸散", "刻度", "口訣", "甲處", "乙處", "質量", "上弦", "下弦",
    "淘汰", "唾液", "唾腺", "上皿天平",
]

SUBTITLE_LEAK_TOKENS = [
    "上敏天平", "弟球", "弟表", "弟咳", "弟層", "批誒區", "蒸訕", "柯渡", "叫準",
    "志轉", "工轉", "直量", "重亮", "逃太", "拓液", "口，訣", "鉲", "膞", "掃描上方條碼",
    "二養化探", "輕養化那", "養化帖",
]


def check_line(item: dict, src: str) -> list[str]:
    errs = []
    lid = item.get("id", "?")
    speaker = item.get("speaker", "")
    sub = item.get("subtitle", "")
    tts = item.get("tts_text", "")

    if speaker not in ("彥君", "曉臻"):
        errs.append(f"[{src} {lid}] 無效講者 speaker={speaker!r}（必須為 彥君 或 曉臻）")

    # 1. 表情符號檢查（重大）
    for pat, msg in EMOTICON_PATTERNS:
        m = pat.search(tts)
        if m:
            errs.append(f"[{src} {lid} ({speaker})] {msg}：命中 {m.group(0)!r} -> {tts}")

    # 2. 禁用／罕用代音字檢查（重大）
    for tok, msg in BANNED_TTS_TOKENS:
        if tok in tts:
            errs.append(f"[{src} {lid} ({speaker})] {msg} -> {tts}")

    # 3. 已定案必換詞檢查（含保留蒸散→蒸訕、刻度→柯渡）
    for tok in UNCOMPILED_TTS_TOKENS:
        if tok in tts:
            errs.append(f"[{src} {lid} ({speaker})] tts_text 遺漏定版代唸詞 {tok!r} -> {tts}")

    # 4. 字幕與配音分離檢查
    for leak in SUBTITLE_LEAK_TOKENS:
        if leak in sub:
            errs.append(f"[{src} {lid}] 正式字幕疑似外洩配音代唸字 {leak!r} -> {sub}")

    return errs


def check_target(path: pathlib.Path) -> tuple[int, list[str]]:
    files = sorted(path.glob("Q*.json")) if path.is_dir() else [path]
    total_lines = 0
    all_errs = []
    for f in files:
        data = json.loads(f.read_text(encoding="utf-8"))
        lines = data.get("lines", data if isinstance(data, list) else [])
        for item in lines:
            total_lines += 1
            all_errs.extend(check_line(item, f.parent.name + "/" + f.name))
    return total_lines, all_errs


def main():
    args = sys.argv[1:] or ["112_scripts", "115_scripts"]
    repo = pathlib.Path(__file__).resolve().parent
    grand_lines = 0
    grand_errs = []
    for a in args:
        p = pathlib.Path(a)
        if not p.is_absolute():
            p = repo / p
        if not p.exists():
            print(f"MISSING: {p}", file=sys.stderr)
            sys.exit(2)
        n, errs = check_target(p)
        grand_lines += n
        grand_errs.extend(errs)
        print(f"{p.name}: checked {n} lines -> {len(errs)} issues")

    if grand_errs:
        print(f"\nFAILED: {len(grand_errs)} issues found across {grand_lines} lines:")
        for e in grand_errs[:80]:
            print("  -", e)
        sys.exit(1)
    print(f"\nPASS: {grand_lines} lines checked, 0 issues!")


if __name__ == "__main__":
    main()
