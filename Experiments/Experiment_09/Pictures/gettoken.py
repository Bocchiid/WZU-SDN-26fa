import requests
from requests.auth import HTTPBasicAuth
from dnac_config import DNAC_IP, USERNAME, PASSWORD
import urllib3

# 禁用自签名证书警告
urllib3.disable_warnings()

def get_auth_token():
    """
    Building out Auth request. Using requests.post to make a call to the Auth Endpoint
    """
    # Endpoint URL
    url = f'https://{DNAC_IP}/dna/system/api/v1/auth/token'
    
    # Make the POST Request
    resp = requests.post(url, auth=HTTPBasicAuth(USERNAME, PASSWORD), verify=False)
    
    # Retrieve the Token from the returned JSON
    token = resp.json()['Token']
    
    # Create a return statement to send the token back for later use
    return token

# Call the function that you have created and retrieve the Token
if __name__ == "__main__":
    token = get_auth_token()
    print("Token Retrieved: {}".format(token))