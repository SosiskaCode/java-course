<!-- pagebreak -->

# Stage 3. Conditionals and Branching

Real programs make decisions: "if the battery is low — warn the user," "if the password is wrong — deny access." In this stage, you will learn how to control the flow of execution so your program can choose different paths based on data instead of running every line blindly from top to bottom.

> **Analogy.** A conditional in code is like a fork in the road with a traffic light: if the light is green, you drive straight; if it is red, you stop. Limitation of the analogy: a computer never guesses "roughly"—it evaluates a strict boolean expression that produces only `true` or `false`.

## Lesson 3.1. Conditions and the `if` Statement

**Why this matters:** without conditionals, a program would execute the exact same instructions on every run. The `if` statement lets a block of code run only when a specific situation occurs (for example, a balance drops below zero or a user enters the right PIN).

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int battery = 15;
        if (battery < 20) {
            System.out.println("Low battery");
        }
        System.out.println("Check complete");
    }
}
```

```output
Low battery
Check complete
```

Let's trace execution step by step:
1. Variable `battery = 15` is created.
2. Java reaches `if (battery < 20)` and evaluates `15 < 20` → `true`.
3. Because the condition is true, the block inside `{ ... }` runs and prints `"Low battery"`.
4. After the closing brace `}`, the program **always** continues and prints `"Check complete"`. If `battery` had been `20`, step 3 would be skipped, but step 4 would still run.

| `battery` | Condition `battery < 20` | What the program prints |
| :--- | :--- | :--- |
| `15` | `true` | `Low battery` and `Check complete` |
| `20` | `false` | Only `Check complete` |

Always use curly braces `{ }`, even when there is only one line inside, and never put `;` right after `if (...)`.

## Lesson 3.2. `else` and the `else if` Chain

**Why this matters:** often you need to pick **exactly one** option out of several mutually exclusive choices (an age discount, a letter grade, or a shipping tier).

Java checks conditions **from top to bottom** and executes only the **first** true branch; the rest are skipped.

```java
// Program, file Main.java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int score = sc.nextInt();
        if (score >= 90) {
            System.out.println("Grade 5");
        } else if (score >= 75) {
            System.out.println("Grade 4");
        } else if (score >= 60) {
            System.out.println("Grade 3");
        } else {
            System.out.println("Grade 2");
        }
    }
}
```

```input
80
```

```output
Grade 4
```

| Check | Evaluation | Result |
| :--- | :--- | :--- |
| `score >= 90` | `80 >= 90` → `false` | Skipped |
| `score >= 75` | `80 >= 75` → `true` | Prints `Grade 4`, chain ends |
| `score >= 60` and `else` | not checked | Skipped |

**Order of checks matters:** always put stricter (narrower) conditions above broader ones (`>= 90` before `>= 60`). If you put `score >= 60` first, then `80` would match it immediately and never reach `>= 75`.

### Mini-Practice. Sign of a Number

Read an integer and print `Positive`, `Negative`, or `Zero` using `if / else if / else`.

## Lesson 3.3. Compound Conditions, Ranges, and Nested Conditions

**Why this matters:** real decisions rarely depend on a single number. For example, a roller-coaster ride requires height **at least 140 cm AND age 12+**, while a discount applies if someone is a **student OR a senior**.

| What to check | How to write it |
| :--- | :--- |
| From 1 to 20 inclusive | `x >= 1 && x <= 20` |
| Strictly between 1 and 20 | `x > 1 && x < 20` |
| Outside the range 1..20 | `x < 1 || x > 20` |
| Not equal to 3 and not equal to 5 | `x != 3 && x != 5` |

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int age = 19;
        boolean hasTicket = true;
        boolean isVip = false;

        if ((age >= 18 && hasTicket) || isVip) {
            System.out.println("Access granted");
            if (isVip) {
                System.out.println("Welcome to the VIP lounge");
            } else {
                System.out.println("Standard hall");
            }
        } else {
            System.out.println("Access denied");
        }
    }
}
```

```output
Access granted
Standard hall
```

Java uses **short-circuit evaluation**: in `a && b`, if `a` is already `false`, `b` is never evaluated (the result is `false` either way). In `a || b`, if `a` is `true`, `b` is skipped. This is great for safety: `if (s != null && s.length() > 0)` will never crash when `s` is `null` because the second part does not run.

**Simplifying conditions (for a `boolean` variable such as `flag`):** `if (flag == true)` → `if (flag)`; `if (flag == false)` → `if (!flag)`; `!(x >= 5)` → `x < 5`; `!(a > 1 && a < 10)` → `a <= 1 || a >= 10`.

## Lesson 3.4. The `switch` Statement (Java 17) and the Ternary Operator

