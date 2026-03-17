from transformers import AutoModelForCausalLM, AutoTokenizer
from swift import Swift
import torch

base_model = "Qwen/Qwen2.5-7B-Instruct"

model = AutoModelForCausalLM.from_pretrained(
    base_model,
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

model = Swift.from_pretrained(
    model,
    "output/resume_lora/checkpoint-xxx"
)

merged = model.merge_and_unload()

merged.save_pretrained("merged_model")

tokenizer = AutoTokenizer.from_pretrained(base_model)

tokenizer.save_pretrained("merged_model")

print("模型合并完成")