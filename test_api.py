import requests
import json

# 测试API
url = "http://localhost:8000/api/v1/creation/start"
data = {"core_concept": "废土上的最后一座图书馆"}

print("发送请求...")
response = requests.post(url, json=data)

print(f"状态码: {response.status_code}")
print(f"响应: {json.dumps(response.json(), indent=2, ensure_ascii=False)}")
