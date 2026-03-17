import json
import openai
from tqdm import tqdm

client = openai.OpenAI(base_url="http://localhost:8000/v1", api_key="EMPTY")

# 加载测试数据（人工标注的ground truth）
with open("test_data.json", "r") as f:
    test_data = json.load(f)  # 格式：[{"resume": "...", "expected": {...}}]

def compare_json(actual, expected):
    """比较两个JSON是否一致（忽略顺序）"""
    try:
        actual_dict = json.loads(actual) if isinstance(actual, str) else actual
        expected_dict = json.loads(expected) if isinstance(expected, str) else expected
        return actual_dict == expected_dict
    except:
        return False

correct = 0
for item in tqdm(test_data, desc="评估中"):
    response = client.chat.completions.create(
        model="./merged_model",
        messages=[
            {"role": "system", "content": "你是一个简历解析助手，输出JSON格式。"},
            {"role": "user", "content": item["resume"]}
        ],
        temperature=0.0
    )
    prediction = response.choices[0].message.content
    if compare_json(prediction, item["expected"]):
        correct += 1

accuracy = correct / len(test_data)
print(f"评估完成，准确率: {accuracy:.2%}")