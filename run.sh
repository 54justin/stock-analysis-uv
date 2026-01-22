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

echo "Setting up environment for TW Stock Analysis..."

# 切?到?本所在目?
cd "$(dirname "$0")"

# 建立 venv (如果不存在)
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment using uv..."
    uv venv
fi

# 激活 venv
source .venv/bin/activate

# 安?依?
echo "Installing dependencies..."
uv pip install -q pandas yfinance

# ?行程序
echo "Running analysis..."
python main.py "$@"
