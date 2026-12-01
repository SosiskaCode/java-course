---
style: report
title: "Java 17 for Beginners: Course from Scratch (Part 1)"
subtitle: "A Detailed Textbook: From Your First Program to Objects, Collections, Files, and Git"
author: "Educational Edition (Java 17 LTS)"
date: "2026"
cover: true
toc: true
toc_title: "Table of Contents"
font: "Calibri"
heading_font: "Calibri"
primary: "1B365D"
accent: "2B6CB0"
alt_row: "F4F6F9"
text: "1F2933"
header: "Java 17 for Beginners"
page_numbers: "auto"
---

# About the Course and How to Use It

This course is written for someone who has never programmed before. You don't need to know what a variable, method, class, or statement is. Everything needed for an example or task is explained at the exact moment it first appears.

## What You Will Learn

- Install Java 17, set up an Integrated Development Environment (IDE), and run programs from both the IDE and the terminal.
- Store data in variables, perform calculations, compare values, make decisions, and repeat actions in loops.
- Work with strings (`String`), one-dimensional and two-dimensional arrays, lists (`ArrayList`), sets (`HashSet`), and maps (`HashMap`).
- Break a program into methods, understand argument passing (pass-by-value), and trace the call stack.
- Read compilation error messages and `stack trace` output, as well as handle exceptions (`try-catch-finally`, `throw`, `throws`).
- Read and write files using the modern Java 17 API (`Path`, `Files`, `try-with-resources`).
- Design your own classes, and use `enum`, encapsulation, inheritance, interfaces, and polymorphism.
- Track versions of your project in Git (`init`, `status`, `add`, `commit`, `diff`, `log`, `restore`, `.gitignore`).

## Why We Learn Java 17 Instead of Java 25

At the time this course was created, **Java 25 LTS** has already been released (introducing simplified program launching without `public class` and `System.out`), but it is better to learn the fundamentals on **Java 17 LTS**:

1. **The foundation is the same:** variables, loops, arrays, OOP, collections, exceptions, and files work the same way across all Java versions.
2. **Fluency with the standard:** 95% of textbooks, technical interviews, and production projects still use the classic syntax (`public static void main`, `System.out.println`). By mastering it from day one, you won't feel lost reading other people's code.
3. **Market demand and stability:** commercial projects widely run on Java 17 and Java 21 LTS. With a solid foundation, new features from Java 21/25 can be picked up in a couple of evenings—there is a detailed roadmap for further growth at the end of the course.

## How to Use This Course

> **How to read tiles in this book:** the green **"Expected Output"** tile shows what the program prints on screen after you run the code; when an **"Example Input"** block appears above it, those lines are what the user types on the keyboard.

1. **Read the explanation and example walkthrough.** Don't skip the variable trace tables—they train you to see how the computer thinks.
2. **Type the code by hand.** Don't copy and paste: your hands memorize syntax better than your eyes, and typos teach you how to read error messages.
3. **Run the example and tweak the values.** Observe what changes. Intentionally break the code (for example, remove `;`) to get used to compiler messages.
4. **Do the mini-practice right after each lesson.** It is short and reinforces the technique you just learned.
5. **Complete the main tasks at the end of each stage.** They are numbered sequentially (`Task 001`–`Task 063`). Hints are in **Appendix A**: try thinking on your own for 10–15 minutes first.
6. **Build the capstone project.** Starting from Stage 3, you will step by step build a console "Expense Tracker"—from simple conditionals to OOP classes and saving to a file.

<!-- pagebreak -->

# Stage 0. Introduction to Programming and Setup

By the end of this stage, you will have Java 17 installed and your first program running. You don't need to understand every single line of that program yet—Stage 1 will cover that. Right now, the goal is to make sure your environment works properly and to understand what happens when you run a program.

## Lesson 0.1. What Is Programming?

A **program** is a sequence of exact instructions executed by a computer. The key word here is "exact." You can tell a person "make some tea," and they will figure out on their own how to find a kettle, pour water, and wait for it to boil. A computer never guesses: it does literally what is written, in the exact order it is written.

| What is enough to tell a human | What you must spell out for a computer |
| :--- | :--- |
| Make some tea | Take the kettle. Pour water up to the mark. Turn it on. Wait until the water boils. Put a tea bag in a cup. Pour boiling water in. Wait 3 minutes. |
| Find the largest number | Remember the first number as the "largest." Check the rest one by one. If the next number is greater than the remembered one, replace it. At the end, show the remembered number. |

> **Analogy.** A program is like a cooking recipe. A recipe has ingredients, an order of steps, and a result. Limitation of the analogy: a human chef can handle a vague recipe ("salt to taste"), whereas a computer will stop with an error on any ambiguity.

