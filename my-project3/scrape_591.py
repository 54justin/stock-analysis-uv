# 由 Copilot 生成
import requests
from bs4 import BeautifulSoup
import sys

def scrape_591_kaohsiung_sanmin():
    # Configuration for the search
    # Region 17 = Kaohsiung City (高雄市)
    # Section 258 = Sanmin District (三民區)
    # Kind 1 = Entire Home (整層住家)
    # Shape 2 = Elevator Building (電梯大樓)
    search_params = {
        'is_format_data': 1,
        'is_new_list': 1,
        'type': 1,
        'region': 17,
        'section': 258, 
        'kind': 1,
        'shape': 2,
        'firstRow': 0
    }

    # Headers to mimic a browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    session = requests.Session()

    try:
        # 1. Visit the main rental page to establish session cookies and get CSRF token
        print('Initializing session...')
        response_main = session.get('https://rent.591.com.tw/?region=17', headers=headers, timeout=10)
        response_main.raise_for_status()

        # 2. Extract CSRF Token
        soup = BeautifulSoup(response_main.text, 'html.parser')
        csrf_token = soup.find('meta', {'name': 'csrf-token'})
        
        if csrf_token and csrf_token.get('content'):
            headers['X-CSRF-TOKEN'] = csrf_token['content']
        
        # 3. Request the listing data
        print('Fetching listing data...')
        url_api = 'https://rent.591.com.tw/home/search/rsList'
        response = session.get(url_api, params=search_params, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()
        
        # Parse count
        total_count = 0
        if 'records' in data:
            total_count = data['records'].replace(',', '')
        elif 'data' in data and 'total' in data['data']:
            total_count = data['data']['total']
        
        print('-' * 30)
        print(f'Region: Kaohsiung City, Sanmin District')
        print(f'Filters: Entire Home, Elevator Building')
        print(f'Total Listings Found: {total_count}')
        print('-' * 30)

    except Exception as e:
        print(f'An error occurred: {e}')
        sys.exit(1)

if __name__ == '__main__':
    scrape_591_kaohsiung_sanmin()
