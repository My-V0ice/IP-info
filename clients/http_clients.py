import json
import requests

def getIPInfo(url, ip, paramsUrl = None):
    response = requests.get( url + ip, params=paramsUrl)
    response.raise_for_status()
    return json.dumps(response.json(), indent=4, ensure_ascii=False)