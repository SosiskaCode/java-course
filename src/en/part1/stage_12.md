<!-- pagebreak -->

# Stage 12. Git: Version Control Basics

As a project grows, it is easy to accidentally break working code. **Git** is a program on your computer that saves snapshots of your project (**commits**) in a local **repository**. **GitHub** is an online service for hosting repositories on the internet (at this stage you don't need it—we work locally only).

**Why this matters:** without Git, developers used to duplicate folders named `project_final`, `project_final_2`, `project_final_v3_fixed`. Git solves this cleanly: it stores the entire change history inside one hidden `.git` folder, shows you the exact line that changed yesterday, and lets you safely roll back failed experiments.

> **Analogy.** A commit is like a save point in a video game: you can keep playing, and if something goes wrong, you can inspect the differences and roll back. Limitation of the analogy: in Git, you can have as many saves as you want, and each one is tagged with its author and a message.

## Lesson 12.1. Installing and Initial Setup of Git

Download Git from `git-scm.com`. Verify the installation and set your name and email (once per computer)—Git stamps these into every commit so it's clear who authored each change:

```terminal
git --version
git config --global user.name "Ivan Petrov"
git config --global user.email "ivan@example.com"
```

## Lesson 12.2. First Repository and First Commit

In Git, files move through three areas. Think of it like packing a shipping box: first your items sit on the table (**working folder**), then you place the ones you want into the box (`git add` → **staging / index**), and finally you seal and label the box (`git commit` → **history**).

```text
working folder   --git add-->   staged changes   --git commit-->   history
(your files)                    (index)                            (commits)
```

Navigate to your project folder in the terminal and run the basic commands:

```terminal
git init
git status
git add Main.java
git commit -m "First program"
```

```output
[main (root-commit) d412e30] First program
 1 file changed, 5 insertions(+)
```

Here `git init` creates the hidden `.git` folder (done once per project), `git add Main.java` places the file into staging, and `git commit -m "..."` saves the snapshot with a clear message.

## Lesson 12.3. Changes: `status`, `diff`, and Subsequent Commits

**Why this matters:** before committing, it is good practice to verify that no stray debug prints (`System.out.println("test")`) or accidental typos slipped in.

- `git status` shows which files have been modified or are untracked (`Untracked files`).
- `git diff` shows unstaged changes line by line (`-` removed, `+` added).
- `git diff --staged` shows changes already added via `git add` that will go into the next commit.

```terminal
git diff
```

```output
-        System.out.println("Hello");
+        System.out.println("Hello, Java!");
```

## Lesson 12.4. History (`log`) and Reverting Edits (`restore`)

- `git log` (or briefly `git log --oneline`) lists commits from newest to oldest. The short code on the left (such as `d412e30`) is the commit's unique ID (hash).
- `git restore Main.java` discards uncommitted changes in the file back to the last commit.

```terminal
git log --oneline
```

```output
a8f19c2 Added average calculation
d412e30 First program
```

> **Heads up.** `git restore` permanently erases edits that haven't been committed! Check `git diff` before running it.

## Lesson 12.5. What Not to Store in the Repository: `.gitignore`

**Why this matters:** compiled `.class` files and IDE settings folders (`out/`, `.idea/`) are generated automatically from your `.java` source code and differ across machines. Storing them in history adds noise and clutters `git status`.

Create a **`.gitignore`** file in the project root:

```file
*.class
out/
.idea/
```

Then add `.gitignore` itself to the repository (`git add .gitignore` and `git commit -m "Add .gitignore"`), and `git status` will stop showing build/IDE files.

## Lesson 12.6. Common Git Mistakes

| Situation | What happens | What to do |
| :--- | :--- | :--- |
| `fatal: not a git repository` | Command was run outside a project folder | `cd` into the project folder or run `git init` |
| `Please tell me who you are` | Name and email are not configured | Run `git config --global user.name` and `user.email` |
| `nothing to commit, working tree clean` | No changes or already committed | Check that the file is saved |
| Forgot `git add` before `git commit` | Edits were not included in the commit | Run `git add` and then commit |
| `.class` files got committed | Forgot `.gitignore` | Create `.gitignore` at the start of the project |

### Task 061. Project Repository

- **What you'll need:** Lessons 12.1, 12.2 (`git init`, `git add`, `git commit`, `git log --oneline`).
- **Assignment:** in the folder with your "Expense Tracker" project (or any course task), configure Git, initialize a repository, and make your first meaningful commit.
- *Hints: see Appendix A, Task 061.*

### Task 062. Edits, `diff`, and Rollback

- **What you'll need:** Lessons 12.3, 12.4 (`git diff`, `git diff --staged`, `git restore`).
- **Assignment:** modify your code, inspect `git diff`, and commit. Make another edit and discard it with `git restore`, then make a third edit and check `git diff --staged` before committing.
- *Hints: see Appendix A, Task 062.*

### Task 063. Clean Status with `.gitignore`

- **What you'll need:** Lesson 12.5.
- **Assignment:** compile the project (`Main.class`), confirm `git status` sees it, create `.gitignore` (`*.class`, `out/`, `.idea/`), commit it, and verify `git status` is clean (`working tree clean`).
- *Hints: see Appendix A, Task 063.*

### Check Yourself (Stage 12)

- Why do you need `git add` before `git commit`?
- Why shouldn't `.class` files be added to the repository?
- What is the risk of `git restore`?
- *Answer keys: see Appendix F, Stage 12 (these are answers — go here only to check if you answered correctly).*

<!-- pagebreak -->

# What's Next After This Course

You have completed the full Java 17 foundation. To grow into a confident junior developer, move forward in this order:

1. **Modern Java 21 and Java 25 features:** on your foundation, these take just a couple of evenings to learn—study `record` (compact data classes), **Lambda expressions and the Stream API** (functional collection processing), **Pattern Matching**, **Virtual Threads** (lightweight threads in Java 21+), and the new simplified program launch in Java 25.
2. **Testing and project builds:** learn **JUnit** (to automatically verify your code with tests) and build tools **Maven / Gradle**.
3. **Databases and web backends:** learn **SQL** (PostgreSQL) and **Spring Boot**—the main Java framework for server-side development and REST APIs.
4. **Team collaboration tools:** Git branches (`branch`, `merge`), Pull Requests on GitHub, and containerization with **Docker**.
