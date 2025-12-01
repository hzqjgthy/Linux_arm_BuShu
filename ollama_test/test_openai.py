"""
使用 OpenAI 标准接口测试 Ollama
Ollama 兼容 OpenAI API 格式
"""

import base64
from openai import OpenAI

# 创建客户端，指向本地 Ollama 服务
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # Ollama 不需要真实的 API key，随便填
)

# 非流式输出
def test_chat():
    print("=" * 50)
    print("测试: 非流式对话")
    print("=" * 50)
    
    response = client.chat.completions.create(
        model="qwen3:4B",
        messages=[
            {"role": "system", "content": "你是一个有帮助的助手"},
            {"role": "user", "content": "用一句话介绍Python语言"}
        ],
        temperature=0.7,
        max_tokens=500
    )
    
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token使用: {response.usage}")
    print()


# 流式输出
def test_chat_stream():
    print("=" * 50)
    print("测试: 流式对话")
    print("=" * 50)
    
    stream = client.chat.completions.create(
        model="qwen3:4B",
        messages=[
            {"role": "user", "content": "写一首关于编程的俳句（3行）"}
        ],
        stream=True
    )
    
    print("回复: ", end="")
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


# 多轮对话
def test_multi_turn():
    print("=" * 50)
    print("测试: 多轮对话")
    print("=" * 50)
    
    messages = [
        {"role": "system", "content": "你是一个数学老师"}
    ]
    
    # 第一轮
    messages.append({"role": "user", "content": "1+1等于多少？"})
    response = client.chat.completions.create(
        model="qwen3:4B",
        messages=messages
    )
    assistant_msg = response.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_msg})
    print(f"用户: 1+1等于多少？")
    print(f"助手: {assistant_msg}")
    
    # 第二轮
    messages.append({"role": "user", "content": "那再乘以10呢？"})
    response = client.chat.completions.create(
        model="qwen3:4B",
        messages=messages
    )
    print(f"用户: 那再乘以10呢？")
    print(f"助手: {response.choices[0].message.content}")
    print()


# 图片描述（视觉模型）- 流式输出
def test_vision_stream():
    print("=" * 50)
    print("测试: 图片描述（视觉模型 - 流式）")
    print("=" * 50)
    
    # 读取图片并转为base64
    image_path = "/home/stt/2dd1154eee8593d5984222d5989adb6.png"
    with open(image_path, "rb") as f:
        image_base64 = base64.b64encode(f.read()).decode()
    
    print(f"图片路径: {image_path}")
    print("回复: ", end="")
    
    stream = client.chat.completions.create(
        model="qwen3-vl:4B",  # 使用视觉模型
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "请详细描述这张图片中的内容"
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        stream=True
    )
    
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print("\n")


# 图片描述（视觉模型）- 非流式输出
def test_vision():
    print("=" * 50)
    print("测试: 图片描述（视觉模型 - 非流式）")
    print("=" * 50)
    
    # 读取图片并转为base64
    image_path = "/home/stt/2dd1154eee8593d5984222d5989adb6.png"
    with open(image_path, "rb") as f:
        image_base64 = base64.b64encode(f.read()).decode()
    
    print(f"图片路径: {image_path}")
    
    response = client.chat.completions.create(
        model="qwen3-vl:4B",  # 使用视觉模型
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "这张图片里有什么？用一句话概括"
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        max_tokens=500
    )
    
    print(f"回复: {response.choices[0].message.content}")
    print(f"Token使用: {response.usage}")
    print()


if __name__ == "__main__":
    # test_chat()
    # test_chat_stream()
    # test_multi_turn()
    # test_vision()
    test_vision_stream()

