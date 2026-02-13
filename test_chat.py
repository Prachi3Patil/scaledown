import requests

url = "http://127.0.0.1:8000/chat"
data = {
    "message": "show me schedule",
    "member_name": "John Doe"
}

response = requests.post(url, json=data)
print(response.json())