**Why this matters:** when comparing one variable against a fixed list of values (menu item `1..4`, weekday `1..7`, operator `+`, `-`, `*`, `/`), a long `else if` chain gets noisy. `switch` makes multi-way branching clean and readable.

Java 17 supports both the classic `switch` (with `break;`) and the modern arrow `switch` (`->`, which doesn't need `break` and never "falls through" to the next branch), as well as `switch` expressions with `yield`:

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int day = 6;
        switch (day) {
            case 1, 2, 3, 4, 5 -> System.out.println("Weekday");
            case 6, 7 -> System.out.println("Weekend");
            default -> System.out.println("No such day");
        }

        int hour = 14;
        String part = switch (hour / 6) {
            case 0 -> "Night";
            case 1 -> "Morning";
            case 2 -> {
                String text = "Day";
                yield text; // return value from block
            }
            case 3 -> "Evening";
            default -> "Invalid hour";
        };
        System.out.println(part);
    }
}
```

```output
Weekend
Day
```

**Ternary operator `? :`** — a short one-line `if-else` for choosing between two values: `String role = (age >= 18) ? "Adult" : "Teenager";`.

## Lesson 3.5. Comparing Strings: `==` vs. `equals()`

**Why this matters:** one of the most common beginner bugs is checking a password or command with `==`. The code compiles and looks fine, yet the check keeps failing.

For primitives (`int`, `double`), `==` compares the actual numbers. For strings (`String`), the variable holds a **reference (the memory address of the object)**. So `==` checks whether two variables point to the **exact same object in memory**, while `.equals()` looks inside and compares the **characters of the text**. `Scanner` creates a new `String` object for keyboard input, so its address differs from the literal `"yes"`, making `==` return `false`!

```java
// Program, file Main.java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String answer = sc.next();
        System.out.println(answer == "yes");       // false!
        System.out.println(answer.equals("yes"));  // true!
        System.out.println("yes".equals(answer)); // safe if answer is null
    }
}
```

```input
yes
```

```output
false
true
true
```

## Lesson 3.6. Common Mistakes in Conditionals

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `if (x = 5)` | Assignment instead of comparison | `if (x == 5)` |
| `if (1 < x < 10)` | Chained comparisons are not allowed | `if (x > 1 && x < 10)` |
| `if (x > 5);` | Extra `;` makes `if` do nothing | Remove `;` |
| `if (s == "yes")` | Compares references instead of text | `if (s.equals("yes"))` |
| `x != 3 || x != 5` | Always true for any number | `x != 3 && x != 5` |

### Task 014. Even or Odd

- **What you'll need:** Lessons 2.6, 2.11, 3.2.
- **Assignment:** read an integer and print `Even` or `Odd`. Test with `7`, `0`, `-4`, `-3`.
- *Hints: see Appendix A, Task 014.*

### Task 015. Grade by Score

- **What you'll need:** Lessons 2.9, 3.2, 3.3.
- **Assignment:** `90..100` → `Grade: 5`, `75..89` → `Grade: 4`, `60..74` → `Grade: 3`, `0..59` → `Grade: 2`, otherwise `Invalid score`.
- *Hints: see Appendix A, Task 015.*

### Task 016. Leap Year

- **What you'll need:** Lessons 2.9, 3.3.
- **Assignment:** divisible by 4 and not divisible by 100, or divisible by 400. Print `Leap year` or `Not a leap year`. Test with `2024`, `1900`, `2000`, `2023`.
- *Hints: see Appendix A, Task 016.*

### Task 017. Calculator with `switch`

- **What you'll need:** Lessons 2.11 (`Locale.US`), 3.2, 3.4.
- **Assignment:** read two numbers (`double`) and an operator (`+`, `-`, `*`, `/`). On division by 0 print `Division by zero`, on an unknown operator print `Unknown operation`.
- *Hints: see Appendix A, Task 017.*

### Task 018. Capstone Project "Expense Tracker" (Step 1)

- **What you'll need:** `Scanner`, `Locale.US`, `String`, `double`, `if / else if / else`.
- **Assignment:** we begin our capstone project. The program asks for a daily limit (`double`), then a purchase name (`String`) and its price (`double`). It prints one of three messages: within budget (and the remaining balance), limit reached exactly, or limit exceeded (and the overspend amount).
- *Hints: see Appendix A, Task 018.*

### Check Yourself (Stage 3)

- What happens if you forget `break;` in a classic `switch`?
- Why is `"yes".equals(answer)` safer than `answer.equals("yes")`?
- How can you simplify `!(a > 1 && a < 10)`?
- *Answer keys: see Appendix F, Stage 3 (these are answers — go here only to check if you answered correctly).*
