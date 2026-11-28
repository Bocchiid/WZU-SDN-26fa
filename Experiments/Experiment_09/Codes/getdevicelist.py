import requests
import urllib3
import json
from dnac_config import DNAC_IP
from gettoken import get_auth_token

urllib3.disable_warnings()

def get_device_list():
    token = get_auth_token()
    url = f"https://{DNAC_IP}/dna/intent/api/v1/network-device"
    
    hdr = {'x-auth-token': token, 'content-type': 'application/json'}
    
    resp = requests.get(url, headers=hdr, verify=False)
    return resp.json()

if __name__ == "__main__":
    devices = get_device_list()
    print(json.dumps(devices, indent=4))