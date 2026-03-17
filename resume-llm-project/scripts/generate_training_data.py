import json
from tqdm import tqdm
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

system_prompt = """
你是一个简历信息抽取助手。
请从简历中提取以下字段，并输出JSON：

name
phone
email
education
experience_years
skills
"""

raw_resumes = [
"张三，电话13800138000，邮箱zhangsan@email.com，北京大学计算机硕士，5年Java开发经验，熟悉Spring Cloud。",
"李四，电话18512345678，上海交通大学本科，3年产品经理经验，熟悉Axure。"
]

train_data = []

for resume in tqdm(raw_resumes):

    response = client.chat.completions.create(
        model="qwen-max",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": resume}
        ],
        temperature=0
    )

    result = response.choices[0].message.content

    try:
        parsed = json.loads(result)

        item = {
            "messages":[
                {"role":"system","content":"你是简历解析助手"},
                {"role":"user","content":resume},
                {"role":"assistant","content":json.dumps(parsed,ensure_ascii=False)}
            ]
        }

        train_data.append(item)

    except:
        continue

with open("data/train.jsonl","w",encoding="utf8") as f:
    for x in train_data:
        f.write(json.dumps(x,ensure_ascii=False)+"\n")

print("生成数据:",len(train_data))