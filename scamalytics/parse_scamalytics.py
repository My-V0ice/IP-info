import json
import requests
from bs4 import BeautifulSoup

def getInfoFromScamalytics(ip):
    responce = requests.get('https://scamalytics.com/ip/' + ip, timeout=10)
    responce.raise_for_status()

    html = BeautifulSoup(responce.text, "html.parser")

    table = html.find("table")

    data = {}
    rows = table.find_all('tr')
    current_title = None

    for row in rows:
        title = row.find('th', class_="title")
        subtitle = row.find('th', class_=None)
        value = row.find('td')

        if title is not None:
            current_title = title.get_text(strip=True)
            data[current_title] = {}

        if subtitle is not None and value is not None:
            data[current_title][subtitle.get_text(strip=True)] = value.get_text(strip=True)

    return json.dumps(data, indent=4, ensure_ascii=False) 
