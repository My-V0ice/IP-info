import requests
from bs4 import BeautifulSoup

# WebTechnologies, Country, City

ip = '144.31.2.3'
responce = requests.get('https://www.shodan.io/host/' + ip, timeout=10)
responce.raise_for_status()

data = {}

soup = BeautifulSoup(responce.text, 'html.parser')

# Получение данных из блока WebTechnologies
categories = soup.find_all("div", class_="category")
for category in categories:
    heading = category.find("div", class_="category-heading")
    technologies = category.find_all("div", class_="technologies")

    technologiesName = []

    for technology in technologies:
        technologiesName.append(technology.get_text(strip=True))

    data[heading.get_text(strip=True)] = technologiesName


print(data)