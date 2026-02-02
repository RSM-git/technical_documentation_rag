from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

class QwenModel:
    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen3-0.6B")
        self.model = AutoModelForCausalLM.from_pretrained(
                "Qwen/Qwen3-0.6B",
                torch.dtype=torch.bfloat16,
                device_map="auto"
        )

    def generate(self, prompt):
        inputs = self.tokenizer(prompt, return_tensors="pt").to(self.model.device)
        outputs = self.model.generate(
                **inputs,
                max_new_tokens=300,
                temperature=0.2,
                do_sample=False
        )

        return self.tokenizer.decode(output[0], skip_special_tokens=True)

