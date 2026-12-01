<!-- pagebreak -->

# Stage 4. Loops

A single pass through a loop body is called an **iteration**. Loops let you perform repetitive actions without copying and pasting code—processing 10 or 10,000 items with the same compact block.

> **Analogy.** A loop is like the command "while there is food in the bowl, eat": before every spoonful, the condition is checked. Limitation of the analogy: a computer checks the condition strictly by a formula, not "by eye."

## Lesson 4.1. The `while` Loop

**Why this matters:** `while` is ideal when you **don't know in advance** how many repetitions you will need (for example, prompting until the user enters the right password, or reading until the end of a file).

`while` checks the condition **before** each iteration. If the condition is false right away, the body will not run even once.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int i = 1;
        while (i <= 3) {
            System.out.println("Step " + i);
            i++;
        }
        System.out.println("Done");
    }
}
```

```output
Step 1
Step 2
Step 3
Done
```

| Iteration | `i` at check | `i <= 3` | What happens | `i` after body |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `1` | `true` | Prints `Step 1`, then `i++` | `2` |
| 2 | `2` | `true` | Prints `Step 2`, then `i++` | `3` |
| 3 | `3` | `true` | Prints `Step 3`, then `i++` | `4` |
| check | `4` | `false` | Exits loop, prints `Done` | `4` |

## Lesson 4.2. The `do-while` Loop

**Why this matters:** use `do-while` when an action must happen **at least once** (such as showing a menu or asking for input) before deciding whether to repeat it.

`do-while` executes the body once first, and then checks the condition (at least 1 iteration). A `;` is placed after `while (...)`.

```java
// Program, file Main.java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n;
        do {
            System.out.print("Enter a positive number: ");
            n = sc.nextInt();
        } while (n <= 0);
        System.out.println("Accepted: " + n);
    }
}
```

```input
-5
0
7
```

```output
Enter a positive number: Enter a positive number: Enter a positive number: Accepted: 7
```

## Lesson 4.3. The `for` Loop

**Why this matters:** use `for` when you know the number of steps ahead of time (repeat 10 times, walk through numbers from `1` to `100`). The `for` loop packs three parts into its parentheses: `(initialization; condition; update)`.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        for (int i = 0; i < 5; i++) {
            System.out.print(i + " ");
        }
        System.out.println();
        for (int i = 10; i > 0; i -= 3) {
            System.out.print(i + " ");
        }
    }
}
```

```output
0 1 2 3 4 
10 7 4 1 
```

How `for (int i = 0; i < 3; i++)` runs step by step:
1. `int i = 0` runs **once** at the very start.
2. The condition `i < 3` is checked. If `true`, the loop body executes.
3. After the body, `i++` runs, and Java returns to step 2. When `i` becomes `3`, `3 < 3` is `false`, so the loop ends.

**Counter scope:** a variable `i` declared inside `for (...)` lives only inside that loop. After `}`, it no longer exists—which is why two side-by-side `for` loops can both safely use `i`.

## Lesson 4.4. Counters and Accumulators

**Why this matters:** a loop just repeats work; to compute a total (a receipt sum, how many A grades, a high score), you accumulate the result in a variable declared **before** the loop.

| Pattern | Initial value | What it does in the loop | Example |
| :--- | :--- | :--- | :--- |
| Sum accumulator | `sum = 0` | `sum += x;` | Sum of numbers |
| Product accumulator | `product = 1` | `product *= x;` | Factorial |
| Counter | `count = 0` | `count++;` on condition | How many even numbers |
| Finding maximum | `max = first element` | `if (x > max) max = x;` | Largest number |

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int sum = 0;
        int evenCount = 0;
        for (int x = 1; x <= 6; x++) {
            sum += x;
            if (x % 2 == 0) {
                evenCount++;
            }
        }
        System.out.println("Sum 1..6: " + sum);
        System.out.println("Even count: " + evenCount);
    }
}
```

```output
Sum 1..6: 21
Even count: 3
```

> **Remember.** When finding a maximum, never start with `max = 0`—if all entered numbers are negative, the answer will be wrong (`0`). Start with the first element (or `Integer.MIN_VALUE` when reading numbers one by one).

## Lesson 4.5. Nested Loops

**Why this matters:** nested loops handle rows and columns—printing tables, drawing patterns, traversing 2D grids, or comparing pairs of items.

For each single iteration of the outer loop, the inner loop runs **completely** from start to finish.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        for (int row = 1; row <= 4; row++) {
            for (int col = 1; col <= row; col++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

```output
*
**
***
****
```

Notice how the inner counter `col` resets to `1` for every new `row`:

| `row` | Values `col` takes (`1..row`) | Printed on that line |
| :--- | :--- | :--- |
| `1` | `1` | `*` |
| `2` | `1, 2` | `**` |
| `3` | `1, 2, 3` | `***` |
| `4` | `1, 2, 3, 4` | `****` |

## Lesson 4.6. `break`, `continue`, and Infinite Loops

- `break` — immediately exits the loop (useful when you found what you needed or the user typed `"exit"`).
- `continue` — skips the rest of the current iteration and jumps to the next one (in `while`, make sure to update the counter *before* `continue`!).
- An infinite loop `while (true)` is used when the exit is checked inside the body via `if (...) break;`. You can stop a stuck program with the **Stop** button in the IDE or `Ctrl+C` in the terminal.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        for (int i = 1; i <= 7; i++) {
            if (i % 2 == 0) {
                continue; // skip even numbers
            }
            if (i == 7) {
                break;    // stop at 7
            }
            System.out.print(i + " ");
        }
    }
}
```

