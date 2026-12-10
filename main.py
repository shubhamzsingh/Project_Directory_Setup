# File: main.py
from pathlib import Path

def setup_project(project_name, folders=None):
    if folders is None:
        folders = ['src', 'data', 'docs', 'tests']
    # validate input
    if not isinstance(project_name, str) or not project_name.strip():
        print('[ERROR] Project name cannot be empty')
        return
    project_name = project_name.strip()
    root = Path(project_name)
    try:
        root.mkdir(parents=True, exist_ok=True)   # create root first
        for folder in folders:
            path = root / folder
            path.mkdir(parents=True, exist_ok=True)
            print(f'[CREATED] {path}')
        readme = root / 'README.md'
        if not readme.exists():
            readme.write_text(f'# {project_name}\nCreated via Python setup utility.\n')
            print(f'[CREATED] {readme}')
    except (OSError, ValueError) as e:
        print(f'[ERROR] {e}')

if __name__ == '__main__':
    setup_project('MyPythonProject')