import json
import re
from tqdm import tqdm
from openai import OpenAI

client = OpenAI(
    api_key="sk-7ff083cbb4694e258e1dcf8e55cb443a",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# ✅ 强约束 prompt（关键改动）
system_prompt = """
你是一个信息抽取系统，请从简历中提取信息，并严格按照以下JSON格式输出：

{
  "name": string,
  "phone": string,
  "email": string or null,
  "education": string,
  "experience_years": int,
  "skills": list[string]
}

要求：
1. 只能输出JSON，不能有解释
2. experience_years必须是整数（例如：3）
3. skills必须是数组，例如 ["Python","Java"]
4. 如果email不存在，填 null
5. 所有字段必须存在
"""

# ✅ 数据清洗函数（核心）
def normalize_data(parsed):
    try:
        # name
        name = str(parsed.get("name", "")).strip()

        # phone
        phone = str(parsed.get("phone", "")).strip()

        # email
        email = parsed.get("email", None)
        if email == "" or email == "null":
            email = None

        # education
        education = str(parsed.get("education", "")).strip()

        # experience_years（统一为int）
        exp = parsed.get("experience_years", 0)
        if isinstance(exp, str):
            exp = re.findall(r"\d+", exp)
            exp = int(exp[0]) if exp else 0

        # skills（统一为list）
        skills = parsed.get("skills", [])
        if isinstance(skills, str):
            skills = re.split(r"[，,、 ]+", skills)
        skills = [s.strip() for s in skills if s.strip() != ""]

        # ✅ 基础过滤（避免垃圾数据）
        if not name or not phone or exp <= 0 or len(skills) == 0:
            return None

        return {
            "name": name,
            "phone": phone,
            "email": email,
            "education": education,
            "experience_years": exp,
            "skills": skills
        }

    except:
        return None


with open(r"C:\Users\93103\PycharmProjects\resume-llm-project\data\raw_resumes.txt", "r", encoding="utf8") as f:
    raw_resumes = f.readlines()

train_data = []

for resume in tqdm(raw_resumes):

    resume = resume.strip()
    if resume == "":
        continue

    try:
        response = client.chat.completions.create(
            model="qwen-plus",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": resume}
            ],
            temperature=0
        )

        result = response.choices[0].message.content

        # ✅ 提取JSON
        match = re.search(r"\{.*\}", result, re.S)
        if not match:
            print("无JSON:", result)
            continue

        parsed = json.loads(match.group())

        # ✅ 数据标准化
        normalized = normalize_data(parsed)

        if normalized is None:
            print("数据过滤:", parsed)
            continue

        # ✅ 构造训练样本
        item = {
            "messages": [
                {"role": "system", "content": "你是简历解析助手"},
                {"role": "user", "content": resume},
                {"role": "assistant", "content": json.dumps(normalized, ensure_ascii=False)}
            ]
        }

        train_data.append(item)

    except Exception as e:
        print("解析失败:", e)

# ✅ 保存
output_path = r"C:\Users\93103\PycharmProjects\resume-llm-project\data\train.jsonl"

with open(output_path, "w", encoding="utf8") as f:
    for x in train_data:
        f.write(json.dumps(x, ensure_ascii=False) + "\n")

print("生成训练数据:", len(train_data))