An **algorithm** is a clear sequence of steps for solving a problem. The second row of the table above contains a real algorithm for finding a maximum. Later, you will write it in Java. A **programming language** is needed because a processor only understands machine code made of zeros and ones, so people invented languages like Java that read almost like English text with formulas, while special programs translate them into processor commands.

### Mini-Practice. Write an Algorithm

Write down in plain words, step by step, an algorithm to "make a cheese sandwich" (at least 6 steps). Check every step: could a creature that doesn't understand "slice neatly" execute it? If a step requires guessing, make it more specific.

## Lesson 0.2. Java and How a Program Runs

Java is a general-purpose programming language. It powers backend systems for banks and marketplaces, Android apps, desktop software, and games (such as *Minecraft: Java Edition*). When you write a Java program, it goes through three stages:

```text
Main.java   --javac-->   Main.class   --java-->   output on screen
source code              bytecode                 program execution
(written by you)         (created by compiler)    (run by the JVM)
```

1. You write **source code**: a plain text file with the `.java` extension.
2. The **compiler** (`javac`) checks the syntax and translates the code into **bytecode** (a `.class` file). If there is a syntax error, the compiler stops and reports it, and no `.class` file is created.
3. The `java` command launches the **JVM** (Java Virtual Machine), which executes the bytecode. Thanks to bytecode, the exact same `.class` file runs on Windows, macOS, and Linux.

| Term | What it is | Do you need it? |
| :--- | :--- | :--- |
| **JVM** | *Java Virtual Machine* — the program that executes bytecode | Yes, included in the JDK |
| **JRE** | *Java Runtime Environment* — the environment for running compiled programs | Included in the JDK |
| **JDK** | *Java Development Kit* — JRE + developer tools (the `javac` compiler) | **Yes, this is what we install** |
| **IDE** | *Integrated Development Environment* — a smart code editor (IntelliJ IDEA, VS Code) | Recommended, saves time |
| **Source code** | Program text (`.java`) that you write | Yes |
| **Bytecode** | Output of the compiler (`.class`) understood by the JVM | Generated automatically |

> **Remember.** Source code and an executable program are different things. After every change to the source code, it must be recompiled (an IDE does this automatically when you click Run).

## Lesson 0.3. Installing Java 17 and an IDE

**Step 1. Install JDK 17.** Download the free **Eclipse Temurin JDK 17** distribution from `adoptium.net` for your operating system (Windows, macOS, or Linux). During installation on Windows, be sure to keep the *Add to PATH* option checked so that `java` and `javac` work from any terminal folder.

**Step 2. Verify the installation.** Open a terminal (`Win+R` → `cmd` on Windows, "Terminal" on macOS/Linux) and enter:

```terminal
java -version
javac -version
```

```output
openjdk version "17.0.12" 2024-07-16
OpenJDK Runtime Environment Temurin-17.0.12+7 (build 17.0.12+7)
javac 17.0.12
```

| What you see | What it means | What to do |
| :--- | :--- | :--- |
| `java` or `javac` not found (`not recognized`, `command not found`) | Java is not installed or not added to `PATH` | Reinstall JDK 17 with `PATH` enabled, then restart the terminal |
| `java -version` works, but `javac` is not found | Only a JRE is installed or `PATH` points to another folder | Install the full JDK 17 |
| Version is not 17 (e.g., 8 or 11) | Multiple Java versions are installed and an older one was found first | Select JDK 17 in your IDE settings or remove the older one |

**Step 3. Choose an IDE.** Download **IntelliJ IDEA** (starting from 2025.3 it is a unified edition with free basic features) or **VS Code** with the *Extension Pack for Java*.

> **Tip.** If an IDE feels overwhelming at first, you can start with a plain text editor and the terminal—the next lesson shows both ways to run code.

## Lesson 0.4. First Project and First Run

