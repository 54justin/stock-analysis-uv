#!/bin/bash
# 由 Copilot 生成

# ?置 Proxy
export HTTPS_PROXY=http://sproxy.cht.com.tw:8080
export HTTP_PROXY=http://sproxy.cht.com.tw:8080

# ?查 uv 是否存在
if ! command -v uv &> /dev/null; then
    echo "uv not found in current shell. Trying to source cargo env..."
    [ -f "$HOME/.cargo/env" ] && source "$HOME/.cargo/env"
fi

if ! command -v uv &> /dev/null; then
    echo "Error: uv commands not found. Please ensure uv is installed and in your PATH."
    exit 1
fi

echo "Setting up environment for Telecom News Bot (Gemini Edition)..."

# 切?到?本所在目?
cd "$(dirname "$0")"

# 建立 venv (如果不存在)
# 這裡我們使用一個獨立的 venv，避免與其他專案混用
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment using uv..."
    uv venv
    
    # 建立一個提示，提醒使用者設定 .env
    if [ ! -f ".env" ]; then
        echo "Warning: .env file not found. Copying from .env.example..."
        cp .env.example .env
        echo "================================================================"
        echo "IMPORTANT: Please edit .env and set your GEMINI_API_KEY!"
        echo "================================================================"
    fi
fi

# 激活 venv
source .venv/bin/activate

# 安?依?
echo "Installing dependencies..."
# beautifulsoup4解析HTML/XML, lxml?解析器, requests网??求, google-generativeai AI, schedule 定?任?, python-dotenv ?取?境?量
# 移除 openai，加入 google-generativeai
uv pip install -q beautifulsoup4 lxml requests google-generativeai schedule python-dotenv

# ?行程序
echo "Starting News Bot..."
python news_bot.py "$@"
