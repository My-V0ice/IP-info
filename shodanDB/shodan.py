from config import InternetDBURL
from clients.http_clients import getIPInfo
from shodanDB.parse_shodan import parseShodan
import json

def getInfoFormShodan(ip):
    internetDB = getIPInfo(InternetDBURL, ip) 
    infoFromShodan = parseShodan(ip)
    data = json.loads(infoFromShodan) | json.loads(internetDB) 

    data = json.dumps(data, indent=4, ensure_ascii=False)
    
    return data
