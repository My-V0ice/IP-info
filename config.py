import os
from dotenv import load_dotenv

load_dotenv() 

ProxyCheckURL = os.getenv("ProxyCheckURL")
ProxyCheckKey = os.getenv("ProxyCheckKey")

InternetDBURL = os.getenv("InternetDBURL")

AbuseIpDbURL = os.getenv('AbuseIpDbURL')
AbuseIpDbKey = os.getenv('AbuseIpDbKey')