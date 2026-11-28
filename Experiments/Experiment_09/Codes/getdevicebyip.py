import requests
import urllib3
import json
from dnac_config import DNAC_IP
from gettoken import get_auth_token

urllib3.disable_warnings()

def get_device_by_ip(ip_address):
    token = get_auth_token()
    url = f"https://{DNAC_IP}/dna/intent/api/v1/network-device"
    hdr = {'x-auth-token': token, 'content-type': 'application/json'}
    querystring = {"managementIpAddress": ip_address}
    
    resp = requests.get(url, headers=hdr, params=querystring, verify=False)
    return resp.json()

if __name__ == "__main__":
    target_ip = "10.10.20.175" # 替换为实际的设备列表的设备IP
    device_info = get_device_by_ip(target_ip)
    
    print(json.dumps(device_info, indent=4))