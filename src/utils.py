import shutil
import subprocess
from pathlib import Path

from constants import PROJECT_NAME, PROJECT_ROOT


def run_cmd(cmd: str, cwd: Path = Path(".")) -> None:
    """Execute shell commands."""
    subprocess.run(cmd, shell=True, check=True, cwd=cwd)


def generate_structure(fresh: bool = False) -> None:
    """Create the physical directory structure."""
    if fresh and PROJECT_ROOT.exists():
        print(f"Cleaning up existing {PROJECT_NAME}...")
        shutil.rmtree(PROJECT_ROOT, ignore_errors=True)

    directories = [
        PROJECT_ROOT,
        PROJECT_ROOT / "apps",
        PROJECT_ROOT / "media",
        PROJECT_ROOT / "static",
    ]
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

    init_file = PROJECT_ROOT / "apps" / "__init__.py"
    if not init_file.exists():
        init_file.touch()


def copy_tree(src: Path, dst: Path) -> None:
    """Recursively copy a directory tree."""
    if src.exists():
        shutil.copytree(src, dst, dirs_exist_ok=True)


def copy_file(src: Path, dst: Path) -> None:
    """Copy a single file."""
    if src.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(src, dst)


def append_to_file(path: Path, content: str, prefix: str = "\n") -> None:
    """Append content to a file."""
    if path.exists():
        with open(path, "a") as f:
            f.write(prefix + content)


def safe_append(path: Path, content: str, marker: str, prefix: str = "\n") -> None:
    """Append content to a file only if the marker is not already present."""
    if not path.exists():
        return

    current_content = read_file(path)
    if marker not in current_content:
        append_to_file(path, content, prefix)


def read_file(path: Path) -> str:
    """Read content from a file."""
    with open(path, "r") as f:
        return f.read()


def write_file(path: Path, content: str) -> None:
    """Write content to a file, creating parent directories if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        f.write(content)