First, let's run a ready-made program to make sure everything works.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello, Java!");
    }
}
```

```output
Hello, Java!
```

### Check Ahead So You Don't Trip on Your First Run

A few everyday gotchas cause most day-one issues—check them right away:

- **Non-ASCII characters in the project path:** if your Windows username folder contains non-Latin characters (for example, `C:\Users\Иван\...`), create a folder for the course directly on the drive root, such as `C:\java_course`—build tools dislike non-ASCII letters in file paths.
- **Hidden `.txt` extension:** on Windows, Notepad often saves `Main.java` as `Main.java.txt`. Enable file extensions in File Explorer (*View → Show → File name extensions*).
- **No JDK selected in the IDE:** if everything in IntelliJ IDEA is underlined in red, check `File → Project Structure → SDK`—it should be set to **Java 17**.
- **Forgot to save the file:** before running in the terminal, press `Ctrl+S` (`Cmd+S`), otherwise the old version of your code will run.

### Terminal Cheat Sheet (6 Basic Commands)

| Action | Windows (`cmd`) | macOS / Linux |
| :--- | :--- | :--- |
| Show current directory | `cd` | `pwd` |
| List files in directory | `dir` | `ls` |
| Create a new directory | `mkdir first` | `mkdir first` |
| Enter directory / go up one level | `cd first` / `cd ..` | `cd first` / `cd ..` |
| Clear the screen | `cls` | `clear` |
| Stop a stuck program | `Ctrl + C` | `Ctrl + C` |

### Method A. Terminal and Text Editor

```terminal
mkdir java-course
cd java-course
mkdir first
cd first
```

Create a file named `Main.java` inside the `first` folder (make sure it doesn't become `Main.java.txt`!), paste the code above, compile, and run it:

```terminal
javac -encoding UTF-8 Main.java
java Main
```

### Method B. IntelliJ IDEA

1. Click *New Project*, select **Java** as the language, set *JDK* to **17**, name it `first`, and click *Create*.
2. Open `src/Main.java`, paste the code above, and click the green play triangle next to `main` (or `public class Main`).

> **Heads up.** In the Windows console (`cmd`), non-English letters may appear as question marks due to the console encoding. Before running in `cmd`, enter `chcp 65001` and compile with `-encoding UTF-8`. Inside IntelliJ IDEA, UTF-8 text works out of the box.

### Mini-Practice. Change the Text

Replace `"Hello, Java!"` with any text of your own, save, and run the program. Then remove `;` at the end of the `println` line and observe the compiler error. Put `;` back.

### Task 001. Environment Check

- **What you'll need:** terminal and Lesson 0.3.
- **Assignment:** run `java -version` and `javac -version` in the terminal. Both should display a version starting with `17`.
- *Hints: see Appendix A, Task 001.*

### Task 002. First Program with Your Own Text

- **What you'll need:** Lesson 0.4 (`Main.java`).
- **Assignment:** create a project and run a program that prints three separate lines: your name in Latin letters, the course title `Java for beginners`, and the phrase `My first program works`.
- *Hints: see Appendix A, Task 002.*

### Check Yourself (Stage 0)

- How does source code (`.java`) differ from bytecode (`.class`)?
- Why do we need the `javac` compiler if we already have the JVM?
- Why did we choose Java 17 LTS for this course instead of Java 25?
- *Answer keys: see Appendix F, Stage 0 (these are answers — go here only to check if you answered correctly).*

<!-- pagebreak -->

# Stage 1. First Program and Basic Syntax

In this stage, you will take apart the program you already ran piece by piece, learn to tell statements apart from expressions, and read your first compiler errors.

## Lesson 1.1. Dissecting the First Program

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        System.out.println("First line");
        System.out.println("Second line");
        System.out.println("Third line");
    }
}
```

```output
First line
Second line
Third line
```

**1. The class `public class Main { ... }`**

| Part | Meaning |
| :--- | :--- |
| `class` | Keyword meaning "a class is defined here." All Java code lives inside classes |
| `Main` | Class name (by convention starts with a capital letter). The name of a `public` class must match the filename (`Main.java`) |
| `public` | The class is visible from everywhere, including the JVM at startup |
| `{ ... }` | Boundaries of the class body |

**2. The `main` method: `public static void main(String[] args) { ... }`**

| Part | Meaning at this stage |
| :--- | :--- |
| `public` | Accessible from outside the class (needed by the JVM) |
| `static` | The method belongs to the class rather than an object (more in Stage 10; for now, treat it as part of the launch template) |
| `void` | The method returns nothing after finishing |
| `main` | Special name of the **entry point** where the program starts |
| `String[] args` | Parameter for command-line arguments (for now, just a required part of the header) |

**3. The print statement `System.out.println("First line");`**

- `System` is a built-in class from the standard library; the dot `.` means "go inside"; `out` is the output object; `println` is the method meaning "print a line and move to a new line."
- `(...)` passes the argument `"First line"` (a string literal in double quotes) to the method.
- `;` ends the statement.

> **Remember.** Commands inside `main` execute strictly from top to bottom, one after another. If you remove the quotes around text, Java will think those are variable names and report an error.

### Mini-Practice. Execution Order

Swap the order of the print lines in the program above and add a blank line between them using `System.out.println("");`.

## Lesson 1.2. Brackets, Semicolons, Case Sensitivity, and Formatting

