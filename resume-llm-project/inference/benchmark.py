import requests
import time

URL = "http://localhost:8000/v1/chat/completions"

payload = {
"model":"merged_model",
"messages":[{"role":"user","content":"张三 5年java开发经验"}],
"max_tokens":100
}

start = time.time()

for i in range(100):

    requests.post(URL,json=payload)

end = time.time()

print("avg latency:",(end-start)/100)