import re, yaml
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from schemas import TaskRequest, TaskResponse
from database import init_db, create_task, update_task, get_task, list_tasks
from agents.diagnostic import DiagnosticAgent
from agents.repair import RepairAgent
from agents.reviewer import ReviewerAgent
from tools.git_utils import GitRepo
from tools.code_utils import find_files, read_file
from utils.config import Config
from utils.feishu import send_notification
import logging

logging.basicConfig(level=logging.INFO)

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

init_db()

def extract_keywords(stack):
    return list(set(re.findall(r'at (\S+?)\.(\S+?)\(', stack)))

def parse_patch_test(reply):
    patch = test = ""
    m = re.search(r'```diff\n(.*?)```', reply, re.DOTALL)
    if m: patch = m.group(1)
    m = re.search(r'```python\n(.*?)```', reply, re.DOTALL)
    if m: test = m.group(1)
    return patch, test

async def run_agents(task_id, error_log, stack, feedback):
    update_task(task_id, status="running")
    try:
        repo = GitRepo(Config.REPO_PATH)
        tree = repo.get_tree()
        commits = repo.recent_commits(Config.MAX_COMMITS)
        keywords = extract_keywords(stack)
        files = find_files(Config.REPO_PATH, keywords)
        ctx = ""
        for f in files[:5]:
            ctx += f"\n--- {f} ---\n{read_file(Config.REPO_PATH, f)}"
        diag_agent = DiagnosticAgent()
        diagnostic = diag_agent.run(error_log, stack, feedback, ctx, tree, commits)
        update_task(task_id, diagnostic=yaml.dump(diagnostic, allow_unicode=True))
        file_path = diagnostic.get("file", "") if isinstance(diagnostic, dict) else ""
        file_content = read_file(Config.REPO_PATH, file_path) if file_path else ""
        repair_agent = RepairAgent()
        repair_output = repair_agent.run(diagnostic, file_content)
        patch, test = parse_patch_test(repair_output)
        update_task(task_id, patch=patch, test=test)
        reviewer_agent = ReviewerAgent()
        review = reviewer_agent.run(yaml.dump(diagnostic, allow_unicode=True), patch, test)
        update_task(task_id, review=review, status="completed")
        send_notification(task_id, "completed", f"文件:{file_path}")
    except Exception as e:
        update_task(task_id, status="failed", review=str(e))
        send_notification(task_id, "failed", str(e))

@app.post("/tasks", response_model=TaskResponse)
async def create_new_task(req: TaskRequest, background_tasks: BackgroundTasks):
    tid = create_task(req.error_log, req.stack_trace, req.user_feedback)
    background_tasks.add_task(run_agents, tid, req.error_log, req.stack_trace, req.user_feedback)
    return get_task(tid)

@app.get("/tasks/{task_id}", response_model=TaskResponse)
async def read_task(task_id: int):
    t = get_task(task_id)
    if not t: raise HTTPException(404)
    return t

@app.get("/tasks")
async def read_tasks():
    return list_tasks()
