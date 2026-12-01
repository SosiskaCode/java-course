<!-- pagebreak -->

# Stage 9. Working with Files (Java 17)

RAM is cleared when a program exits. To preserve data between runs, programs work with files.

**Why this matters:** without files, every game would forget your high score as soon as you close the window, and an expense tracker would lose all your purchases. File I/O lets your program save results to disk and load them back on the next launch.

> **Analogy.** RAM (variables) is like a classroom whiteboard: while the program is running it is fast to write and erase, but at the end of the day everything gets wiped clean. A file on disk is a paper notebook: anything written there stays saved tomorrow and next year. Limitation of the analogy: to read or write a file, a program must open a stream to the disk and close it cleanly afterward.

## Lesson 9.1. File Paths and the Working Directory

- An **absolute path** starts from the drive root and is tied to a specific computer (`C:\Users\Admin\Desktop\data.txt`)—**do not hardcode such paths in code**, or your program will break on another machine.
- A **relative path** (`data.txt`, `files/notes.txt`) is resolved from the program's **working directory** (in IntelliJ IDEA, this is the project root next to `src`, not inside `src` itself!).

```text
my-project/            <-- working directory (where Path.of("data.txt") looks)
 |-- src/
 |    `-- Main.java
 |-- data.txt          <-- Path.of("data.txt")
 `-- files/
      `-- notes.txt    <-- Path.of("files/notes.txt")
```

You can check your working directory in one line: `System.out.println(Path.of("").toAbsolutePath());` (requires `import java.nio.file.Path;`).

> **Heads up.** Inside Java strings, `\` starts an escape sequence, so `"files\notes.txt"` breaks because of `\n`. Always use a forward slash `"files/notes.txt"`—it works identically on Windows, macOS, and Linux.

## Lesson 9.2. Reading Data from a File (`Path` and `Files`)

**How it works step by step:**
1. `Path.of("grades.txt")` does not open the file yet—it simply creates a path/address object.
2. `Files.readAllLines(file, StandardCharsets.UTF_8)` opens the file, reads all lines into a `List<String>`, and **closes the file automatically**.
3. Because the file might be missing on disk, the method throws the checked exception `IOException`—so you must wrap it in `try-catch` (or declare `throws IOException`).

```java
// Program, file Main.java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Path file = Path.of("grades.txt");
        try {
            List<String> lines = Files.readAllLines(
                    file, StandardCharsets.UTF_8);
            for (int i = 0; i < lines.size(); i++) {
                System.out.println((i + 1) + ": " + lines.get(i));
            }
        } catch (IOException e) {
            System.out.println("Read error: " + e.getMessage());
        }
    }
}
```

```file
Anna 5
Boris 4
Clara 5
```

```output
1: Anna 5
2: Boris 4
3: Clara 5
```

If `grades.txt` is missing from the working directory, `Files.readAllLines` throws `NoSuchFileException` (a subclass of `IOException`), execution jumps to `catch`, and the program prints a clean error instead of crashing.

## Lesson 9.3. Writing and Appending to a File

**Why this matters:** sometimes you want to overwrite a file completely (saving the latest product list), and other times you want to append a new line at the end without touching earlier records (an event log or purchase history).

| Method (`java.nio.file.Files`, charset `StandardCharsets.UTF_8`, modes `StandardOpenOption`) | What it does |
| :--- | :--- |
| `Files.writeString(path, text, UTF_8)` | Writes text (if the file exists, **overwrites old content!**) |
| `Files.writeString(path, text, UTF_8, CREATE, APPEND)` | **Appends** to the end of the file; creates it if missing |
| `Files.exists(path)` | Checks whether the file exists |
| `Files.createDirectories(path.getParent())` | Creates missing parent folders before writing to `files/notes.txt` |

```java
// Program, file Main.java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;

