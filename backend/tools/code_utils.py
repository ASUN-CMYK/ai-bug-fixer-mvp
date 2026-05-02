from pathlib import Path

def find_files(repo_path, keywords, exts=('.py','.js','.java','.ts')):
    repo = Path(repo_path)
    candidates = []
    for f in repo.rglob('*'):
        if f.suffix in exts:
            try:
                content = f.read_text(encoding='utf-8')
                if any(k in content for k in keywords):
                    candidates.append(str(f.relative_to(repo)))
            except:
                pass
    return candidates[:10]

def read_file(repo_path, file_path, max_len=2000):
    full = Path(repo_path) / file_path
    return full.read_text(encoding='utf-8')[:max_len]
