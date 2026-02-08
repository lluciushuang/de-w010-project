## Git for Beginners

### 1) Install Git

**macOS**

* Homebrew:

  ```bash
  brew install git
  ```

**Linux (Ubuntu/Debian)**

```bash
sudo apt update
sudo apt install -y git
```

**Linux (Fedora)**

```bash
sudo dnf install -y git
```

**Windows**

* Install “Git for Windows” (comes with **Git Bash**) from the official site.
* After install, open **Git Bash**.

### 2) Check installation

```bash
git --version
```

### 3) First-time setup (recommended)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

Check:

```bash
git config --global --list
```

---

## 2) Basic Git usage (clone → branch → checkout → push)

### A. Clone a repo

```bash
git clone git@github.com:oktavianidewi/uc_de_material.git
cd data-engineering-course/module-1/week-1-introduction

```

### B. Create a new branch

```bash
git switch -c week-1/your-name

# equivalent to

git checkout -b week-1/your-name
```

### C. Check what changed

```bash
git status
git diff
```

### D. Stage and commit

```bash
git add .
git commit -m "Describe what you changed"
```

### E. Push your branch to remote

```bash
git push -u origin week-1/your-name
```

After the first push, next time you can do:

```bash
git push
```

### F. Switch branches (checkout)

Modern:

```bash
git switch main
git switch week-1/your-name
```

Older:

```bash
git checkout main
```
