# Git & Docker Assignment for Beginners

## Assignment Overview
This assignment has two main parts: **Git** and **Docker**. For each step, you must:
1. Complete the task
2. Take a screenshot showing proof of completion
3. Answer the conceptual questions to demonstrate understanding

**Submission format:** A document (PDF or Word) containing all screenshots and written answers to UC e-learning system.

---

## Part 1: Git Fundamentals

### Section A: Installation & Setup (10 points)

#### Task 1.1: Install Git

**Proof Required:**
- Screenshot of the output from `git --version`

**Understanding Questions:**
1. What is Git and why do software developers use it?

---

### Section B: Working with Repositories (20 points)

#### Task 2.1: Clone a Repository
Clone the course repository to your local machine.

```bash
git clone git@github.com:oktavianidewi/uc-de-material.git
cd uc-de-material/module-1/week-1-introduction
```


**Understanding Questions:**
1. What does "cloning" a repository mean? What gets downloaded to your computer?
2. What's the difference between cloning via HTTPS vs SSH (the `git@github.com` format)?
3. What is the "remote" repository vs "local" repository?

---

#### Task 2.2: Create and Switch to a New Branch
Create a new branch with your name.

```bash
git switch -c week-1/your-name
# or 
git checkout -b week-1/your-name
```

**Proof Required:**
- Screenshot showing the output of `git status`

**Understanding Questions:**
1. What is a branch in Git and why do we use branches?
2. Why is it better to work on a branch instead of directly on `main`?

---

#### Task 2.3: Make Changes and Check Status
On your branch `week-1/your-name`, move to directory `module-1/week-1/sandbox`. Create a new file called `hello.txt` with your name in it.

```bash
cd module-1/week-1/sandbox
```

**Steps:**
1. Create the file: `echo "Hello, my name is [Your Name]" > hello.txt`
2. Check status: `git status`
3. Check differences: `git diff`

**Proof Required:**
- Screenshot of `git status` output showing the untracked file

**Understanding Questions:**
1. What does `git status` tell you?
2. What does "untracked file" mean?

---

#### Task 2.4: Stage and Commit Changes
Add and commit your file.

```bash
git add hello.txt
git status
git commit -m "Add hello.txt with my name"
```

**Proof Required:**
- Screenshot of `git status` after `git add` (showing staged changes)
- Screenshot of the commit message output

**Understanding Questions:**
1. Why do we need to `git add` before `git commit`? Why have two steps?
2. What does a commit represent in Git?
3. What would happen if you used `git add .` instead of `git add hello.txt`?

---

#### Task 2.5: Push Your Branch

***Make sure you are in branch: `week-1/your-name`. ***
Then, push your branch to the remote repository.

```bash
git push -u origin week-1/your-name
```

**Proof Required:**
- Screenshot of the `git push` output showing successful push
- Screenshot from GitHub showing your new branch exists (navigate to the repository on GitHub and show the branch dropdown)

**Understanding Questions:**
1. What does `push` do in Git?
2. What does `-u origin` mean in the push command?

---

#### Task 2.6: Switch Between Branches
Practice switching between branches.

```bash
git switch main
git switch week-1/your-name

# or 

git checkout main
git checkout week-1/your-name
```

**Understanding Questions:**
1. What happens to your files when you switch to `main` branch?


---

## Part 2: Docker Fundamentals

### Section C: Docker Installation & Basics (30 points)

#### Task 3.1: Install Docker
Install Docker Desktop (or Docker Engine on Linux).

**Proof Required:**
- Screenshot of Docker Desktop running (or Docker daemon status on Linux)
- Screenshot of `docker --version` and `docker-compose --version` output

**Understanding Questions:**
1. What is Docker and what problem does it solve?
2. What is the difference between Docker and docker-compose?

---

### Section D: Building a Python Web Application (40 points)

#### Task 4.1: Set Up Project Structure
Create the project folder and files as described in the material.

**Proof Required:**
- Screenshot of your folder structure showing:
  - `python-docker-demo/` folder
  - `app.py`
  - `requirements.txt`
  - `Dockerfile`

**Understanding Questions:**
1. What is the purpose of `requirements.txt`?

---

#### Task 4.2: Examine the Application Code
Open `app.py`.

**Proof Required:**
- Screenshot of your `app.py` file content

**Understanding Questions:**
1. What does `app.run(host="0.0.0.0", port=5000)` mean?
2. Why is the host set to "0.0.0.0" instead of "localhost"?
3. What would happen if you used "127.0.0.1" as the host inside Docker?

---

#### Task 4.3: Create the Dockerfile
Open the `Dockerfile`.

**Proof Required:**
- Screenshot of your complete `Dockerfile`

**Understanding Questions:**
1. Explain what each line in the Dockerfile does (FROM, WORKDIR, COPY, RUN, EXPOSE, CMD).
2. Why do we COPY `requirements.txt` before copying `app.py`?
3. What's the difference between `CMD` and `RUN` in a Dockerfile?

---

#### Task 4.4: Build the Docker Image
Build your Docker image.

```bash
docker build -t python-web:1.0 .
```

**Proof Required:**
- Screenshot of the build process output (showing all steps)
- Screenshot of `docker images` showing your built image

**Understanding Questions:**
1. What does the `-t python-web:1.0` flag do?
2. What does the `.` at the end of the build command mean?

---

#### Task 4.5: Run the Container
Run your container and map the ports.

```bash
docker run --rm -p 8080:5000 python-web:1.0
```

**Proof Required:**
- Screenshot of the container running (showing the Flask startup messages)
- Screenshot of your web browser accessing `http://localhost:8080` with the app running
- Screenshot of `docker ps` in another terminal showing your running container

**Understanding Questions:**
1. What does `-p 8080:5000` mean? Explain both numbers.
2. What does `--rm` do and why is it useful?
3. How would you access the container if you used `-p 3000:5000` instead?
4. Why does a “port already in use” error occur, and how to resolve it?
5. What happens when you stop the container (Ctrl+C)?

---

#### Task 4.7: Clean Up
Stop your container and verify cleanup.

**Proof Required:**
- Screenshot showing no running containers (`docker ps`)
- Screenshot of `docker images` still showing your built image

**Understanding Questions:**
1. What's the difference between removing a container and removing an image?
2. How would you remove the image you built?


## Submission Checklist

Before submitting, ensure your document includes:
- [ ] All required screenshots are clear and readable
- [ ] All screenshots are labeled with the task number
- [ ] Your answers show you understand the concepts, not just copied from the internet
- [ ] Document is in PDF or Word format
- [ ] Your name and student ID are on the first page

---

## Grading Rubric

| Section | Points | Criteria |
|---------|--------|----------|
| Git Installation & Setup | 10 | Correct setup + clear understanding of configuration |
| Git Repository Work | 20 | All tasks completed + demonstrates branch/commit concepts |
| Docker Installation | 30 | Successful installation + understanding of Docker basics |
| Docker Application | 40 | Working Flask app + deep understanding of Dockerfile/containers |
| **Total** | **100** | |

**Note:** Points will be deducted for:
- Missing screenshots (-2 points each)
- Incomplete or unclear answers (-1 to -3 points each)
- Copy-pasted answers without understanding (-5 points)

---

## Tips for Success

1. **Read the material first** before starting the tasks
2. **Don't skip the understanding questions** - they're as important as the tasks

Good luck!