import os
import requests
import json
from shodan import Shodan
from dotenv import load_dotenv

load_dotenv() 

paramsProxyCheck = {
    "key": os.getenv("ProxyCheckKey"),
    'days': 7, 
}

ip = input("Input IP: ")

def getIPInfo(url, ip, paramsUrl = None):
    response = requests.get(url + ip, params=paramsUrl)
    response.raise_for_status()
    return json.dumps(response.json(), indent=4, ensure_ascii=False)

print(getIPInfo(os.getenv("ProxyCheckURL"), ip, paramsProxyCheck))
print(getIPInfo(os.getenv("ShodanURL"), ip))