```output
1 3 5 
```

## Lesson 4.7. Common Loop Mistakes and Random Numbers (`Random`)

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `while (i < 5) { ... }` without `i++` | Infinite loop | Update the counter in the body |
| `for (int i = 0; i < 5; i++);` | Semicolon makes the body empty | Remove `;` before `{` |
| `for (int i = 0; i <= n; i++)` | Off-by-one error | Choose `<` or `<=` intentionally |
| `int product = 0;` | Zeroes out the product | Start with `1` |
| `continue` in `while` before `i++` | Counter stops growing, loop hangs | Update counter before `continue` |

**Random numbers:** `import java.util.Random;`, `Random rnd = new Random();` (where `rnd` is just a chosen variable name), `rnd.nextInt(100) + 1` gives a random number from `1` to `100`. For debugging, it's handy to set a fixed seed `new Random(42)`.

### Mini-Practice (Stage 4)

1. Use `while` to print the numbers from 5 down to 1 and the word `Go!`.
2. Compute the sum of all odd numbers from 1 to 99 (answer: `2500`).

### Task 019. Multiplication Table

- **What you'll need:** Lessons 2.11, 4.3.
- **Assignment:** read a number `n` from 1 to 9 and print its multiplication table from 1 to 10 (`7 x 1 = 7` ... `7 x 10 = 70`).
- *Hints: see Appendix A, Task 019.*

### Task 020. FizzBuzz

- **What you'll need:** Lessons 3.2, 4.3.
- **Assignment:** print the numbers from `1` to `15` (one per line): replace multiples of 3 with `Fizz`, multiples of 5 with `Buzz`, and multiples of both 3 and 5 with `FizzBuzz`.
- *Hints: see Appendix A, Task 020.*

### Task 021. Sum and Count of Digits

- **What you'll need:** Lessons 2.6 (`/`, `%`), 4.2 (`do-while`).
- **Assignment:** read a non-negative integer (e.g., `1234`) and print the sum of its digits (`10`) and the number of digits (`4`) using arithmetic. Test with `0`.
- *Hints: see Appendix A, Task 021.*

### Task 022. Prime Number Check

- **What you'll need:** Lessons 4.3, 4.6 (`break`, `boolean` flag).
- **Assignment:** read an integer and print `Prime` or `Not prime`. Numbers less than 2 are not prime. Test with `1`, `2`, `7`, `9`, `17`.
- *Hints: see Appendix A, Task 022.*

### Task 023. Guess the Number

- **What you'll need:** Lessons 4.6, 4.7 (`Random`, `Scanner`, `while (true)`).
- **Assignment:** the computer picks a secret number from 1 to 100. For each guess, it replies `Higher` or `Lower`. When guessed correctly, it prints `Correct! Attempts: N`.
- *Hints: see Appendix A, Task 023.*

### Task 024. Capstone Project "Expense Tracker" (Step 2)

- **What you'll need:** `Scanner`, `Locale.US`, `while (true)`, `break`, `continue`, accumulator and counter.
- **Assignment:** the user enters purchase amounts one after another until `0` (stop). Negative numbers are ignored with a warning. After `0`, print the count of recorded purchases, total amount, and average receipt.
- *Hints: see Appendix A, Task 024.*

### Check Yourself (Stage 4)

- When should you choose `for` vs. `while`?
- Why can't you use `0` as the initial value when searching for a maximum?
- What does `break` do, and what does `continue` do?
- *Answer keys: see Appendix F, Stage 4 (these are answers — go here only to check if you answered correctly).*
