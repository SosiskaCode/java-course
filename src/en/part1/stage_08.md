<!-- pagebreak -->

# Stage 8. Exceptions and Error Handling

An **exception** is an object representing a runtime error. If it is not caught, the program terminates abnormally and prints a `stack trace`.

**Why this matters:** in real programs, a user might type letters instead of a number, a required file might be missing, or a network connection might drop. Without error handling, the program simply crashes. Exceptions let you report the problem cleanly and keep running.

> **Analogy.** An exception is like a fire alarm: if smoke starts in the basement (an error in a deep method), the signal travels up floor by floor (up the call stack) until someone with a fire extinguisher (a `catch` block) puts it out. If nobody handles it, the building is evacuated (the program crashes). Limitation of the analogy: after `catch`, execution does not jump back to the line that failed—it continues after the `try-catch` block.

## Lesson 8.1. Exception Hierarchy and Reading a `stack trace`

```text
Throwable
 |-- Error              JVM failures (StackOverflowError), don't catch
 `-- Exception
      |-- RuntimeException   unchecked (/ by zero, null, index)
      `-- other Exception    checked (IOException, etc.)
```

When a program crashes, read the `stack trace` like this:
1. The first line is the **exception type and cause** (for example, `ArithmeticException: / by zero`).
2. Scan from top to bottom for the **first line mentioning your own class** (usually `Main.java:line_number`)—that is where the failure happened.
3. Check just above that line to see where the bad value (`0`, `null`, or out-of-bounds index) came from.

## Lesson 8.2. `try`, `catch`, and `finally`

```java
// Program, file Main.java
public class Main {
    static int test(int x) {
        try {
            return 10 / x;
        } catch (ArithmeticException e) {
            return -1;
        } finally {
            System.out.println("finally executed"); // always runs
        }
    }

    public static void main(String[] args) {
        System.out.println(test(5));
        System.out.println(test(0));
    }
}
```

```output
finally executed
2
finally executed
-1
```

Let's trace both calls step by step:
- **For `test(5)`:** `try` computes `10 / 5 = 2`. There is no error, so `catch` is skipped. Before returning `2`, Java **always** runs `finally`, printing `"finally executed"`, and only then returns `2`.
- **For `test(0)`:** `10 / 0` triggers `ArithmeticException`. Execution inside `try` stops immediately and jumps to `catch`, which prepares to return `-1`. Before returning, `finally` runs again, and then `-1` is returned.

When chaining multiple `catch` blocks, put more specific types first (`NumberFormatException`), and more general ones (`Exception`) later. Never leave a `catch` block empty—otherwise the error disappears silently and becomes impossible to track down.

## Lesson 8.3. `throw`, `throws`, and `InterruptedException`

**Why this matters:** sometimes an error isn't division by zero, but a violation of your own rules (like a negative age or an empty name). With `throw`, you signal the problem yourself.

- **`throw`** throws an exception manually: `if (age < 0) throw new IllegalArgumentException("Age < 0");`.
- **Checked exceptions (`throws`)**: for example, `Thread.sleep(100);` can throw `InterruptedException`. The compiler requires you to either wrap the call in `try-catch` or add `throws InterruptedException` to the method header.

```error
Main.java:3: error: unreported exception InterruptedException; must be caught or declared to be thrown
        Thread.sleep(100);
                    ^
```

```java
// Program, file Main.java
public class Main {
    static void checkAge(int age) {
        if (age < 0) {
            throw new IllegalArgumentException("Age cannot be < 0");
        }
        System.out.println("Age accepted: " + age);
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(-5);
        } catch (IllegalArgumentException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

```output
Age accepted: 20
Error: Age cannot be < 0
```

## Lesson 8.4. Checked vs. Unchecked Exceptions: Summary

Why does Java have two kinds of exceptions? **Unchecked (`RuntimeException`)** exceptions usually stem from programmer mistakes (forgetting to check a divisor or array bounds), so the compiler doesn't force you to wrap every line in `try-catch`. **Checked** exceptions represent external failures (files, network, delays) that can happen even in bug-free code, so Java requires you to decide upfront how to handle them.

| Exception | Kind | Cause | How to avoid |
| :--- | :--- | :--- | :--- |
| `ArithmeticException` | Unchecked | Integer division by `0` | Check the divisor |
| `NumberFormatException` | Unchecked | `"abc"` cannot be parsed as a number | `try-catch` around `parseInt` |
| `ArrayIndexOutOfBoundsException` | Unchecked | Index outside array | Check loop bounds |
| `NullPointerException` | Unchecked | Calling a method on `null` | Check for `null` |
| `IOException` | **Checked** | File error (Stage 9) | `try-catch` or `throws` |

## Lesson 8.5. Practice: Safe Data Input (`readInt`)

Why does `readInt` read the whole line with `sc.nextLine()` instead of `sc.nextInt()`? If the user types `"abc"` when `sc.nextInt()` is waiting for a number, `nextInt()` throws an exception and **leaves `"abc"` sitting in the input buffer**. On the next loop iteration, `nextInt()` hits `"abc"` again, causing an infinite loop. Reading the full line with `nextLine()` always clears the buffer.

```java
// Program, file Main.java
import java.util.Scanner;

public class Main {
    static int readInt(Scanner sc, String prompt) {
        while (true) {
            System.out.print(prompt);
            String line = sc.nextLine();
            try {
                return Integer.parseInt(line.strip());
            } catch (NumberFormatException e) {
                System.out.println("Not an integer, try again");
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int age = readInt(sc, "Age: ");
        System.out.println("Accepted: " + age);
    }
}
```

```input
abc
25
```

```output
Age: Not an integer, try again
Age: Accepted: 25
```

### Task 043. Safe Division

- **What you'll need:** `Integer.parseInt`, two `catch` blocks, and `finally`.
- **Assignment:** the program reads two tokens (`next()`), parses them as `int`, and divides the first by the second. It prints `Result: ...`, or `Not integers`, or `Cannot divide by zero`, and always prints `Done` at the end.
- *Hints: see Appendix A, Task 043.*

### Task 044. Number in Range (`readIntInRange`)

- **What you'll need:** `while (true)` loop, `try-catch`, `nextLine()`.
- **Assignment:** write `static int readIntInRange(Scanner sc, int min, int max)`. On non-numeric input it prints `Not a number`, outside the range it prints `Out of range`, repeating until a valid number in `1..100` is entered.
- *Hints: see Appendix A, Task 044.*

### Task 045. Argument Validation (`safeSqrt`)

- **What you'll need:** `throw new IllegalArgumentException(...)`, `try-catch-finally`, `Math.sqrt`.
- **Assignment:** `static double safeSqrt(double x)` throws `IllegalArgumentException("Negative number")` when `x < 0`. Call it from `main` inside `try-catch-finally`, printing `Checked` in `finally`.
- *Hints: see Appendix A, Task 045.*

### Check Yourself (Stage 8)

- Why does `readInt` read with `nextLine()` instead of `nextInt()`?
- What happens if you leave a `catch` block empty?
- When does Java require `try-catch` or `throws` at compile time?
- *Answer keys: see Appendix F, Stage 8 (these are answers — go here only to check if you answered correctly).*
