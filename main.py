import config
import requests
import json
from shodanDB.shodan import getInfoFormShodan

# ip = input("Input IP: ")

paramsProxyCheck = {
    "key": config.ProxyCheckKey,
    'days': 7, 
}

paramsAbuseipdb = {
    # 'ipAddress': ip,
    'maxAgeInDays': '90'
}

headersAbuseipdb = {
    'Accept': 'application/json',
    'Key': config.AbuseIpDbKey,
}

def getIPInfo(url, ip, paramsUrl = None):
    response = requests.get( url + ip, params=paramsUrl)
    response.raise_for_status()
    return json.dumps(response.json(), indent=4, ensure_ascii=False)

def checkFail2Ban(url, headers, paramsURL=None):
    response = requests.request(method="GET", url=url, headers=headers, params=paramsURL)
    decodedResponse = json.loads(response.text)
    return json.dumps(decodedResponse, sort_keys=True, indent=4)

# print(getInfoFormShodan(ip))
# print(getIPInfo(ProxyCheckURL, ip, paramsProxyCheck))
# print(getIPInfo(config.InternetDBURL, ip))
# print(checkFail2Ban(AbuseIpDbURL, headersAbuseipdb, paramsAbuseipdb))


import requests

headers = {
    "Accept": "application/json",
    "User-Agent": "IP-Scripts/1.0"
}

params = {
    "ip": "85.149.216.76"
}

response = requests.get(
    "https://api.whoip.tw/",
    headers=headers,
    params=params,
    timeout=10
)

print(response.status_code)
print(response.text)
print(response.request.headers)
print(response.headers)