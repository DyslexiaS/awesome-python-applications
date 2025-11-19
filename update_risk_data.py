#!/usr/bin/env python3
"""
AI Infrastructure Risk Monitor - Data Updater
自動更新股價和市場數據的輔助腳本
"""

import json
import datetime
from typing import Dict, Any

def get_stock_data() -> Dict[str, Any]:
    """
    獲取股票數據（需要安裝 yfinance）

    Installation:
        pip install yfinance
    """
    try:
        import yfinance as yf

        stocks = {
            'CRWV': 'CoreWeave',
            'NBIS': 'Nebius',
            'NVDA': 'Nvidia'
        }

        data = {}
        for ticker, name in stocks.items():
            try:
                stock = yf.Ticker(ticker)
                info = stock.info
                hist = stock.history(period='1mo')

                current_price = info.get('currentPrice', hist['Close'].iloc[-1])
                week_ago_price = hist['Close'].iloc[-5] if len(hist) >= 5 else current_price
                month_ago_price = hist['Close'].iloc[0]

                data[ticker] = {
                    'name': name,
                    'current_price': round(current_price, 2),
                    'day_change': round(info.get('regularMarketChangePercent', 0), 2),
                    'week_change': round((current_price / week_ago_price - 1) * 100, 2),
                    'month_change': round((current_price / month_ago_price - 1) * 100, 2),
                    'volume': info.get('volume', 0),
                    'market_cap': info.get('marketCap', 0)
                }
            except Exception as e:
                print(f"❌ 無法獲取 {ticker} 數據: {e}")
                data[ticker] = None

        return data

    except ImportError:
        print("⚠️  yfinance 未安裝。請執行: pip install yfinance")
        return {}


def get_nasdaq_performance() -> Dict[str, float]:
    """獲取NASDAQ指數表現"""
    try:
        import yfinance as yf

        nasdaq = yf.Ticker("^IXIC")
        hist = nasdaq.history(period='1mo')

        current = hist['Close'].iloc[-1]
        week_ago = hist['Close'].iloc[-5] if len(hist) >= 5 else current
        month_ago = hist['Close'].iloc[0]

        return {
            'current': round(current, 2),
            'week_change': round((current / week_ago - 1) * 100, 2),
            'month_change': round((current / month_ago - 1) * 100, 2)
        }
    except Exception as e:
        print(f"❌ 無法獲取NASDAQ數據: {e}")
        return {}


def format_report(stock_data: Dict, nasdaq_data: Dict) -> str:
    """格式化輸出報告"""
    report = []
    report.append("=" * 60)
    report.append("📊 AI基建投資風險監控 - 股價更新")
    report.append(f"⏰ 更新時間: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("=" * 60)
    report.append("")

    # NASDAQ表現
    if nasdaq_data:
        report.append("📈 NASDAQ綜合指數")
        report.append(f"   當前點位: {nasdaq_data['current']:,.2f}")
        report.append(f"   週變化: {nasdaq_data['week_change']:+.2f}%")
        report.append(f"   月變化: {nasdaq_data['month_change']:+.2f}%")
        report.append("")

    # 個股表現
    report.append("🏢 Neocloud公司股價")
    report.append("-" * 60)

    for ticker, data in stock_data.items():
        if data:
            report.append(f"\n{data['name']} ({ticker})")
            report.append(f"   現價: ${data['current_price']:.2f}")
            report.append(f"   日變化: {data['day_change']:+.2f}%")
            report.append(f"   週變化: {data['week_change']:+.2f}%")
            report.append(f"   月變化: {data['month_change']:+.2f}%")
            report.append(f"   成交量: {data['volume']:,}")
            if data['market_cap']:
                report.append(f"   市值: ${data['market_cap']:,.0f}")

    report.append("")
    report.append("=" * 60)
    report.append("💡 提示: 將上述數據手動更新到 ai-infrastructure-risk-monitor.html")
    report.append("=" * 60)

    return "\n".join(report)


def save_to_json(stock_data: Dict, nasdaq_data: Dict, filename: str = "risk_data.json"):
    """保存數據到JSON文件"""
    data = {
        'updated_at': datetime.datetime.now().isoformat(),
        'nasdaq': nasdaq_data,
        'stocks': stock_data
    }

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"✅ 數據已保存到 {filename}")


def main():
    """主函數"""
    print("🚀 正在獲取最新市場數據...\n")

    # 獲取數據
    stock_data = get_stock_data()
    nasdaq_data = get_nasdaq_performance()

    # 顯示報告
    report = format_report(stock_data, nasdaq_data)
    print(report)

    # 保存到JSON
    save_to_json(stock_data, nasdaq_data)

    # 生成HTML更新提示
    print("\n📝 HTML更新建議:")
    print("-" * 60)

    for ticker, data in stock_data.items():
        if data and ticker in ['CRWV', 'NBIS']:
            print(f"\n{data['name']} ({ticker}):")
            print(f"  <td>${data['current_price']:.2f}</td>")
            print(f"  <td>月變化 {data['month_change']:+.2f}%</td>")

    print("\n" + "=" * 60)
    print("🎯 下一步:")
    print("1. 在編輯器中打開 ai-infrastructure-risk-monitor.html")
    print("2. 搜索對應的股票代碼 (CRWV, NBIS)")
    print("3. 更新上述數值到表格中")
    print("4. 保存文件並在瀏覽器中刷新查看")
    print("=" * 60)


if __name__ == "__main__":
    main()
