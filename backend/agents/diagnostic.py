from utils.llm_client import LLMClient
import yaml

DIAG_SYSTEM = "你是一位资深后端工程师，根据错误日志、堆栈、用户反馈、代码上下文、仓库结构和最近提交历史，用YAML输出诊断结果，包含字段：file、line、error_type、root_cause、fix_direction。"

class DiagnosticAgent:
    def __init__(self):
        self.llm = LLMClient(temperature=0.2)

    def run(self, error_log, stack, feedback, code_context, repo_tree, commits):
        prompt = f"错误日志: {error_log}\n堆栈: {stack}\n用户反馈: {feedback}\n相关代码: {code_context}\n仓库结构: {repo_tree}\n最近提交: {commits}"
        messages = [
            {"role": "system", "content": DIAG_SYSTEM},
            {"role": "user", "content": prompt}
        ]
        raw = self.llm.chat(messages)
        try:
            return yaml.safe_load(raw)
        except:
            return {"raw": raw}
