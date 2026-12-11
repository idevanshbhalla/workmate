# WorkMate — Development Journal

## Phase 0: Environment Setup

**Environment:** Windows 11 + WSL2 (Ubuntu)
**Python:** 3.12
**Package Manager:** uv
**Version Control:** Git + GitHub

### 1. Set Up WSL2 and Ubuntu

Run in Windows PowerShell:

```powershell
wsl --install -d Ubuntu
wsl --list --verbose
wsl -d Ubuntu
```

Verify the Ubuntu installation:

```bash
lsb_release -a
```

### 2. Update Ubuntu and Verify Git

Run inside Ubuntu:

```bash
sudo apt update
sudo apt install -y git curl
git --version
```

### 3. Install uv

Install the Python package and environment manager:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Restart the terminal and verify:

```bash
uv --version
```

### 4. Install Python 3.12

```bash
uv python install 3.12
uv python list --only-installed
```

### 5. Create the Project Directory

Run inside Ubuntu as your normal user:

```bash
cd ~
mkdir -p workmate
cd workmate
pwd
```

Expected location:

```text
/home/<username>/workmate
```

### 6. Initialize Git

```bash
git init -b main
git status
```

Configure your Git identity if it has not already been configured:

```bash
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

### 7. Create Initial Project Files

```bash
touch README.md
touch JOURNAL.md
code .
```

Add the project overview to `README.md` and setup documentation to `JOURNAL.md`.

### 8. Create the First Commit

```bash
git add README.md
git commit -m "docs: add initial project README"
git log --oneline -1
```

### 9. Set Up GitHub Authentication

Install GitHub CLI:

```bash
sudo apt install -y gh
gh --version
```

Authenticate:

```bash
gh auth login
gh auth status
```

Select GitHub.com, HTTPS, and browser authentication. Allow GitHub CLI to authenticate Git operations.

### 10. Connect to GitHub

Create an empty public repository named `workmate` on GitHub.

Connect the local repository:

```bash
git remote add origin https://github.com/YOUR_USERNAME/workmate.git
git remote -v
```

### 11. Push the Project

```bash
git push -u origin main
git status
```

### 12. Save Journal Updates

After updating `JOURNAL.md`:

```bash
git add JOURNAL.md
git commit -m "docs: add development journal"
git push
```

---

## Phase 0 Progress

- [x] WSL2 and Ubuntu setup
- [x] Git installation
- [x] uv installation
- [x] Python 3.12 installation
- [x] Project directory creation
- [x] Git initialization
- [x] README creation
- [x] GitHub repository setup
- [x] Initial push to GitHub
- [ ] Project folder structure
- [ ] Python virtual environment and dependencies
- [ ] Development configuration
- [ ] Docker and PostgreSQL setup
- [ ] Makefile and verification
- [ ] Phase 0 checkpoint and Git tag `v0.0`

## Repository

https://github.com/idevanshbhalla/workmate

## Phase 0 — Project Structure and Python Environment

### 1. Create the Project Structure

Navigate to the WorkMate project:

```bash
cd ~/workmate
```

Create separate directories for application code and tests:

```bash
mkdir -p app tests
```

Verify the directory structure:

```bash
ls -la
```

**Purpose:**
- `app/` contains the application's source code.
- `tests/` contains automated tests.
- `README.md` contains project documentation.
- `JOURNAL.md` tracks development progress and commands.

**Learning:** Keeping application code and tests separate makes the project easier to maintain and test.

### 2. Create the Python Virtual Environment

Create a virtual environment using Python 3.12:

```bash
uv venv --python 3.12
```

Activate it:

```bash
source .venv/bin/activate
```

Verify the Python version:

```bash
python --version
```

Check which Python interpreter is being used:

```bash
which python
```

Expected interpreter location:

```text
/home/<username>/workmate/.venv/bin/python
```

**Learning:** A virtual environment isolates project dependencies from system-wide Python packages and other projects.

### 3. Initialize the Python Project

Initialize project metadata using uv:

```bash
uv init --bare
```

This creates:

```text
pyproject.toml
```

View the configuration:

```bash
cat pyproject.toml
```

Initial configuration:

```toml
[project]
name = "workmate"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = []
```

**Learning:**
- `pyproject.toml` stores Python project metadata and dependency requirements.
- `name` identifies the project.
- `version` identifies the current project release.
- `requires-python` defines supported Python versions.
- `dependencies` lists required packages.

### 4. Useful Linux Commands Learned

| Command | Purpose |
|---|---|
| `pwd` | Display current directory |
| `cd` | Change directory |
| `ls -la` | List files, including hidden files |
| `mkdir -p` | Create directories |
| `touch` | Create an empty file |
| `cat` | Display file contents |
| `less` | Read files with scrolling |
| `which python` | Locate the active Python interpreter |
| `python --version` | Display Python version |
| `source` | Execute a shell script in the current shell |

### Current Progress

- [x] Project directory created
- [x] Git and GitHub configured
- [x] Application and test directories created
- [x] Python 3.12 virtual environment created
- [x] uv project initialized
- [x] `pyproject.toml` created
- [ ] `.gitignore` configuration
- [ ] Python dependencies
- [ ] Linting and testing configuration
- [ ] PostgreSQL and Docker setup

**Next Step:** Configure `.gitignore` to prevent virtual environments, secrets, and temporary files from being committed to Git.