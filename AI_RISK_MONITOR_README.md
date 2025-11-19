# AI基建投資風險監控儀表板使用指南

## 快速開始

### 方法1：直接在瀏覽器中打開
```bash
# 在瀏覽器中打開HTML文件
open ai-infrastructure-risk-monitor.html  # macOS
xdg-open ai-infrastructure-risk-monitor.html  # Linux
start ai-infrastructure-risk-monitor.html  # Windows
```

### 方法2：使用本地HTTP服務器
```bash
# Python 3
python3 -m http.server 8000

# 然後在瀏覽器訪問：http://localhost:8000/ai-infrastructure-risk-monitor.html
```

### 方法3：部署到GitHub Pages
1. 將此文件推送到GitHub倉庫
2. 在倉庫設置中啟用GitHub Pages
3. 通過 https://yourusername.github.io/repo-name/ai-infrastructure-risk-monitor.html 訪問

## 每日更新工作流程

### 1. 開啟網頁
在瀏覽器中打開 `ai-infrastructure-risk-monitor.html`

### 2. 點擊"刷新數據"按鈕
更新當前時間戳

### 3. 逐項檢查並更新數據

#### 📊 每日更新項目（手動更新HTML代碼）：

**上市公司股價** (每日)
- CoreWeave (CRWV): https://finance.yahoo.com/quote/CRWV/
- Nebius (NBIS): https://finance.yahoo.com/quote/NBIS/

**GPU租賃價格** (每週)
- Vast.ai: https://cloud.vast.ai/create/
- RunPod: https://www.runpod.io/console/gpu-cloud

#### 📈 定期更新項目：

**營收數據** (季度/不定期)
- 訂閱 TechCrunch, The Information, Bloomberg 等科技媒體
- 設置 Google Alerts 關鍵字：
  - "OpenAI revenue"
  - "Anthropic ARR"
  - "xAI revenue"

**Capex指引** (季度)
- Microsoft: https://www.microsoft.com/en-us/Investor/
- Google/Alphabet: https://abc.xyz/investor/
- Meta: https://investor.fb.com/
- Amazon: https://ir.aboutamazon.com/

**私募信貸** (不定期)
- 訂閱 9fin newsletter
- Bloomberg Terminal (如有訂閱)
- PitchBook (私募市場數據)

**電力/供應鏈** (季度/不定期)
- TrendForce 報告
- Ming-Chi Kuo Medium: https://medium.com/@mingchikuo
- IEA 能源報告: https://www.iea.org/

## 自定義與擴展

### 修改風險指標
編輯HTML文件中的表格部分 (第250-600行左右)

### 添加新的監控項目
```html
<tr>
    <td>新項目名稱</td>
    <td>數值</td>
    <td>變化幅度</td>
    <td><span class="risk-badge risk-green">🟢 綠色</span></td>
    <td>日期</td>
</tr>
```

### 修改配色方案
在 `<style>` 區塊中調整CSS變量

### 添加圖表
可以整合 Chart.js 或 D3.js 等圖表庫

## 自動化建議

### 使用Google Sheets API整合
可以將數據存儲在Google Sheets，使用JavaScript自動讀取

### 使用Python定期爬取
```python
# 示例：自動更新股價
import yfinance as yf
import json

def update_stock_prices():
    crwv = yf.Ticker("CRWV")
    nbis = yf.Ticker("NBIS")
    
    data = {
        "CRWV": crwv.info['currentPrice'],
        "NBIS": nbis.info['currentPrice'],
        "updated": datetime.now().isoformat()
    }
    
    with open('stock_data.json', 'w') as f:
        json.dump(data, f)
```

### 設置定時任務
```bash
# crontab 每天早上9點更新
0 9 * * * python3 /path/to/update_data.py
```

## 提示與技巧

1. **書籤此頁面**：添加到瀏覽器書籤以便每日訪問
2. **設置提醒**：使用日曆或任務管理工具設置每日檢查提醒
3. **記錄筆記**：使用瀏覽器開發者工具的Console記錄每日觀察
4. **截圖存檔**：定期截圖保存歷史快照
5. **配合RSS訂閱**：訂閱相關新聞源自動獲取更新

## 數據源快速鏈接

### 股價與財務
- [Yahoo Finance](https://finance.yahoo.com)
- [Google Finance](https://www.google.com/finance)
- [MarketWatch](https://www.marketwatch.com)

### 科技新聞
- [TechCrunch](https://techcrunch.com)
- [The Information](https://www.theinformation.com)
- [Bloomberg Technology](https://www.bloomberg.com/technology)
- [CNBC Tech](https://www.cnbc.com/technology/)

### 行業報告
- [TrendForce](https://www.trendforce.com)
- [Gartner](https://www.gartner.com)
- [IDC](https://www.idc.com)

### 私募市場
- [9fin](https://9fin.com)
- [PitchBook](https://pitchbook.com)
- [Preqin](https://www.preqin.com)

## 故障排除

**Q: 網頁無法打開？**
A: 確保文件編碼為UTF-8，使用現代瀏覽器(Chrome, Firefox, Safari, Edge)

**Q: 樣式顯示不正常？**
A: 清除瀏覽器緩存，硬刷新頁面 (Ctrl+Shift+R 或 Cmd+Shift+R)

**Q: 如何批量更新數據？**
A: 使用文本編輯器的查找替換功能，或編寫腳本自動更新

## 免責聲明

本監控工具僅供參考，不構成投資建議。所有投資決策應基於您自己的研究和盡職調查。數據的準確性和時效性依賴於原始數據源。

---

**版本：** 1.0
**創建日期：** 2025-11-19
**維護者：** Your Team
