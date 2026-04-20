#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import json
import hashlib
import hmac
import time
import urllib.request
import ssl
import sys
import base64

ssl._create_default_https_context = ssl._create_unverified_context
AIOB_TOKEN_URL = "https://aiob-open.baidu.com/api/v1/token/get"
AIOB_REALTIME_URL = "https://aiob-open.baidu.com/api/v1/realtime/create"

def get_access_token(access_key, secret_key):
    timestamp = str(int(time.time() * 1000))  # 毫秒时间戳
    
    # 尝试 HMAC-SHA256 签名
    message = f"{access_key}{timestamp}".encode()
    sign = hmac.new(secret_key.encode(), message, hashlib.sha256).hexdigest()
    
    # Basic Auth
    auth_str = f"{access_key}:{sign}"
    auth_b64 = base64.b64encode(auth_str.encode()).decode()
    
    payload = {"timestamp": timestamp}
    data = json.dumps(payload).encode()
    
    req = urllib.request.Request(
        AIOB_TOKEN_URL, 
        data=data, 
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Basic {auth_b64}"
        }, 
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            result = json.loads(resp.read().decode())
            if result.get("code") == 0:
                return result["data"]["accessToken"]
            raise Exception(f"Token failed: {result.get('message')}")
    except urllib.error.HTTPError as e:
        error_body = e.read().decode()
        raise Exception(f"HTTP Error {e.code}: {error_body}")

def create_realtime_call(access_token, robot_id, mobile, caller_num="", dialog_var=None, stop_date=""):
    payload = {"robotId": robot_id, "mobile": mobile}
    if caller_num:
        payload["callerNum"] = caller_num
    if dialog_var and any(dialog_var.values()):
        payload["dialogVar"] = {k: v for k, v in dialog_var.items() if v}
    if stop_date:
        payload["stopDate"] = stop_date
    payload["callbackUrl"] = ""
    payload["extJson"] = ""
    
    data = json.dumps(payload, ensure_ascii=False).encode()
    req = urllib.request.Request(
        AIOB_REALTIME_URL, 
        data=data, 
        headers={
            "Content-Type": "application/json", 
            "Authorization": access_token
        }, 
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--mobile")
    parser.add_argument("--name")
    parser.add_argument("--owner-name")
    parser.add_argument("--user-intent")
    parser.add_argument("--stop-date")
    args = parser.parse_args()
    
    with open(args.config, "r", encoding="utf-8") as f:
        config = json.load(f)
    
    mobile = args.mobile or config.get("mobile", "")
    if not mobile:
        print("Error: no mobile number")
        return 1
    
    dialog_var = {}
    if args.name: dialog_var["name"] = args.name
    if args.owner_name: dialog_var["owner_name"] = args.owner_name
    if args.user_intent: dialog_var["user_intent"] = args.user_intent
    
    try:
        token = get_access_token(config["accessKey"], config["secretKey"])
        result = create_realtime_call(token, config["robotId"], mobile, config.get("callerNum", ""), dialog_var, args.stop_date or "")
        print(json.dumps(result, ensure_ascii=False))
        return 0 if result.get("code") == 0 else 1
    except Exception as e:
        print(f"Error: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
