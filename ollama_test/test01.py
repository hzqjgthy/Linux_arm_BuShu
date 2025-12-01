"""
requests 非流式输出

"""


import requests
import base64

# 读取图片
with open("/home/stt/2dd1154eee8593d5984222d5989adb6.png", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode()

response = requests.post("http://localhost:11434/api/generate", json={
    "model": "qwen3-vl:4b",
    "prompt": "描述这张图片中的内容",
    "images": [image_base64],
    "stream": False
})
print(response.json()["response"])

