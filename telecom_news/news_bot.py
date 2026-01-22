# news_bot.py
# 由 Copilot 生成
import os
import time
import requests
import datetime
import schedule
from bs4 import BeautifulSoup
import google.generativeai as genai
from dotenv import load_dotenv

# 加? .env 文件
load_dotenv()

# 配置
API_KEY = os.getenv('GEMINI_API_KEY')
PROXY_URL = os.getenv('HTTPS_PROXY')
TARGET_URL = 'https://news.google.com/rss/search?q=台灣電信&hl=zh-TW&gl=TW&ceid=TW:zh-Hant'

if not API_KEY:
    print('警告: 未??到 GEMINI_API_KEY，?在 .env 文件中配置。')

# ?置 Proxy (如果需要，Gemini Python SDK ?? HTTP_PROXY/HTTPS_PROXY)
# 注意：Google Generative AI SDK 底?使用 gRPC 或 requests，通常?自??取?境?量

if API_KEY:
    try:
        genai.configure(api_key=API_KEY)
    except Exception as e:
        print(f"Gemini 配置??: {e}")

def fetch_telecom_news():
    print('正在抓取新?...')
    try:
        # 加上 verify=False 有?能解?公司?网 SSL 代理??，但有安全??。
        # 如果您的?境 proxy 配置正确，requests ??能正常工作。
        response = requests.get(TARGET_URL, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'xml')
        items = soup.find_all('item')
        
        news_list = []
        # 只取前 10 ?最新新?
        for item in items[:10]:
            title = item.title.text
            link = item.link.text
            pub_date = item.pubDate.text
            news_list.append(f'Title: {title}\nLink: {link}\nDate: {pub_date}')
        
        return news_list
    except Exception as e:
        print(f'抓取新?失?: {e}')
        return []

def summarize_news(news_items):
    if not news_items:
        return '今日?相?新?或抓取失?。'
    
    if not API_KEY:
        return '?法生成摘要：缺少 Gemini API Key。\n' + '\n'.join(news_items[:3])

    print('正在使用 Gemini 生成摘要...')
    
    prompt = f'''
    ?作?一位?信??分析?，根据以下抓取到的台??信??新?列表，
    撰?一份?要的「每日?信情?摘要」。
    
    要求：
    1. 重???市???、???手?作、政策?化。
    2. ?气??、精?。
    3. 如果有些新?不重要可以忽略。
    4. 繁体中文?出。
    
    新?列表：
    {chr(10).join(news_items)}
    '''
    
    try:
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f'生成摘要??生??: {e}'

def job():
    print(f'?始?行每日任?: {datetime.datetime.now()}')
    news = fetch_telecom_news()
    summary = summarize_news(news)
    
    today_str = datetime.datetime.now().strftime('%Y-%m-%d')
    filename = f'daily_report_{today_str}.md'
    
    content = f'''# 每日?信情? - {today_str}

## AI 摘要
{summary}

## 原始新?列表
'''
    for n in news:
        content += f'- {n}\n'
        
    content += '\n---\n由 Copilot 生成'
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
        
    print(f'?告已生成: {filename}')

if __name__ == '__main__':
    print('?信新? AI 摘要机器人(Gemini版) 已??...')
    print('按 Ctrl+C 停止。')
    
    # 立即?行一次以便??
    job()
    
    #哪怕是定時抓取，也設為每天早上 09:00 (可自行調整)
    schedule.every().day.at('09:00').do(job)
    
    while True:
        schedule.run_pending()
        time.sleep(60)
