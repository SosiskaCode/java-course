<!-- pagebreak -->

# Stage 2. Variables, Data Types, and Operations

In this stage, your program will learn to store data in memory, perform calculations, compare values, and interact with the user via the keyboard. This is the foundation on which all further programming is built.

## Lesson 2.1. Variables and Assignment

Suppose you need to calculate the cost of 12 apples at 49 rubles each: `12 * 49`. But if the price changes or appears in 10 places in the program, updating the number by hand is inconvenient. That's what **variables** are for.

A **variable** is a named location in memory with three properties: **type** (what kind of data it holds), **name**, and **value**.

> **Analogy.** A variable is like a labeled box. The label has the name, and inside is an item. You can swap the item for another one. Limitation of the analogy: in Java, a box has a strict type—you cannot put text into a box meant for whole numbers.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int age = 21;
        System.out.println(age);
        age = 22;
        System.out.println(age);
        int next = age + 1;
        System.out.println(next);
    }
}
```

```output
21
22
23
```

Let's trace execution line by line:

| Line | What happens | `age` | `next` |
| :--- | :--- | :--- | :--- |
| `int age = 21;` | Variable `age` is created and `21` is stored in it | `21` | none |
| `System.out.println(age);` | Current value of `age` is printed | `21` | none |
| `age = 22;` | Old value is replaced with `22` (don't write `int` again!) | `22` | none |
| `int next = age + 1;` | `22 + 1` is computed, `next` is created, and `23` is stored in it | `22` | `23` |

**Naming rules:** you can use letters, digits, `_`, and `$`; a name cannot start with a digit and cannot match a keyword (`class`, `int`). By convention, variable names use `camelCase`: `userName`, `totalPrice`.

### Common Mistakes (Lesson 2.1)

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `int age; System.out.println(age);` | `variable age might not have been initialized` | Assign a value before using it: `int age = 0;` |
| `int a = 1; int a = 2;` | `variable a is already defined` | Don't repeat `int` the second time: `a = 2;` |
| `int 1age = 5;` | Name starts with a digit | `int age1 = 5;` |

### Mini-Practice. Swapping Values

Given `int a = 3;` and `int b = 8;`, swap their values using a regular third `int` variable (choose the name yourself, such as `temp`—short for *temporary*), like pouring two glasses using an empty third glass, and print both.

## Lesson 2.2. Primitive Data Types

Java has 8 primitive types. They differ in memory size and value range:

| Type | Size | Range / values | When to use |
| :--- | :--- | :--- | :--- |
| `byte` | 8 bits | `-128` to `127` | Working with raw bytes |
| `short` | 16 bits | `-32,768` to `32,767` | Rarely used |
| `int` | 32 bits | `-2,147,483,648` to `2,147,483,647` | **Primary type for whole numbers** |
| `long` | 64 bits | up to `±9.2 quintillion` (`L` at the end: `8_100_000_000L`) | Very large whole numbers |
| `float` | 32 bits | ~7 significant digits (`f` at the end: `0.5f`) | Graphics, saving memory |
| `double` | 64 bits | ~15 significant digits | **Primary type for decimal numbers** |
| `char` | 16 bits | single UTF-16 character (`'A'`) | A single letter, digit, or symbol |
| `boolean` | not fixed | only `true` or `false` | Logical (boolean) values |

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int apples = 12;
        long population = 8_100_000_000L;
        double price = 49.99;
        float ratio = 0.5f;
        char grade = 'A';
        boolean isOpen = true;
        System.out.println(apples + " | " + population + " | " + price
                + " | " + ratio + " | " + grade + " | " + isOpen);
    }
}
```

```output
12 | 8100000000 | 49.99 | 0.5 | A | true
```

## Lesson 2.3. Strings (`String`)

