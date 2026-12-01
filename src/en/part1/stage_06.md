<!-- pagebreak -->

# Stage 6. Methods and the Call Stack

A **method** is a named block of code that solves a single task and can be called many times.

**Why this matters:** when an entire program lives inside `main`, it quickly turns into a giant wall of code that is hard to read or fix. Methods let you break a big problem into clear, named steps (`readData()`, `calculateTotal()`, `printReport()`) and reuse logic without copying and pasting.

> **Analogy.** A method is like a recipe in a cookbook: written once, and you can cook from it as many times as you like. Limitation of the analogy: a method may produce no result (`void`).

## Lesson 6.1. Declaring and Calling a Method

```java
// Program, file Main.java
public class Main {
    static void printLine() {
        System.out.println("----------");
    }

    public static void main(String[] args) {
        printLine();
        System.out.println("Report");
        printLine();
    }
}
```

```output
----------
Report
----------
```

How this runs step by step:
1. Every program starts in `main`.
2. At `printLine();`, execution **temporarily jumps** into `printLine()`, prints `----------`, and **returns** to the very next line in `main`.
3. `Report` is printed.
4. The second `printLine();` jumps into the method again, prints the line, and returns to `main`.

Methods are written **inside a class**, but **outside** other methods (in any order relative to `main`).

## Lesson 6.2. Parameters, Arguments, and Return Values (`return`)

**Why this matters:** `printLine()` always does the exact same thing. To make a method work on different inputs (like adding any two numbers or checking any password), you pass **parameters** and get the result back with **`return`**.

- **Parameter** (`int a, int b`) — a variable in the method declaration (a placeholder).
- **Argument** (`2, 3`) — the concrete value passed when calling the method.
- **`return`** computes the result and immediately exits the method. If a method returns a value (not `void`), `return` must execute along every possible path.

```java
// Program, file Main.java
public class Main {
    static int max(int a, int b) {
        if (a > b) {
            return a; // exits immediately with a
        }
        return b;     // runs only if a <= b
    }

    public static void main(String[] args) {
        int best = max(12, 25);
        System.out.println("Max: " + best);
        System.out.println("Again: " + max(100, 40));
    }
}
```

```output
Max: 25
Again: 100
```

## Lesson 6.3. Local Variables and Call Chains (Call Stack)

Variables declared inside a method are visible only inside it—when the method finishes, they are destroyed.

> **Analogy.** The call stack is like a stack of plates: each method call places a new "plate" (a memory frame holding its local variables) on top. When the method finishes, its plate is removed from the top, returning control to the one beneath. Limitation of the analogy: if too many plates pile up (infinite recursion), the stack overflows (`StackOverflowError`).

When `main` calls `calculate(0)`, and that calls `divide(10, 0)`, `divide` sits at the top of the stack. In an error, you see the path from the crash site back to `main`:

```error
Exception in thread "main" java.lang.ArithmeticException: / by zero
    at Main.divide(Main.java:3)
    at Main.calculate(Main.java:7)
    at Main.main(Main.java:12)
```

Read it like this: line 12 in `main` called `calculate`, line 7 in `calculate` called `divide`, and line 3 in `divide` divided by zero.

## Lesson 6.4. Method Overloading

**Why this matters:** it is convenient to give the same action one name across different types (just like `System.out.println` can print an `int`, a `String`, or a `double`).

Inside the same class, you can declare multiple methods with the same name as long as they differ in the **number, types, or order of parameters** (`sum(int, int)` and `sum(double, double)`). Differing only in return type (`int sum` vs. `double sum` with identical parameters) is rejected by the compiler.

```java
// Program, file Main.java
public class Main {
    static int sum(int a, int b) {
        return a + b;
    }

    static double sum(double a, double b) {
        return a + b;
    }

    static int sum(int a, int b, int c) {
        return a + b + c;
    }

    public static void main(String[] args) {
        System.out.println(sum(2, 3));       // calls sum(int, int)
        System.out.println(sum(2.5, 1.5));   // calls sum(double, double)
        System.out.println(sum(1, 2, 3));    // calls sum(int, int, int)
    }
}
```

```output
5
4.0
6
```

## Lesson 6.5. Argument Passing: Pass-by-Value

In Java, **all arguments are passed by value (copied)**:

| What is passed | What gets copied | Can the method change the variable in `main`? | Can the method change the object's contents? |
| :--- | :--- | :--- | :--- |
| Primitive (`int`) | The numeric value | No | No object |
| Reference (`int[]`) | The reference value | No (`arr = new int[3]` is not visible outside) | **Yes** (`arr[0] = 99` is visible outside) |

