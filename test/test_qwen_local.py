import requests
import json
import time

# ============ 配置 ============
OLLAMA_HOST = "http://192.168.2.200:11434"
MODEL_NAME = "qwen3.5:2b"
PROMPT = "你好，请简单介绍一下你自己并说说春天的美。"
# ==============================

print(f"正在向 {MODEL_NAME} 发起请求...\n")

try:
    start_time = time.time()
    thinking_start = None
    thinking_end = None
    answer_start = None

    # 使用 Ollama 原生 /api/chat 接口，stream 模式
    response = requests.post(
        f"{OLLAMA_HOST}/api/chat",
        json={
            "model": MODEL_NAME,
            "messages": [{"role": "user", "content": PROMPT}],
            "stream": True,
        },
        stream=True,
    )
    response.raise_for_status()

    in_thinking = False
    thinking_content = []
    answer_content = []

    for line in response.iter_lines():
        if not line:
            continue
        data = json.loads(line)

        msg = data.get("message", {})
        content = msg.get("content", "")
        
        # Qwen3.5 的思考过程会包裹在 <think>...</think> 标签中
        if "<think>" in content:
            in_thinking = True
            if thinking_start is None:
                thinking_start = time.time()
            print("💭 【思考过程】" + "-" * 30)
            content = content.replace("<think>", "")

        if "</think>" in content:
            in_thinking = False
            thinking_end = time.time()
            content = content.replace("</think>", "")
            if content.strip():
                thinking_content.append(content)
                print(content, end="", flush=True)
            print(f"\n💭 【思考结束】" + "-" * 30)
            print(f"⏱️  思考耗时: {thinking_end - thinking_start:.2f} 秒\n")
            print("✅ 【正式回答】" + "=" * 30)
            answer_start = time.time()
            continue

        if in_thinking:
            thinking_content.append(content)
            print(content, end="", flush=True)
        elif content:
            if answer_start is None:
                answer_start = time.time()
                print("✅ 【正式回答】" + "=" * 30)
            answer_content.append(content)
            print(content, end="", flush=True)

        # 检查是否结束
        if data.get("done", False):
            break

    end_time = time.time()

    # ====== 打印统计信息 ======
    print("\n" + "=" * 40)
    print("📊 【性能统计】")
    print(f"   模型:       {MODEL_NAME}")
    
    thinking_text = "".join(thinking_content)
    answer_text = "".join(answer_content)

    if thinking_start and thinking_end:
        t_duration = thinking_end - thinking_start
        print(f"   思考耗时:   {t_duration:.2f} 秒 ({len(thinking_text)} 字)")
        if t_duration > 0:
            print(f"   思考速度:   {len(thinking_text) / t_duration:.1f} 字/秒")

    if answer_start:
        a_duration = end_time - answer_start
        print(f"   回答耗时:   {a_duration:.2f} 秒 ({len(answer_text)} 字)")
        if a_duration > 0:
            print(f"   回答速度:   {len(answer_text) / a_duration:.1f} 字/秒")

    print(f"   总耗时:     {end_time - start_time:.2f} 秒")
    print("=" * 40)

except requests.ConnectionError:
    print(f"\n[错误] 无法连接到 {OLLAMA_HOST}")
    print("检查建议：")
    print("1. 确保 Linux 服务器 (192.168.2.200) 的 11434 端口防火墙已开放。")
    print("2. 确保 Docker 容器 'ollama' 正在运行。")
except Exception as e:
    print(f"\n[错误] {e}")
