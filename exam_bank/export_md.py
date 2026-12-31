#!/usr/bin/env python3
"""
從 exam_bank/*.json 自動產出好讀的 Markdown 題庫檔與總索引 README.md，
確保 JSON（程式用）與 Markdown（人眼查閱／AI 省 Token 讀檔）永遠 100% 同步。
"""

import json
from pathlib import Path

BANK_DIR = Path(__file__).resolve().parent


def export_unit_md(json_path: Path) -> dict:
    data = json.loads(json_path.read_text(encoding="utf-8"))
    lines = [
        f"# 歷屆國中教育會考自然科分類題庫｜{data['unit_name']}",
        "",
        f"- **收錄範圍**：{data['year_range']}",
        f"- **108 課綱對應**：{', '.join(data['curriculum_codes'])}",
        f"- **總收錄題數**：{len(data['questions'])} 題（講義精選 {sum(1 for q in data['questions'] if q.get('selected_for_handout'))} 題）",
        f"- **最後更新**：{data['updated_at']}",
        "",
        "## 題目總覽表",
        "",
        "| 編號 | 年度題號 | 核心考點 | 答案 | 108 課綱 | 納入講義 |",
        "|---|---|---|---|---|---|",
    ]
    for idx, q in enumerate(data["questions"], start=1):
        in108 = "符合" if q.get("in_108", True) else "超綱備註"
        sel = "✅ 精選" if q.get("selected_for_handout") else "備選"
        lines.append(
            f"| {idx:02d} | {q['year']} 會考 #{q['number']} | {q['topic']} | **({q['answer']})** | {in108} | {sel} |"
        )

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## 逐題完整內容與詳解")
    lines.append("")

    for idx, q in enumerate(data["questions"], start=1):
        tag = "【講義精選】" if q.get("selected_for_handout") else "【備選收錄】"
        lines.append(f"### {idx:02d}. {q['year']} 年會考自然科 第 {q['number']} 題｜{q['topic']} {tag}")
        lines.append("")
        lines.append(f"> {q['stem']}")
        lines.append("")
        if q.get("table"):
            tbl = q["table"]
            lines.append("| " + " | ".join(tbl["headers"]) + " |")
            lines.append("|" + "|".join(["---"] * len(tbl["headers"])) + "|")
            for row in tbl["rows"]:
                lines.append("| " + " | ".join(row) + " |")
            lines.append("")
        if q.get("figure"):
            lines.append(f"![{q['id']} 官方附圖](./figures/{q['figure']})")
            lines.append("")
        for opt in q.get("options") or []:
            lines.append(f"- {opt}")
        lines.append("")
        lines.append(f"- **正確答案**：`({q['answer']})`")
        lines.append(f"- **解題引導**：{q['key_question']}")
        lines.append(f"- **詳解關鍵**：{q['key_answer']}")
        lines.append("")

    md_path = json_path.with_suffix(".md")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return data


def export_readme(units: list):
    lines = [
        "# 物理男孩｜歷屆國中教育會考自然科分類題庫（103～115 年）",
        "",
        "> 本資料夾為「考前 60 天總複習講義」的永久共用題庫。所有題目皆經逐題核對並標註 **108 課綱適用性**，採 `JSON`（供講義腳本自動讀取）與 `Markdown`（供老師與 AI 快速查閱、不重複搜尋耗費 Token）雙格式同步保存。",
        "",
        "## 已建檔單元一覽",
        "",
        "| 單元 | 題庫檔案（Markdown / JSON） | 收錄年度 | 總題數 | 講義精選題數 |",
        "|---|---|---|---|---|",
    ]
    for u in units:
        uid = u["unit_id"]
        total = len(u["questions"])
        sel = sum(1 for q in u["questions"] if q.get("selected_for_handout"))
        lines.append(
            f"| **{u['unit_name']}** | [`{uid}.md`](./{uid}.md) / [`{uid}.json`](./{uid}.json) | {u['year_range']} | {total} 題 | {sel} 題 |"
        )

    lines += [
        "",
        "## 維護與擴充方式",
        "",
        "1. 新增單元或補充年度試題時，編輯對應的 `exam_bank/<unit>.json`。",
        "2. 執行 `python3 exam_bank/export_md.py` 自動更新對應 `.md` 與本總索引。",
        "3. 執行 `python3 exam60_handouts/build_handouts.py` 即可自動重產「教師全彩版」與「學生灰階版」講義 PDF。",
        "",
    ]
    (BANK_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    units = []
    for jp in sorted(BANK_DIR.glob("*.json")):
        units.append(export_unit_md(jp))
        print(f"[OK] Exported {jp.with_suffix('.md').name}")
    export_readme(units)
    print("[OK] Exported README.md")


if __name__ == "__main__":
    main()
