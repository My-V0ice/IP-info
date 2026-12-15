import requests
import json
from bs4 import BeautifulSoup


def parseShodan(ip):
    responce = requests.get('https://www.shodan.io/host/' + ip, timeout=10)
    responce.raise_for_status()

    webTechnologies  = {}

    soup = BeautifulSoup(responce.text, 'html.parser')

    # Получение данных из блока WebTechnologies
    categories = soup.find_all("div", class_="category")
    for category in categories:
        heading = category.find("div", class_="category-heading")
        technologies = category.find_all("div", class_="technologies")

        technologiesName = []

        for technology in technologies:
            technologiesName.append(technology.get_text(strip=True))

        webTechnologies[heading.get_text(strip=True)] = technologiesName

    generalInformation = {
        'Country': None,
        'City': None,
        'Organization': None,
        'ISP': None,
        'ASN': None,
    }

    informationBlock = soup.find('div', class_='grid-table')
    valuesInfo = informationBlock.select('a[href^="/search"]')

    for key, value in zip(generalInformation, valuesInfo):
        generalInformation[key] = value.get_text(strip=True)

    data = generalInformation | webTechnologies
    data = json.dumps(data, indent=4, ensure_ascii=False)
    
    return data 