`String` is a built-in class for text in double quotes (`"Anna"`). Characters in a string are indexed **starting from zero** (`0, 1, 2...`).

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        String s = "Hello, Java";
        System.out.println("Sum: " + 1 + 2);   // "Sum: 12" (left to right)
        System.out.println("Sum: " + (1 + 2)); // "Sum: 3" (parentheses first)
        System.out.println(s.length());          // 11
        System.out.println(s.charAt(0));         // H
        System.out.println(s.substring(0, 5));   // Hello
        System.out.println(s.contains("Java"));  // true
        System.out.println(s.toUpperCase());     // HELLO, JAVA
        System.out.println(s);                 // Hello, Java (unchanged)
    }
}
```

```output
Sum: 12
Sum: 3
11
H
Hello
true
HELLO, JAVA
Hello, Java
```

| Operation | What it does | Example (`s = "Hello, Java"`) | Result |
| :--- | :--- | :--- | :--- |
| `s.length()` | Number of characters | `s.length()` | `11` |
| `s.charAt(i)` | Character at index `i` | `s.charAt(7)` | `'J'` |
| `s.substring(a, b)` | Slice from `a` to `b` (excluding `b`) | `s.substring(0, 5)` | `"Hello"` |
| `s.indexOf(x)` | Index of first occurrence or `-1` | `s.indexOf("Java")` | `7` |
| `s.contains(x)` | Whether substring is present | `s.contains("Hello")` | `true` |
| `s.toUpperCase()` | Uppercase copy | `s.toUpperCase()` | `"HELLO, JAVA"` |
| `s.strip()` | Removes leading/trailing whitespace (Java 11+) | `" hi ".strip()` | `"hi"` |

**Escape sequences:** `\n` (newline), `\t` (tab), `\"` (double quote inside a string), `\\` (backslash). Strings in Java are **immutable**, and their contents must be compared with `.equals()`, not `==`.

### Mini-Practice. Working with a String

For `String word = "programming";`, print its length, first letter, and last letter using `word.charAt(word.length() - 1)` (answer: `11`, `p`, `g`).

## Lesson 2.4. Screen Output: `print`, `println`, `printf`, and `Locale.US`

- `println(x)` — prints and moves to a new line.
- `print(x)` — stays on the same line.
- `printf(pattern, values...)` — inserts values using format specifiers: `%d` (integer), `%f` (floating-point), `%.2f` (2 decimal places), `%s` (string), `%c` (character), `%b` (`boolean`), `%n` (newline), `%%` (literal `%`).
- `String.format(pattern, values...)` — works the same way, but returns the formatted string instead of printing it.

On a computer with European/Russian regional settings, `printf("%.2f", 49.5)` outputs `49,50` (with a comma!). To always get a dot, pass `Locale.US` (requires `import java.util.Locale;`):

```java
// Program, file Main.java
import java.util.Locale;

public class Main {
    public static void main(String[] args) {
        double price = 49.5;
        System.out.printf(Locale.US, "Price: %.2f%n", price);
        System.out.println(String.format(Locale.US, "%.3f", 3.14159));
    }
}
```

```output
Price: 49.50
3.142
```

## Lesson 2.5. Primitives and References: First Look

| Property | Primitive type (`int`, `double`) | Reference type (`String`, arrays) |
| :--- | :--- | :--- |
| What is stored in the variable | The value itself | A reference (pointer) to an object in memory |
| Type name | Lowercase | Capitalized (`String`) |
| Can it hold `null`? | No | Yes (`String s = null;`) |
| Does it have methods (`x.method()`)? | No | Yes |

With `int a = 5; int b = a; b = 6;`, only `b` changes while `a` stays `5`. Calling a method on `null` throws `NullPointerException`.