| Symbol | Name | Purpose |
| :--- | :--- | :--- |
| `{ }` | Curly braces | Define a block (body of a class, method, and later conditionals and loops) |
| `( )` | Parentheses | Method parameters and arguments, order of operations |
| `[ ]` | Square brackets | Working with arrays (for now only in `String[]`) |
| `" "` | Double quotes | Boundaries of text (a string) |
| `;` | Semicolon | End of a single statement |
| `.` | Dot | Accessing members inside something: `System.out` |

**Matching pairs and indentation:** every opening bracket must have a matching closing bracket. Inside each new block, indent code by 4 spaces (the `Tab` key). Java doesn't enforce indentation, but without it, code is impossible for humans to read. Also, **case matters**: `System` and `system` are completely different words to Java.

> **Tip.** In IntelliJ IDEA, press `Ctrl+Alt+L` (Windows/Linux) or `Cmd+Option+L` (macOS)—the IDE will automatically align all indentation cleanly.

## Lesson 1.3. Comments, Statements, Expressions, and Keywords

| Comment type | Syntax | Behavior |
| :--- | :--- | :--- |
| Single-line | `// text` | Ignored until the end of the current line |
| Multi-line | `/* text */` | Can span multiple lines |
| Documentation | `/** text */` | Used for documenting classes and methods |

**Statement, expression, and block:**
- **Expression** — a piece of code that *evaluates to a value*: `2 + 3` (gives `5`), `"Hello"`.
- **Statement** — a complete command that performs an action and ends with `;`: `System.out.println(2 + 3);`.
- **Block** — a group of statements inside `{ ... }`.

**Keywords** (`public`, `class`, `static`, `void`) are reserved by the language and written in lowercase. Important: `String`, `System`, `out`, `println`, `main`, `args` are **not** keywords—they are library names or naming conventions (see the full dictionary in Appendix C).

## Lesson 1.4. Compilation Errors: How to Read Messages

Errors come in three kinds: **compilation errors** (the code won't run), **runtime errors** (it crashes while running), and **logic errors** (it runs, but computes the wrong result). In Stage 1, you encounter compilation errors.

Suppose `;` is missing on line 3:

```error
Main.java:3: error: ';' expected
        System.out.println("Hello, Java!")
                                          ^
1 error
```

Wrong case in `system`:

```error
Main.java:3: error: package system does not exist
        system.out.println("Hello, Java!");
        ^
```

Unclosed quote:

```error
Main.java:3: error: unclosed string literal
        System.out.println("Hello, Java!);
                           ^
```

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `System.out.println("Hi")` | Missing `;` at the end of the statement | Add `;` |
| `system.out.println("Hi");` | `system` starts with a lowercase letter | Write `System` |
| `System.out.Println("Hi");` | `Println` is capitalized (`cannot find symbol`) | Write `println` |
| `System.out.println("Hi);` | Unclosed quotes | Add `"` before `)` |
| Missing final `}` | Block not closed (`reached end of file`) | Add `}` at the end |
| File `Hello.java`, class `public class Main` | Filename doesn't match class name | Rename file to `Main.java` or class to `Hello` |

**Debugging rule:** always read the **first** error in the list—later ones are often just side effects of it. Fix one error and recompile.

### Mini-Practice. Trigger Errors on Purpose

One by one, introduce 3 errors from the table into a working program (delete `;`, write `system`, remove the closing `"`). Run after each one and memorize the error message.

### Task 003. Console Business Card

- **What you'll need:** Lesson 1.1 (`System.out.println`).
- **Assignment:** write a program that prints a 5-line "business card": name, occupation, city, hobby, and a fictional email. For example:

```output
Name: Ivan
Occupation: student
City: Kazan
Hobby: chess
Email: ivan@example.com
```

- *Hints: see Appendix A, Task 003.*

### Task 004. Find and Fix 4 Errors

- **What you'll need:** Lesson 1.4.
- **Assignment:** type the program below **exactly as is**, compile it, and fix 4 errors from top to bottom so that the program prints `Starting...`, `Checking compiler`, and `Done`:

```java
// Program with errors (Task 004)
public class Main {
    public static void main(String[] args) {
        System.out.println("Starting...")
        system.out.println("Checking compiler");
        System.out.println("Done);
    }
```

- *Hints: see Appendix A, Task 004.*

### Task 005. Frame with Exact Alignment

- **What you'll need:** `System.out.println`, character counting.
- **Assignment:** print a 3-line frame in the console that matches the sample character for character:

```output
+--------------+
| Hello, Java! |
+--------------+
```

- *Hints: see Appendix A, Task 005.*

### Check Yourself (Stage 1)

- What is the difference between the expression `2 + 3` and the statement `System.out.println(2 + 3);`?
- Why should you always start with the very first compilation error message?
- Why must the name of a `public` class and the `.java` filename match?
- *Answer keys: see Appendix F, Stage 1 (these are answers — go here only to check if you answered correctly).*
