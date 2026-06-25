# UX Optimization Skill

**語言：** [English](README.md) | [简体中文](README.zh-CN.md) | 繁體中文

`ux-optimization` 是一個面向生產級產品體驗改進的 Codex Skill，用於改進使用者體驗、視覺品質、可及性、介面狀態、表單、儀表板以及行動端 / Web 介面，同時盡量不破壞既有產品行為。

它不是泛泛而談的設計建議 prompt，而是為 Coding Agent 準備的可執行 UX 工作流：把 UX 判斷轉化為有證據、有風險評估、有恢復路徑、有驗證標籤的實作決策。

## 為什麼需要它

很多 UX prompt 會說「讓它更好」，但不擅長保護已經可用的軟體。本 Skill 關注真實產品工作裡更難的部分：

- 除非使用者明確要求，否則保留既有行為；
- 每個 UX 建議都對應可實作的程式碼或互動修改；
- 覆蓋 loading、empty、error、disabled、validation、recovery、keyboard、responsive 等狀態；
- 區分靜態原始碼檢查和真實執行證據；
- 防止通用「AI 味」視覺美化覆蓋任務完成、信任、可及性或證據。

## 覆蓋範圍

- **模式：** `quick`、`full`、`delta`、`verify-only`。
- **視覺深度：** `off`、`standard`、`deep`。
- **意圖：** audit、critique、polish、redesign、clarify、layout、form、onboard、harden、adapt、taste、repair、verify、init。
- **場景：** Universal 加 12 個場景清單，覆蓋落地頁、電商產品頁、儀表板、後台系統、資料表、表單、引導流程、行動端、錯誤狀態、空狀態、設定頁、結帳流程。
- **證據標籤：** `AUTOMATED_PASS`、`RUNTIME_PASS`、`STATIC_ONLY`、`UNVERIFIED`、`BLOCKED`。
- **風險等級：** L1/L2/L3 恢復點規則，用於低、中、高風險修改。

## 快速開始

想獲得穩定行為時，建議明確寫出 Skill、意圖和模式：

```text
Use $ux-optimization audit full to review this dashboard. Do not modify files.
```

```text
Use $ux-optimization quick to fix this form validation state. Output: Problem -> Change -> Verification.
```

```text
Use $ux-optimization redesign full deep to improve this existing page. Preserve current behavior and verify rendered states.
```

只檢查、不改檔案時：

```text
Use $ux-optimization verify verify-only to inspect the changes without modifying files.
```

## 倉庫結構

```text
SKILL.md                         # 自包含的核心 Skill 指令
agents/openai.yaml               # Agent metadata
references/                      # 按需載入的深度參考
examples/                        # 審計範例和 before/after 程式碼範例
scripts/                         # 標準庫驗證腳本和上下文預算估算腳本
tests/                           # 結構、路由、預算和行為 fixtures
companion-skills/
  ux-visual-directions/          # 可選的深度視覺方向 Skill
  ux-visual-review/              # 可選的渲染後視覺審查 Skill
```

## 驗證

主驗證腳本只使用 Python 標準庫。

```powershell
python scripts/validate_skill.py
python scripts/estimate_context.py audit full
python scripts/estimate_context.py redesign full deep
python scripts/estimate_context.py polish full standard
python scripts/estimate_context.py repair delta
python scripts/estimate_context.py verify verify-only
python scripts/estimate_context.py audit quick
```

預期結果：

- `validate_skill.py` 輸出 `VALID`；
- 每條 `estimate_context.py` 路線都輸出 `WITHIN_BUDGET`；
- `SKILL.md` 保持在配置的行數和詞數範圍內；
- `ux-core.md` 是深度參考，而不是內聯核心的重複副本。

## 安裝說明

本倉庫是 Skill 原始碼套件，不是應用安裝包。

在本地 Codex 風格執行環境中，將主 Skill 檔案放入名為 `ux-optimization` 的 Skill 目錄。如果需要可選視覺工作流，請把兩個伴生 Skill 作為同層 Skill 資料夾安裝，名稱分別為 `ux-visual-directions` 和 `ux-visual-review`。

替換已安裝的執行環境副本前，請建立帶時間戳的備份並校驗複製結果。除非執行環境明確需要，不要安裝 `AGENTS.md` 這類僅用於倉庫維護的檔案。

## 設計原則

`SKILL.md` 中的內聯核心是最高優先級指令。深度參考檔案只擴展它，不取代它。

最重要的規則是：

- 安全、可及性、隱私、信任和任務完成優先於視覺新奇感；
- 證據優先於慣例和個人審美；
- 高風險操作必須有確認和恢復路徑；
- 表單和網路失敗必須保留使用者輸入和上下文；
- 靜態原始碼檢查永遠不能當作執行時證明。

## 範例

`examples/` 目錄包含審計型範例，以及可執行的 before/after 程式碼範例：

- 保留輸入並提供欄位級錯誤的表單驗證；
- 圍繞 fetch 流程的 loading、error、retry、empty 狀態；
- 語意化控制項、tabs、roving `tabindex` 和方向鍵導航。

## 專案狀態

目前狀態：**v2.4 candidate / public beta**。

本 Skill 已在本地原始碼套件中通過結構驗證和上下文預算路線檢查。建議先在真實專案中試用 `quick`、`audit full` 和 `redesign full deep` 工作流。

## 貢獻與安全

- 貢獻指南：[CONTRIBUTING.md](CONTRIBUTING.md)
- 安全政策：[SECURITY.md](SECURITY.md)
- GitHub Actions 驗證：[.github/workflows/validate.yml](.github/workflows/validate.yml)

## GitHub 發布素材

- 倉庫描述、Topics 和 Social Preview 上傳說明：[.github/REPOSITORY_SETTINGS.md](.github/REPOSITORY_SETTINGS.md)
- 發布帖和目錄文案：[.github/PROMOTION_COPY.md](.github/PROMOTION_COPY.md)
- Social Preview 圖片：[assets/social-preview.png](assets/social-preview.png)
- 可編輯 Social Preview 原始檔：[assets/social-preview.svg](assets/social-preview.svg)

## 授權

本專案使用 [Apache License 2.0](LICENSE) 授權。
