import requests
import urllib3
import json
import time
from dnac_config import DNAC_IP
from gettoken import get_auth_token
from getdevicelist import get_device_list

urllib3.disable_warnings()

def get_device_uuid_by_hostname(hostname):
    """辅助函数：根据设备名获取 UUID"""
    devices = get_device_list()
    for dev in devices.get('response', []):
        if dev.get('hostname') == hostname:
            return dev.get('id')
    return None

def run_show_command(device_uuid, command):
    """核心函数：下发命令并获取结果"""
    token = get_auth_token()
    url = f"https://{DNAC_IP}/dna/intent/api/v1/network-device-poller/cli/read-request"
    
    hdr = {
        'x-auth-token': token,
        'content-type': 'application/json'
    }
    
    # 构造执行命令的载荷 (注意：必须是 deviceUuids，复数+列表)
    payload = {
        "commands": [command],
        "deviceUuids": [device_uuid]
    }
    
    # 1. 发送 POST 请求下发命令
    resp = requests.post(url, headers=hdr, json=payload, verify=False)
    if resp.status_code != 202:
        print(f"下发命令失败，状态码: {resp.status_code}")
        print(f"返回信息: {resp.text}")
        return
        
    task_id = resp.json()['response']['taskId']
    print(f"命令已下发成功，正在等待设备执行... (Task ID: {task_id})")
    
    # 2. 轮询任务状态
    task_url = f"https://{DNAC_IP}/dna/intent/api/v1/task/{task_id}"
    file_id = None
    
    while True:
        task_resp = requests.get(task_url, headers=hdr, verify=False).json()
        task_info = task_resp['response']
        
        # 如果任务出错
        if task_info.get('isError'):
            print(f"任务执行出错: {task_info.get('failureReason', '未知错误')}")
            return
            
        # 从返回的 progress 结果中提取 fileId
        progress = task_info.get('progress', '')
        if 'fileId' in str(progress):
            try:
                file_id = json.loads(progress).get('fileId')
            except (json.JSONDecodeError, TypeError):
                pass
            if file_id:
                break
                
        print("任务还在执行中，等待 2 秒...")
        time.sleep(2)
        
    if not file_id:
        print("未能获取到结果文件 ID。")
        return

    # 3. 下载命令执行结果
    print(f"执行完成！正在下载结果文件 (File ID: {file_id})...")
    file_url = f"https://{DNAC_IP}/dna/intent/api/v1/file/{file_id}"
    file_resp = requests.get(file_url, headers=hdr, verify=False)
    
    if file_resp.status_code == 200:
        result_data = file_resp.json()
        print("\n" + "="*50)
        print("最终命令执行结果 (纯文本提取版):")
        print("="*50)
        
        # 核心提取逻辑，抛弃外壳 JSON，直接打印设备返回的纯文本
        for item in result_data:
            success_data = item.get('commandResponses', {}).get('SUCCESS', {})
            for cmd, output in success_data.items():
                print(f"\n> 执行命令: {cmd}")
                print("-" * 40)
                print(output)
                print("-" * 40)
    else:
        print(f"下载结果失败，状态码: {file_resp.status_code}")

if __name__ == "__main__":
    # 配置要操作的设备名和命令
    target_device = "sw1" 
    command = "show version" 
    
    print(f"正在查找设备 {target_device} 的 UUID...")
    uuid = get_device_uuid_by_hostname(target_device)
    
    if uuid:
        print(f"找到设备 UUID: {uuid}\n")
        run_show_command(uuid, command)
    else:
        print(f"未找到设备: {target_device}")