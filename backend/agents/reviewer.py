from utils.llm_client import LLMClient

REVIEW_SYSTEM = "你是代码审查专家，检查补丁：1.修复正确性 2.安全性 3.回归测试覆盖 4.代码风格。给出简洁意见，通过则说'通过审查'。"

class ReviewerAgent:
    def __init__(self):
        self.llm = LLMClient(temperature=0.0)

    def run(self, diagnostic, patch, test):
        prompt = f"诊断: {diagnostic}\n补丁: {patch}\n测试: {test}"
        messages = [
            {"role": "system", "content": REVIEW_SYSTEM},
            {"role": "user", "content": prompt}
        ]
        return self.llm.chat(messages)
