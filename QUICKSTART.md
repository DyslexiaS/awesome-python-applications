# 🚀 AI基建風險監控 - 快速啟動指南

## 📦 已創建的文件

```
awesome-python-applications/
├── ai-infrastructure-risk-monitor.html    # 主監控儀表板網頁
├── update_risk_data.py                    # 自動數據更新腳本
├── requirements-risk-monitor.txt          # Python依賴清單
├── AI_RISK_MONITOR_README.md             # 詳細使用文檔
└── QUICKSTART.md                          # 本文件
```

## ⚡ 5分鐘快速啟動

### 步驟1: 在瀏覽器中打開監控儀表板

**方法A: 直接打開（推薦新手）**
```bash
# 雙擊文件
ai-infrastructure-risk-monitor.html

# 或使用命令行
open ai-infrastructure-risk-monitor.html          # macOS
xdg-open ai-infrastructure-risk-monitor.html      # Linux
start ai-infrastructure-risk-monitor.html         # Windows
```

**方法B: 使用本地服務器（推薦開發者）**
```bash
# 在項目目錄下執行
python3 -m http.server 8000

# 在瀏覽器訪問
http://localhost:8000/ai-infrastructure-risk-monitor.html
```

### 步驟2: 安裝Python依賴（可選 - 用於自動數據更新）

```bash
# 安裝依賴
pip install -r requirements-risk-monitor.txt

# 或單獨安裝
pip install yfinance pandas requests beautifulsoup4
```

### 步驟3: 運行自動數據更新腳本（可選）

```bash
# 執行數據更新
python3 update_risk_data.py

# 或直接執行
./update_risk_data.py
```

腳本會輸出：
- ✅ 最新股價數據（CoreWeave, Nebius, Nvidia）
- ✅ NASDAQ指數表現
- ✅ 日/週/月變化百分比
- ✅ JSON格式的原始數據（保存到 risk_data.json）
- ✅ HTML更新建議

## 📊 每日工作流程

### 早上開盤前（9:00 AM）
1. 打開 `ai-infrastructure-risk-monitor.html`
2. 點擊 "🔄 刷新數據" 按鈕
3. 運行 `python3 update_risk_data.py` 獲取最新股價
4. 根據輸出手動更新HTML表格中的股價數據

### 每週一次（建議週五下午）
1. 檢查科技新聞網站更新營收數據
   - TechCrunch: https://techcrunch.com
   - CNBC: https://www.cnbc.com/technology/
   - The Information: https://www.theinformation.com

2. 更新GPU價格（查看雲服務商報價）
   - Vast.ai: https://cloud.vast.ai/
   - RunPod: https://www.runpod.io/
   - Lambda GPU Cloud: https://lambdalabs.com/service/gpu-cloud

3. 檢查私募市場動態
   - 訂閱9fin newsletter
   - 查看Bloomberg/PitchBook報導

### 每季度（財報季）
1. 訪問公司投資者關係網站獲取最新Capex指引
   - Microsoft IR: https://www.microsoft.com/en-us/Investor/
   - Alphabet IR: https://abc.xyz/investor/
   - Meta IR: https://investor.fb.com/
   - Amazon IR: https://ir.aboutamazon.com/

2. 更新HTML中的Capex數據

## 🎨 自定義您的儀表板

### 修改配色
編輯 HTML 文件的 `<style>` 區塊：

```css
/* 主配色 */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* 更改為綠色主題 */
background: linear-gradient(135deg, #56ab2f 0%, #a8e063 100%);

/* 更改為藍色主題 */
background: linear-gradient(135deg, #2193b0 0%, #6dd5ed 100%);
```

### 添加新的監控項目
在表格中添加新行：

```html
<tr>
    <td>新監控項目名稱</td>
    <td>數值</td>
    <td>變化幅度 <span class="trend-indicator trend-up">↑</span></td>
    <td><span class="risk-badge risk-green">🟢 綠色</span></td>
    <td>2025-11-19</td>
</tr>
```

### 添加圖表視覺化
在 `</head>` 之前添加 Chart.js：

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

## 🔧 故障排除

### 問題: Python腳本報錯 "No module named 'yfinance'"
**解決方案:**
```bash
pip install yfinance
```

### 問題: 股價數據無法獲取
**解決方案:**
1. 檢查網絡連接
2. 確認股票代碼正確（CRWV, NBIS）
3. Yahoo Finance API可能有限流，稍後重試

### 問題: HTML頁面樣式錯亂
**解決方案:**
1. 使用現代瀏覽器（Chrome, Firefox, Safari, Edge）
2. 清除瀏覽器緩存：Ctrl+Shift+Delete
3. 硬刷新頁面：Ctrl+Shift+R (Windows) 或 Cmd+Shift+R (macOS)

### 問題: 中文顯示為亂碼
**解決方案:**
確保文件編碼為 UTF-8：
```bash
# 檢查文件編碼
file -I ai-infrastructure-risk-monitor.html

# 應顯示: charset=utf-8
```

## 📱 移動設備訪問

### 通過雲端訪問
1. 將文件上傳到 GitHub
2. 啟用 GitHub Pages
3. 在手機瀏覽器訪問：`https://yourusername.github.io/repo/ai-infrastructure-risk-monitor.html`

### 通過局域網訪問
1. 在電腦上啟動 HTTP 服務器
```bash
python3 -m http.server 8000
```

2. 查找電腦IP地址
```bash
# macOS/Linux
ifconfig | grep "inet "

# Windows
ipconfig
```

3. 在手機瀏覽器訪問
```
http://YOUR_IP_ADDRESS:8000/ai-infrastructure-risk-monitor.html
例如: http://192.168.1.100:8000/ai-infrastructure-risk-monitor.html
```

## 🎯 進階技巧

### 自動化數據更新
設置定時任務每日自動運行更新腳本：

**macOS/Linux (crontab):**
```bash
# 編輯 crontab
crontab -e

# 添加每日早上9點執行
0 9 * * * cd /path/to/awesome-python-applications && python3 update_risk_data.py >> risk_update.log 2>&1
```

**Windows (Task Scheduler):**
1. 打開 "任務計劃程序"
2. 創建基本任務
3. 觸發器：每日早上9:00
4. 操作：啟動程序 `python3 update_risk_data.py`

### 整合 Telegram 通知
添加 Telegram Bot 接收每日更新：

```python
import requests

def send_telegram_alert(message):
    bot_token = 'YOUR_BOT_TOKEN'
    chat_id = 'YOUR_CHAT_ID'
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    requests.post(url, json={
        'chat_id': chat_id,
        'text': message,
        'parse_mode': 'Markdown'
    })
```

### 數據歷史追蹤
修改 `update_risk_data.py` 將數據追加到CSV：

```python
import csv
from datetime import datetime

def log_to_csv(data):
    with open('risk_history.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now().isoformat(),
            data['CRWV']['current_price'],
            data['NBIS']['current_price'],
            # ... 其他數據
        ])
```

## 📚 更多資源

- **詳細文檔**: 查看 `AI_RISK_MONITOR_README.md`
- **數據源列表**: 儀表板頁面底部的 "數據來源" 區塊
- **社群支持**: [GitHub Issues](https://github.com/yourusername/repo/issues)

## ⚠️ 免責聲明

本工具僅供個人研究和參考使用，不構成投資建議。所有投資決策應基於您自己的研究和專業顧問的建議。數據的準確性和及時性依賴於第三方數據源。

---

**創建日期**: 2025-11-19
**版本**: 1.0
**維護**: AI Infrastructure Risk Monitoring Team

如有問題或建議，請聯繫維護團隊或提交 GitHub Issue。
