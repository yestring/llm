from openai import OpenAI
import json

client = OpenAI(
    api_key="EMPTY",
    base_url="http://localhost:8000/v1"
)

def parse_resume(text):

    resp = client.chat.completions.create(

        model="merged_model",

        messages=[
            {"role":"system","content":"你是简历解析助手，输出JSON"},
            {"role":"user","content":text}
        ],

        temperature=0
    )

    result = resp.choices[0].message.content

    try:
        return json.loads(result)

    except:
        return result


resume = "王五，北京大学硕士，5年Python经验，电话13900000000"

print(parse_resume(resume))