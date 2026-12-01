import requests
from bs4 import BeautifulSoup

# Target URL for user-emails
user_emails_url = "http://127.0.0.1:1337/user-emails?userid=aa532dbc-c2a9-4976-b7b8-da0511c6eab4"

# Headers for the request
headers = {
    "Host": "127.0.0.1:1337",
    "sec-ch-ua": '"Chromium";v="133", "Not(A:Brand";v="99"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"',
    "Accept-Language": "en-US,en;q=0.9",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Sec-Fetch-Site": "same-origin",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-User": "?1",
    "Sec-Fetch-Dest": "document",
    "Referer": "http://127.0.0.1:1337/login",
    "Accept-Encoding": "gzip, deflate, br",
    "Connection": "keep-alive",
}

# Step 1: Send a GET request to /user-emails
response = requests.get(user_emails_url, headers=headers)

# Check if the request was successful
if response.status_code != 200:
    print(f"Failed to fetch user emails. Status code: {response.status_code}")
    exit()

# Step 2: Parse the HTML response to extract OTPs
soup = BeautifulSoup(response.text, "html.parser")

# Find all <a> tags with href containing "otp="
otp_links = soup.find_all("a", href=lambda href: href and "otp=" in href)

# Extract OTPs from the href attribute
otps = [link["href"].split("otp=")[1] for link in otp_links]

# Print the extracted OTPs
for i, otp in enumerate(otps):
    print(f"OTP {i + 1}: {otp}")