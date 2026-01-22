import yfinance as yf
import pandas as pd
import sys

def analyze_stock(ticker_symbol):
    print(f"正在分析 {ticker_symbol} ...")
    stock = yf.Ticker(ticker_symbol)
    
    # ?取?史?据 (3?月)
    try:
        hist = stock.history(period="3mo")
        if hist.empty:
            print("?法?取?据，??查股票代?或网??接。")
            return
    except Exception as e:
        print(f"?取?据失?: {e}")
        return

    current_price = hist['Close'].iloc[-1]
    
    # ??的移?平均?
    hist['MA5'] = hist['Close'].rolling(window=5).mean()
    hist['MA20'] = hist['Close'].rolling(window=20).mean()
    hist['MA60'] = hist['Close'].rolling(window=60).mean()
    
    # ??量能
    vol_ma5 = hist['Volume'].rolling(window=5).mean()
    current_vol = hist['Volume'].iloc[-1]
    
    # 支?与?力 (?去60天的高低?)
    resistance = hist['High'].max()
    support = hist['Low'].min()
    
    # ?跌概率判? (??的技?指???，非真???)
    bullish_score = 0
    total_score = 0
    
    # 价格位置
    if current_price > hist['MA20'].iloc[-1]:
        bullish_score += 1
    total_score += 1
    
    # 均?排列
    if hist['MA5'].iloc[-1] > hist['MA20'].iloc[-1]:
        bullish_score += 1
    total_score += 1
    
    # ?能
    if current_vol > vol_ma5.iloc[-1]:
        bullish_score += 1
    total_score += 1
    
    # 上?概率?算
    base_prob = 50.0
    adjustment = (bullish_score / total_score) * 40 - 20 # -20 to +20
    # ?合近期走?
    if hist['Close'].iloc[-1] > hist['Close'].iloc[-2]:
        adjustment += 5
    
    probability = base_prob + adjustment
    probability = max(10, min(90, probability)) # 限制在 10% - 90%
    
    trend = "上?" if probability > 50 else "下跌"
    
    print("\n" + "="*30)
    print(f"股票代?: {ticker_symbol}")
    print(f"?前价格: {current_price:.2f}")
    print(f"?期??: {trend}")
    print(f"?/跌机率: {probability:.1f}% ({trend})")
    print("-" * 30)
    print("【量价???明】")
    if current_price > hist['MA20'].iloc[-1]:
        print("- 股价位于月?(MA20)之上，中期??偏多。")
    else:
        print("- 股价位于月?(MA20)之下，中期??偏空。")
        
    if current_vol > vol_ma5.iloc[-1]:
        print("- 近期成交量放大，市?活?度增加。")
    else:
        print("- 近期?量，市??望气氛??。")
    
    print("-" * 30)
    print(f"重要?力位: {resistance:.2f}")
    print(f"重要支?位: {support:.2f}")
    print("="*30)
    print("註：以上分析僅供參考，不構成投資建議。")
    print("由 Copilot 生成")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = "2330.TW" 
        
    if not target.endswith('.TW') and not target.endswith('.TWO'):
         target = target + ".TW"
         
    analyze_stock(target)
