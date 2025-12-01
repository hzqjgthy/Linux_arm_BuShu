"""
requests 流式输出

"""

import requests
import base64

with open("/home/stt/2dd1154eee8593d5984222d5989adb6.png", "rb") as f:
    image_base64 = base64.b64encode(f.read()).decode()

response = requests.post("http://localhost:11434/api/generate", json={
    "model": "qwen3-vl:4b",
    "prompt": "描述这张图片中的内容",
    "images": [image_base64],
    "stream": True
}, stream=True)

# 流式处理
for line in response.iter_lines():
    if line:
        import json
        data = json.loads(line)
        print(data.get("response", ""), end="", flush=True)
print()  # 换行


