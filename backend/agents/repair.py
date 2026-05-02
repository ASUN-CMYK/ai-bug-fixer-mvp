from utils.llm_client import LLMClient
import yaml

REPAIR_SYSTEM = "你是一位代码修复专家。根据诊断结果和原文件内容，生成最小修复补丁（统一diff格式，用```diff包裹）和pytest回归测试（```python包裹）。"

class RepairAgent:
    def __init__(self):
        self.llm = LLMClient(temperature=0.1)

    def run(self, diagnostic, file_content):
        diag_str = yaml.dump(diagnostic, allow_unicode=True)
        prompt = f"诊断: {diag_str}\n当前文件内容: {file_content}"
        messages = [
            {"role": "system", "content": REPAIR_SYSTEM},
            {"role": "user", "content": prompt}
        ]
        return self.llm.chat(messages)
