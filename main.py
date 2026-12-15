import config
import requests
import json
from shodanDB.shodan import getInfoFormShodan

ip = input("Input IP: ")

paramsProxyCheck = {
    "key": config.ProxyCheckKey,
    'days': 7, 
}

paramsAbuseipdb = {
    'ipAddress': ip,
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

print(getInfoFormShodan(ip))
# print(getIPInfo(ProxyCheckURL, ip, paramsProxyCheck))
# print(getIPInfo(config.InternetDBURL, ip))
# print(checkFail2Ban(AbuseIpDbURL, headersAbuseipdb, paramsAbuseipdb))
