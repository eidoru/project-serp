"""Does Git hold this exact file? Asked in the file's own folder, because countries/ can be a repository of its own."""
import subprocess
from pathlib import Path


def unsaved(path):
    """Why the file must not be overwritten yet, or "" when its last commit holds exactly what is on disk."""
    p = Path(path).resolve()
    git = lambda *a: subprocess.run(["git", "-C", str(p.parent), *a, "--", p.name], capture_output=True, text=True)
    if git("ls-files", "--error-unmatch").returncode:
        return "is not in Git"
    r = git("status", "--porcelain")
    return "has changes Git doesn't have yet" if r.returncode or r.stdout.strip() else ""
