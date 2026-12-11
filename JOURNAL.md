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