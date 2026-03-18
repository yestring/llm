import json
import re
from tqdm import tqdm
from openai import OpenAI

client = OpenAI(
    api_key="",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

system_prompt = """
你是简历解析助手。
从简历中提取字段：

name
phone
email
education
experience_years
skills

只输出 JSON。
"""

with open(r"C:\Users\93103\PycharmProjects\resume-llm-project\data\raw_resumes.txt", "r", encoding="utf8") as f:
    raw_resumes = f.readlines()

train_data = []

for resume in tqdm(raw_resumes):

    resume = resume.strip()

    if resume == "":
        continue

    response = client.chat.completions.create(
        model="qwen-max",
        messages=[
            {"role":"system","content":system_prompt},
            {"role":"user","content":resume}
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    try:

        json_str = re.search(r"\{.*\}", result, re.S).group()

        parsed = json.loads(json_str)

        item={
            "messages":[
                {"role":"system","content":"你是简历解析助手"},
                {"role":"user","content":resume},
                {"role":"assistant","content":json.dumps(parsed,ensure_ascii=False)}
            ]
        }

        train_data.append(item)

    except:

        print("解析失败:",result)

with open(r"C:\Users\93103\PycharmProjects\resume-llm-project\data\train.jsonl","w",encoding="utf8") as f:

    for x in train_data:

        f.write(json.dumps(x,ensure_ascii=False)+"\n")

print("生成训练数据:",len(train_data))