public class Main {
    public static void main(String[] args) {
        Path log = Path.of("logs/app.txt");
        try {
            Files.createDirectories(log.getParent()); // creates logs/ if missing
            Files.writeString(log, "Start\n", StandardCharsets.UTF_8);
            Files.writeString(log, "Done\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
            System.out.println(Files.readString(log, StandardCharsets.UTF_8));
        } catch (IOException e) {
            System.out.println("Write error: " + e.getMessage());
        }
    }
}
```

```output
Start
Done
```

## Lesson 9.4. Closing Resources and `try-with-resources`

**Why this matters:** when a program opens a file stream (`BufferedReader` or `BufferedWriter`), the operating system allocates a handle and may lock the file from other programs. If you forget to close the stream (or an exception occurs before `close()`), the resource leaks.

`Files.readAllLines` and `Files.writeString` close the file automatically. However, when reading large files (hundreds of megabytes, so you don't load the whole file into memory at once) line by line, you use `BufferedReader`. For guaranteed automatic closing (even if an error occurs), use **`try-with-resources`**—declare the resource inside parentheses right after `try`:

```java
// Snippet: auto-closing BufferedReader
Path p = Path.of("squares.txt");
try (BufferedReader reader = Files.newBufferedReader(p, StandardCharsets.UTF_8)) {
    String line;
    while ((line = reader.readLine()) != null) {
        System.out.println(line.toUpperCase());
    }
} catch (IOException e) {
    System.out.println("Read error: " + e.getMessage());
}
```

As soon as execution leaves the `try { ... }` block (normally or via an exception), Java automatically calls `reader.close()`.

## Lesson 9.5. Common File-Handling Mistakes

| Incorrect code or situation | What's wrong | How to fix |
| :--- | :--- | :--- |
| `NoSuchFileException: data.txt` | File is not in the working directory | Check `Path.of("data.txt").toAbsolutePath()` |
| Writing to `files/notes.txt` without `files` folder | Folder doesn't exist | Call `Files.createDirectories(file.getParent())` |
| Writing without `APPEND` | Old contents are erased | Add `StandardOpenOption.CREATE, StandardOpenOption.APPEND` |
| Only `APPEND` without `CREATE` | Fails if the file doesn't exist yet | Specify both options |
| `Scanner(System.in)` in `try-with-resources` | Closes keyboard input for the whole program | Never close `System.in` |

### Task 046. Number Statistics from a File

- **What you'll need:** `Path.of`, `Files.readAllLines`, `try-catch (IOException)`.
- **Assignment:** create `data.txt` with lines `12`, `7`, `25`, `3`. The program prints `Count: 4`, `Sum: 47`, `Max: 25`, `Min: 3`. If the file is missing, print `File not found: data.txt`.
- *Hints: see Appendix A, Task 046.*

### Task 047. Saving a Word List

- **What you'll need:** `ArrayList<String>`, `Files.write`.
- **Assignment:** the program reads `n` and `n` words, writes them to `words.txt` (one word per line), then reads them back and prints `Saved N lines`.
- *Hints: see Appendix A, Task 047.*

### Task 048. Log Journal (`APPEND`)

- **What you'll need:** `Files.exists`, `CREATE, APPEND`, `readAllLines`.
- **Assignment:** on each run, the program reads a line and appends it to `journal.txt` with a sequential number (`1: Hello`, `2: World`), then prints the entire journal.
- *Hints: see Appendix A, Task 048.*

### Task 049. Capstone Project "Expense Tracker" (Step 5)

- **What you'll need:** `Files.exists`, `Files.readAllLines`, `Files.writeString` (`CREATE, APPEND`), `split(";")`.
- **Assignment:** on startup, the tracker checks `expenses.txt`: if it exists, it loads past expenses formatted as `Food;250.0` into `HashMap<String, Double>` and prints current stats, then lets the user add new expenses, appending them to the end of the file.
- *Hints: see Appendix A, Task 049.*

### Check Yourself (Stage 9)

- How can you find out where your program looks for a relative path like `"data.txt"`?
- Why does a file `data.txt` created in Windows Notepad sometimes end up as `data.txt.txt`?
- Why do we use `try-with-resources`?
- *Answer keys: see Appendix F, Stage 9 (these are answers — go here only to check if you answered correctly).*