What happens in memory:
- Calling `doubleAll(data)` copies the **address** of `{1, 2, 3}` into `arr`. Both `data` in `main` and `arr` in `doubleAll` point to the same array on the heap, so `arr[i] *= 2` modifies it in place.
- Calling `replace(data)` executes `arr = new int[]{0, 0, 0};`, which only redirects the **local copy** `arr` to a brand-new array. `data` in `main` still points to the old address!

```java
// Program, file Main.java
import java.util.Arrays;

public class Main {
    static void doubleAll(int[] arr) {
        for (int i = 0; i < arr.length; i++) arr[i] *= 2;
    }

    static void replace(int[] arr) {
        arr = new int[]{0, 0, 0}; // changes only the local copy of the reference!
    }

    public static void main(String[] args) {
        int[] data = {1, 2, 3};
        doubleAll(data);
        System.out.println(Arrays.toString(data)); // [2, 4, 6]
        replace(data);
        System.out.println(Arrays.toString(data)); // still [2, 4, 6]!
    }
}
```

```output
[2, 4, 6]
[2, 4, 6]
```

## Lesson 6.6. Recursion (Optional Topic)

**Recursion** is when a method calls itself with a simpler argument until it reaches a **base case** (stopping condition). If the stopping condition is wrong, the stack overflows and the program crashes with `StackOverflowError`. Recursion is not required to move on to collections—most problems are simpler and faster to solve with loops.

```java
// Program, file Main.java
public class Main {
    static int factorial(int n) {
        if (n <= 1) {
            return 1; // base case: stop!
        }
        return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        System.out.println(factorial(4)); // 4 * 3 * 2 * 1 = 24
    }
}
```

```output
24
```

Tracing `factorial(3)`: `factorial(3)` waits for `3 * factorial(2)`, `factorial(2)` waits for `2 * factorial(1)`, and `factorial(1)` returns `1` immediately → `2 * 1 = 2` → `3 * 2 = 6`.

## Lesson 6.7. Common Method Mistakes

```error
Main.java:6: error: non-static method greet(String) cannot be referenced from a static context
        greet("Anna");
        ^
```

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `return` only inside `if` | `missing return statement` | Add `return` for all execution paths |
| Missing `static` on a method called from `main` | Cannot call without an object | Add `static` |
| `int r = greet("Anna");` when `void` | `void` returns no value | Remove assignment or return a value |
| Method declared inside `main` | `illegal start of expression` | Move the method to class level |

### Task 031. Helper Methods

- **What you'll need:** Lessons 6.1, 6.2.
- **Assignment:** write `boolean isEven(int n)`, `int max(int a, int b)`, and `int abs(int n)` (without `Math.abs`). Call them in `main`.
- *Hints: see Appendix A, Task 031.*

### Task 032. Power and Factorial

- **What you'll need:** loops, `long`.
- **Assignment:** write `long power(int base, int exp)` (without `Math.pow`) and `long factorial(int n)` using loops. Test `power(2, 10)` (`1024`) and `factorial(5)` (`120`).
- *Hints: see Appendix A, Task 032.*

### Task 033. Overloading `average`

- **What you'll need:** overloading, arrays.
- **Assignment:** write three overloaded `average` methods: for two `int`s, three `int`s, and `int[]` (all returning `double`).
- *Hints: see Appendix A, Task 033.*

### Task 034. Methods and Arrays

- **What you'll need:** Lesson 6.5, `Arrays.toString`.
- **Assignment:** write `int sum(int[] arr)`, `void fill(int[] arr, int value)`, and `int[] doubled(int[] arr)` (returns a new array without modifying the original).
- *Hints: see Appendix A, Task 034.*

### Task 035. Capstone Project "Expense Tracker" (Step 3)

- **What you'll need:** splitting into methods, `double[]`, `Scanner`.
- **Assignment:** extract the tracker logic into `calculateTotal(double[] expenses)`, `findMaxExpense(double[] expenses)`, and `printReport(double[] expenses)`.
- *Hints: see Appendix A, Task 035.*

### Task 036. Recursion (Advanced, Optional)

- **What you'll need:** Lesson 6.6.
- **Assignment:** solve recursively without loops: `int sumTo(int n)` and `int fib(int n)` (`fib(1)=1, fib(2)=1`). Test `sumTo(100)` (`5050`) and `fib(10)` (`55`).
- *Hints: see Appendix A, Task 036.*

### Check Yourself (Stage 6)

- Why could `doubleAll` modify the array in `main`, while `replace` could not?
- Can you overload methods by changing only the return type?
- What is a base case in recursion?
- *Answer keys: see Appendix F, Stage 6 (these are answers — go here only to check if you answered correctly).*
