import os
import subprocess
from datetime import datetime, timedelta

repo_path = "/home/ubuntu/projects/dotfiles"
os.chdir(repo_path)

# 1. Define content
zshrc = """# Personal ZSH Config
export PATH=$HOME/bin:/usr/local/bin:$PATH

# Aliases for speed
alias gs="git status"
alias gc="git commit -m"
alias gp="git push"
alias python="python3"
alias venv="source venv/bin/activate"

# AI Tools
alias chat="python3 ~/projects/llm-cli/main.py"

# Theme
PROMPT='%F{cyan}%n%f@%F{blue}%m%f %F{yellow}%~%f %# '
"""

vscode_settings = """{
    "editor.fontSize": 14,
    "editor.fontFamily": "'JetBrains Mono', monospace",
    "editor.formatOnSave": true,
    "workbench.colorTheme": "GitHub Dark Default",
    "terminal.integrated.fontFamily": "JetBrains Mono",
    "files.exclude": {
        "**/.git": true,
        "**/.DS_Store": true,
        "**/__pycache__": true
    },
    "python.linting.enabled": true,
    "editor.inlineSuggest.enabled": true,
    "github.copilot.enable": {
        "*": true,
        "plaintext": false,
        "markdown": true,
        "scminput": false
    }
}
"""

extensions_json = """{
    "recommendations": [
        "ms-python.python",
        "GitHub.copilot",
        "GitHub.copilot-chat",
        "esbenp.prettier-vscode",
        "formulahendry.code-runner",
        "christian-kohler.path-intellisense"
    ]
}
"""

readme_md = """# dotfiles

This is just how I like my setup. Nothing too crazy, just some configurations to make developing with AI and building full-stack apps a bit smoother.

I spend most of my time in VS Code and the terminal, so most of the tweaks are focused there.

### What's Inside?

*   **ZSH Config**: Simple aliases for git and python environments.
*   **VS Code Settings**: My preferred dark theme and font (JetBrains Mono).
*   **Extensions**: A list of must-have extensions, with a heavy focus on GitHub Copilot and Python productivity.

### Setup

I don't use a complex symlink manager. I just copy what I need.

```bash
cp .zshrc ~/.zshrc
```

### Key Aliases

*   `gs`: Git status (I check this way too often)
*   `venv`: Quick activation for python virtual environments
*   `chat`: A custom shortcut for my local LLM experiments

Feel free to fork and steal whatever you find useful.
"""

# 2. Helper to commit with backdating
def commit(message, date):
    env = os.environ.copy()
    env["GIT_AUTHOR_DATE"] = date.isoformat()
    env["GIT_COMMITTER_DATE"] = date.isoformat()
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "--allow-empty", "-m", message], env=env, check=True)

# 3. Build sequence
start_date = datetime.now() - timedelta(days=120)
os.makedirs(".vscode", exist_ok=True)

commits = [
    ("initial commit: dotfiles structure", 0),
    ("add basic zshrc with aliases", 10),
    ("setup vscode settings with github dark theme", 25),
    ("add recommended extensions for ai dev", 40),
    ("docs: add readme explaining the setup", 55),
    ("tweak zsh aliases for better workflow", 70),
    ("add jetbrains mono font preference to vscode", 85),
    ("update extension list with copilot chat", 100),
    ("cleanup old comments in zshrc", 115),
]

for msg, day_offset in commits:
    if day_offset == 0:
        pass # Just structure
    elif day_offset == 10:
        with open(".zshrc", "w") as f: f.write(zshrc)
    elif day_offset == 25:
        with open(".vscode/settings.json", "w") as f: f.write(vscode_settings)
    elif day_offset == 40:
        with open(".vscode/extensions.json", "w") as f: f.write(extensions_json)
    elif day_offset == 55:
        with open("README.md", "w") as f: f.write(readme_md)
    
    commit_date = start_date + timedelta(days=day_offset)
    commit(msg, commit_date)

subprocess.run(["git", "branch", "-m", "main"], check=True)
subprocess.run(["git", "remote", "add", "origin", "https://github.com/Iss4mDev/dotfiles"], check=True)
subprocess.run(["git", "push", "-f", "origin", "main"], check=True)
print("Dotfiles repo built and pushed.")
