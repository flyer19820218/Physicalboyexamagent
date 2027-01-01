# 物理男孩｜歷屆國中教育會考自然科分類題庫（103～115 年）

> 本資料夾為「考前 60 天總複習講義」的永久共用題庫。所有題目皆經逐題核對並標註 **108 課綱適用性**，採 `JSON`（供講義腳本自動讀取）與 `Markdown`（供老師與 AI 快速查閱、不重複搜尋耗費 Token）雙格式同步保存。

## 已建檔單元一覽

| 單元 | 題庫檔案（Markdown / JSON） | 收錄年度 | 總題數 | 講義精選題數 |
|---|---|---|---|---|
| **生命科學緒論與顯微鏡** | [`bio_B01.md`](./bio_B01.md) / [`bio_B01.json`](./bio_B01.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **細胞與組成生物的層次** | [`bio_B02.md`](./bio_B02.md) / [`bio_B02.json`](./bio_B02.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **養分、酵素與消化作用** | [`bio_B03.md`](./bio_B03.md) / [`bio_B03.json`](./bio_B03.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **生物的運輸與免疫防禦** | [`bio_B04.md`](./bio_B04.md) / [`bio_B04.json`](./bio_B04.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **神經、內分泌與感應行為** | [`bio_B05.md`](./bio_B05.md) / [`bio_B05.json`](./bio_B05.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **呼吸、排泄與恆定性** | [`bio_B06.md`](./bio_B06.md) / [`bio_B06.json`](./bio_B06.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **細胞分裂與生物生殖** | [`bio_B07.md`](./bio_B07.md) / [`bio_B07.json`](./bio_B07.json) | 104–114 年國中教育會考自然科 | 12 題 | 12 題 |
| **遺傳法則與生物技術** | [`bio_B08.md`](./bio_B08.md) / [`bio_B08.json`](./bio_B08.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **化石與生物演化** | [`bio_B09.md`](./bio_B09.md) / [`bio_B09.json`](./bio_B09.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **生物的分類與多樣性** | [`bio_B10.md`](./bio_B10.md) / [`bio_B10.json`](./bio_B10.json) | 104–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **生態系與能量流動** | [`bio_B11.md`](./bio_B11.md) / [`bio_B11.json`](./bio_B11.json) | 105–115 年國中教育會考自然科 | 12 題 | 12 題 |
| **人類與環境永續** | [`bio_B12.md`](./bio_B12.md) / [`bio_B12.json`](./bio_B12.json) | 104–114 年國中教育會考自然科 | 12 題 | 12 題 |
| **有機化學** | [`chem_organic.md`](./chem_organic.md) / [`chem_organic.json`](./chem_organic.json) | 104–115 年國中教育會考自然科 | 14 題 | 12 題 |
| **直線運動** | [`phys_linear_motion.md`](./phys_linear_motion.md) / [`phys_linear_motion.json`](./phys_linear_motion.json) | 103–115 年國中教育會考自然科 | 14 題 | 12 題 |

## 維護與擴充方式

1. 新增單元或補充年度試題時，編輯對應的 `exam_bank/<unit>.json`。
2. 執行 `python3 exam_bank/export_md.py` 自動更新對應 `.md` 與本總索引。
3. 執行 `python3 exam60_handouts/build_handouts.py` 即可自動重產「教師全彩版」與「學生灰階版」講義 PDF。
