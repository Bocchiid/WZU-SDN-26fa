import requests
import urllib3
from dnac_config import DNAC_IP
from gettoken import get_auth_token

urllib3.disable_warnings()

def get_device_int(device_id):
    token = get_auth_token()
    url = f"https://{DNAC_IP}/api/v1/interface"
    hdr = {'x-auth-token': token, 'content-type': 'application/json'}
    
    querystring = {'macAddress': device_id} 
    
    resp = requests.get(url, headers=hdr, params=querystring, verify=False)
    interface_info_json = resp.json()
    print_interface_info(interface_info_json)

def print_interface_info(interface_info):
    print('{0:20}{1:10}{2:12}{3:15}{4:10}{5:10}{6:15}'.format(
        "portName", "vlanId", "portMode", "portType", "duplex", "status", "lastUpdated"))
    
    for intf in interface_info['response']:
        print('{0:20}{1:10}{2:12}{3:15}{4:10}{5:10}{6:15}'.format(
            str(intf.get('portName', '')),
            str(intf.get('vlanId', '')),
            str(intf.get('portMode', '')),
            str(intf.get('portType', '')),
            str(intf.get('duplex', '')),
            str(intf.get('status', '')),
            str(intf.get('lastUpdated', ''))))

if __name__ == "__main__":
    target_mac = "52:54:00:02:19:54" # 替换为你实际的 MAC
    get_device_int(target_mac)