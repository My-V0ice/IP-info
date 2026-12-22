import json
import requests
from bs4 import BeautifulSoup

ip = '85.149.216.76'

headers = {
    "Accept-Language": "en-US,en;q=0.9"
}

responce = requests.get('https://whoip.tw/', params={"ip": ip}, headers=headers, timeout=10)
responce.raise_for_status()

html = BeautifulSoup(responce.text, "html.parser")

elements = html.find_all('div', class_='result-cell')

data = {}

for el in elements:
    print(el.get_text(strip=True    ))