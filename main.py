import os
import requests
import json
import shodan
from dotenv import load_dotenv

load_dotenv() 

paramsProxyCheck = {
    "key": os.getenv("ProxyCheckKey"),
    'days': 7, 
}
ip = input()

def getIPInfo(url, ip, paramsUrl = None):
    response = requests.get(url + ip, params=paramsUrl)
    response.raise_for_status()
    return json.dumps(response.json(), indent=4, ensure_ascii=False)

# print(getIPInfo(os.getenv("ProxyCheckURL"), ip, paramsProxyCheck))

apiShodan = shodan.Shodan(os.getenv("ShodanKey"))
info = apiShodan.host(str(ip))
print(json.dumps(info, indent=4, ensure_ascii=False))