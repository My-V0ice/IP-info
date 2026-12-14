import os
import requests
import json
from dotenv import load_dotenv

load_dotenv() 

ip = input("Input IP: ")

ProxyCheckURL = os.getenv("ProxyCheckURL")
ProxyCheckKey = os.getenv("ProxyCheckKey")

ShodanURL = os.getenv("ShodanURL")

AbuseIpDbURL = os.getenv('AbuseIpDbURL')
AbuseIpDbKey = os.getenv('AbuseIpDbKey')

paramsProxyCheck = {
    "key": ProxyCheckKey,
    'days': 7, 
}

paramsAbuseipdb = {
    'ipAddress': ip,
    'maxAgeInDays': '90'
}

headersAbuseipdb = {
    'Accept': 'application/json',
    'Key': AbuseIpDbKey,
}

def getIPInfo(url, ip, paramsUrl = None):
    response = requests.get( url + ip, params=paramsUrl)
    response.raise_for_status()
    return json.dumps(response.json(), indent=4, ensure_ascii=False)

def checkFail2Ban(url, headers, paramsURL=None):
    response = requests.request(method="GET", url=url, headers=headers, params=paramsURL)
    decodedResponse = json.loads(response.text)
    return json.dumps(decodedResponse, sort_keys=True, indent=4)


print(getIPInfo(ProxyCheckURL, ip, paramsProxyCheck))
print(getIPInfo(ShodanURL, ip))
print(checkFail2Ban(AbuseIpDbURL, headersAbuseipdb, paramsAbuseipdb))
