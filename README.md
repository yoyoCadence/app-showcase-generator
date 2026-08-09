# App Showcase Generator

`product-marketing-asset-generator` 是一個可重複使用的 Codex Skill，能將軟體 repository 或既有數位產品，轉化為具有辨識度、並由實際證據支持的產品行銷素材 campaign。

適合用於：

- GitHub 與作品集展示圖片
- App Store 與 Google Play 商店截圖 campaign
- Product Hunt 與產品發布素材
- Landing page 功能圖與比較圖
- 社群媒體與 Open Graph 圖片
- 單張素材、文案、構圖或整體 campaign 方向的重新生成

這套流程從產品證據出發，而不是套用固定視覺模板。它會檢視 repository、建立產品模型與宣稱證據帳本、探索具代表性的使用者體驗、選擇符合專案特質的藝術指導，並依每張素材的需求，採用截圖主導、確定性排版、生成式或混合式製作方式，最後驗證完整輸出套件。

## 安裝

Clone 此 repository，接著將 Skill 檔案複製到 Codex skills 目錄下名為 `product-marketing-asset-generator` 的資料夾。

### Windows PowerShell

```powershell
git clone https://github.com/yoyoCadence/app-showcase-generator.git
$destination = Join-Path $env:USERPROFILE '.codex\skills\product-marketing-asset-generator'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Copy-Item app-showcase-generator\SKILL.md -Destination $destination -Force
Copy-Item app-showcase-generator\agents,app-showcase-generator\references,app-showcase-generator\scripts -Destination $destination -Recurse -Force
```

### macOS 或 Linux

```bash
git clone https://github.com/yoyoCadence/app-showcase-generator.git
destination="${CODEX_HOME:-$HOME/.codex}/skills/product-marketing-asset-generator"
mkdir -p "$destination"
cp -R app-showcase-generator/SKILL.md app-showcase-generator/agents app-showcase-generator/references app-showcase-generator/scripts "$destination/"
```

如果 Codex 沒有立即發現新安裝的 Skill，請重新啟動或重新載入 Codex。

## 使用方式

最簡單的要求是：

```text
使用 $product-marketing-asset-generator，為目前這個 repository 建立完整的產品行銷素材 campaign。
```

也可以提出更聚焦的要求：

```text
使用 $product-marketing-asset-generator，為這個 repository 建立三個實質不同的 hero 視覺方向。
```

```text
使用 $product-marketing-asset-generator，保留目前的藝術指導，只重新生成第二張功能素材。
```

若不需要圖片，也可以要求 Skill 在產品分析、宣稱整理、storyboard 或藝術指導完成後停止。

## 輸出契約

完整 campaign 會優先沿用專案既有的明確慣例；若沒有既有慣例，則會在 `showcase/` 下建立穩定的輸出套件：

```text
showcase/
├── manifest.json
├── campaign.json
├── hero.png
├── thumbnail.png
├── contact-sheet.png
├── 01-hero.png
├── 02-<descriptive-slug>.png
└── metadata/
    ├── product-model.json
    ├── storyboard.json
    ├── claims.json
    ├── art-direction.json
    ├── marketing-review.json
    └── marketing-opportunities.json
```

原始截圖、候選版本、工作檔與 QA 報告會保留在穩定套件之外的 `output/product-marketing-assets/<run-id>/`。

## 確定性輔助工具

創意決策由 Codex 負責；`scripts/asset_tools.py` 則處理可重複執行的套件工作：

```text
qa             解碼圖片，檢查尺寸、空白內容、重複、透明度、檔名與 manifest 覆蓋率
contact-sheet  組合 campaign 總覽圖
thumbnail      產生機械式 fit 或中心裁切衍生圖
manifest       建立或更新穩定的 showcase 索引，同時保留支援的既有 metadata
contract       驗證完整 campaign 產物與跨檔案 ID
```

使用指令前，先查看說明：

```bash
python scripts/asset_tools.py --help
python scripts/asset_tools.py contract --help
```

在 Windows 上，若 `python` 解析成 Microsoft Store alias，請改用 `py -3`。

圖片相關指令需要 Pillow：

```bash
python -m pip install "Pillow>=9.2"
```

## 驗證

```bash
python scripts/test_asset_tools.py
```

測試涵蓋圖片 QA、確定性 contact sheet 與 thumbnail、保留 metadata 的 manifest 更新、巢狀平台變體、遞迴 orphan 偵測，以及跨檔案 campaign、宣稱與截圖來源證據檢查。

## 設計原則

- Repository 實作與實際觀察到的行為，優先於缺乏證據的宣傳文案。
- 生成或重繪的 UI 絕不會被冒充為真實產品截圖。
- 當生成技術無法忠實保留精確 UI、密集文字或技術圖表時，改用截圖主導或確定性排版。
- 藝術指導來自產品隱喻、目標受眾、互動模型與品牌證據，而不是可套用到任何產品的固定 house style。
- 不同專案不應收斂成相同的漸層、裝置 mockup、玻璃卡片或構圖公式。
- 平台規格會在執行時查證最新官方來源，不會永久寫死容易過期的尺寸。
- 除非使用者明確授權，Skill 不會 commit、push、發布、修改產品程式碼或接觸 production data。

完整操作流程請參閱 [SKILL.md](SKILL.md)；完整套件契約請參閱 [references/showcase-schema.md](references/showcase-schema.md)。