## Lesson 2.6. Arithmetic, Operator Precedence, Division, and `Math`

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        System.out.println(7 / 2);          // 3 (integer division!)
        System.out.println(7 / 2.0);        // 3.5 (floating-point division)
        System.out.println(7 % 2);          // 1 (remainder)
        System.out.println(-7 % 3);         // -1 (sign matches left operand)
        System.out.println(2 + 3 * 4);      // 14 (* before +)
        System.out.println((2 + 3) * 4);    // 20 (parentheses first)
        // int overflow -> -2147483648, double precision -> 0.30000000000000004
        System.out.println(Integer.MAX_VALUE + 1);
        System.out.println(0.1 + 0.2);
    }
}
```

```output
3
3.5
1
-1
14
20
-2147483648
0.30000000000000004
```

**The `Math` class (no `import` needed):** `Math.sqrt(16)` (`4.0`), `Math.pow(2, 10)` (`1024.0`), `Math.abs(-7)` (`7`), `Math.max(a, b)`, `Math.min(a, b)`, `Math.round(2.5)` (`3`), `Math.PI`.

## Lesson 2.7. Increment, Decrement, and Compound Assignment

`x++` increases `x` by 1, `x--` decreases it by 1. Compound assignment: `x += 5`, `x -= 2`, `x *= 3`, `x /= 4`, `x %= 4`.

| Line | What happens | `count` |
| :--- | :--- | :--- |
| `int count = 5;` | Initial value | `5` |
| `count++;` | `5 + 1` | `6` |
| `count += 10;` | `6 + 10` | `16` |
| `count /= 4;` | `16 / 4` | `4` |

Expressions like `b = a++` (postfix: uses the old value first, then increments) and `c = ++a` (prefix: increments first, then uses the new value) are easy to misread—it's better to always write `a++;` on its own line.

## Lesson 2.8. Type Conversion and Parsing Strings to Numbers

- **Implicit widening:** `byte → short → int → long → float → double` (and `char → int`). Safe; no data is lost.
- **Explicit casting:** `(int) 3.99` → `3` (fractional part is truncated); `(double) 7 / 2` → `3.5`, whereas `(double) (7 / 2)` → `3.0`!
- **Strings and numbers:** `Integer.parseInt("42")` → `42`; `Double.parseDouble("3.5")` → `3.5`; `String.valueOf(42)` → `"42"`.
- **What `char` is:** a 16-bit UTF-16 code (`'A'` is stored internally as `65`, so `(char) ('A' + 1)` gives `'B'`).

## Lesson 2.9. Comparisons, Logical Operators, and Ranges

Comparison operators (`==`, `!=`, `>`, `<`, `>=`, `<=`) return a `boolean`. Logical operators: `&&` (AND), `||` (OR), `!` (NOT).

| `a` | `b` | `a && b` | `a || b` | `!a` |
| :--- | :--- | :--- | :--- | :--- |
| `true` | `true` | `true` | `true` | `false` |
| `true` | `false` | `false` | `true` | `false` |
| `false` | `true` | `false` | `true` | `true` |
| `false` | `false` | `false` | `false` | `true` |

Checking the inclusive range `1..20`: `battery >= 1 && battery <= 20`. Short-circuit evaluation: in `x != 0 && 10 / x > 1`, when `x == 0`, the right side is not evaluated at all (preventing division by zero).

## Lesson 2.10. Variable Scope

A variable lives from its declaration until the closing `}` of its enclosing block. Inside a nested block, you cannot declare a variable with a name already taken outside (`variable x is already defined`).

## Lesson 2.11. Reading Input: `Scanner`

```java
// Program, file Main.java
import java.util.Locale;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        sc.useLocale(Locale.US); // use dot for decimals on any system

        System.out.print("Name: ");
        String name = sc.nextLine();
        System.out.print("Age and height: ");
        int age = sc.nextInt();
        double height = sc.nextDouble();
        System.out.println(name + ": " + age + " years, " + height + " m");
    }
}
```

```input
Anna
21 1.68
```

```output
Name: Age and height: Anna: 21 years, 1.68 m
```

> **Note.** `sc` here is just a variable name (short for *scanner*); you can pick any name you like (for example, `input` or `scanner`). The expression `new Scanner(System.in)` creates an object for reading from the keyboard (more on `new` in Stage 10).

> **Heads up.** The `nextLine()` after `nextInt()`/`nextDouble()` trap: reading a number leaves the Enter keystroke in the input stream, so the next `nextLine()` reads an empty string! Solution: either add an extra `sc.nextLine();` after the number, or read everything with `nextLine()` and convert using `Integer.parseInt()`.

## Lesson 2.12. Runtime Errors and Logic Errors

```error
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at Main.main(Main.java:6)
```

Common Stage 2 exceptions: `ArithmeticException` (`10 / 0`), `NumberFormatException` (`Integer.parseInt("abc")`), `InputMismatchException` (expected a number, got letters), `StringIndexOutOfBoundsException` (`"abc".charAt(10)`), `NullPointerException` (calling a method on `null`).

A **logic error** doesn't crash the program, but produces the wrong answer (`double avg = a + b / 2;`). Track it down by printing intermediate values with `System.out.println`.

## Lesson 2.13. Debugger in the IDE: Looking Inside Your Code

When a program computes the wrong result, instead of adding dozens of `System.out.println` statements, developers use a **debugger**—it pauses the program at a chosen line and shows every variable in real time.

1. **Set a *breakpoint*:** click to the left of a line number in IntelliJ IDEA (a red dot will appear).
2. **Run in debug mode:** click the green bug icon (*Debug*) instead of the regular play triangle—the program will pause at the red dot *before* executing that line.
3. **Step through the code:**

| Button in IntelliJ IDEA | Shortcut | What it does |
| :--- | :--- | :--- |
| **Step Over** | `F8` | Executes the current line and moves to the next one |
| **Step Into** | `F7` | Steps inside a called method (Stage 6) |
| **Resume** | `F9` | Continues execution until the next breakpoint |
| **Stop** | `Ctrl+F2` | Stops the program |

At the bottom in the *Variables* pane, you will immediately see the exact value of every variable at the current step.

### Task 006. Profile in Variables

- **What you'll need:** Lessons 2.1–2.3.
- **Assignment:** create variables `String name`, `int age`, `double height`, `boolean isStudent` and print a 4-line profile (`Name: ...`, `Age: ...`, `Height: ...`, `Student: ...`).
- *Hints: see Appendix A, Task 006.*

### Task 007. Area and Perimeter

- **What you'll need:** Lessons 2.2, 2.6 (`Math.PI`).
- **Assignment:** given rectangle sides `7` and `4` (`int`) and circle radius `3.0` (`double`), print the area and perimeter of the rectangle, and the area and circumference of the circle.
- *Hints: see Appendix A, Task 007.*

### Task 008. Seconds to Hours, Minutes, and Seconds

- **What you'll need:** Lesson 2.6 (`/`, `%`).
- **Assignment:** convert `3725` seconds and print `1 h 2 min 5 s`. Test with `59`, `60`, `3600`, `86399`.
- *Hints: see Appendix A, Task 008.*

### Task 009. Temperature (`Locale.US` and `printf`)

- **What you'll need:** Lessons 2.4, 2.6, 2.11.
- **Assignment:** read a temperature in Celsius (`double`), convert it using `F = C * 9.0 / 5 + 32`, and print it with 1 decimal place (`37` → `Fahrenheit: 98.6`).
- *Hints: see Appendix A, Task 009.*

### Task 010. Tip Calculator

- **What you'll need:** Lessons 2.4, 2.6, 2.11.
- **Assignment:** read a bill total (`double`) and tip percentage (`int`). Print `Tip: ...` and `Total: ...` with two decimal places (`80` and `10` → `Tip: 8.00`, `Total: 88.00`).
- *Hints: see Appendix A, Task 010.*

### Task 011. Name Analysis

- **What you'll need:** Lessons 2.3, 2.11.
- **Assignment:** read a full name as a single line (`Ivan Petrov`) and print 4 lines: its length (`11`), first letter (`I`), last letter (`v`), and the name in uppercase (`IVAN PETROV`).
- *Hints: see Appendix A, Task 011.*

### Task 012. Number Checks (`boolean`)

- **What you'll need:** Lessons 2.9, 2.11.
- **Assignment:** read an integer `n` and print three lines (`true`/`false`): whether `n` is in `1..100`, whether it is even, and whether it is divisible by 3 or 5.
- *Hints: see Appendix A, Task 012.*

### Task 013. Find the Logic Error

- **What you'll need:** Lessons 2.6, 2.12.
- **Assignment:** fix two errors in the code below so that for `10`, `20`, `25` it prints `Average: 18.333333333333332`:

```java
// Program with a logic error (Task 013)
public class Main {
    public static void main(String[] args) {
        int a = 10;
        int b = 20;
        int c = 25;
        double average = a + b + c / 3;
        System.out.println("Average: " + average);
    }
}
```

- *Hints: see Appendix A, Task 013.*

### Check Yourself (Stage 2)

- Why doesn't `0.1 + 0.2` in `double` equal exactly `0.3`?
- How does `(double) 7 / 2` differ from `(double) (7 / 2)`?
- How do you avoid `nextLine()` being "skipped" after `nextInt()`?
- *Answer keys: see Appendix F, Stage 2 (these are answers — go here only to check if you answered correctly).*
