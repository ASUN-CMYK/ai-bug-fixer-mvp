import os
import git

class GitRepo:
    def __init__(self, repo_path):
        self.repo = git.Repo(repo_path)

    def get_tree(self, max_depth=4):
        lines = []
        for root, dirs, files in os.walk(self.repo.working_dir):
            dirs[:] = [d for d in dirs if not d.startswith('.')]
            level = root.replace(self.repo.working_dir, '').count(os.sep)
            if level > max_depth: continue
            indent = '  ' * level
            lines.append(f"{indent}{os.path.basename(root)}/")
            for f in files:
                lines.append(f"{'  '*(level+1)}{f}")
        return '\n'.join(lines)

    def recent_commits(self, n=10):
        commits = list(self.repo.iter_commits('HEAD', max_count=n))
        log = []
        for c in commits:
            log.append(f"{c.hexsha[:8]} {c.author.name} {c.message.splitlines()[0]}")
        return '\n'.join(log)
