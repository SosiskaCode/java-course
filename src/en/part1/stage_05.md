<!-- pagebreak -->

# Stage 5. Arrays

An **array** is an ordered collection of values of the same type with a fixed length.

**Why this matters:** imagine you need to store the test scores of 30 students or daily expenses for a month. Creating 30 separate variables (`score1`, `score2`, ..., `score30`) is painful, and looping over them is impossible. An array solves this: all 30 values live under one name, and you can reach any of them by its position (index).

> **Analogy.** An array is like a row of numbered lockers at a train station. Each locker has a number (starting from `0`), all lockers are the same size (same data type), and once the cabinet is built you cannot insert an extra locker in the middle (fixed length). Limitation of the analogy: a real locker can be empty, whereas in Java every slot in a newly created array is immediately filled with a default value (`0`, `false`, or `null`).

## Lesson 5.1. What Is an Array and Zero-Based Indexing

```text
int[] scores = {80, 95, 70};

index:    0   1   2
element: 80  95  70
```

| Concept | What it is | Example |
| :--- | :--- | :--- |
| **Array** | The entire container | `scores` |
| **Index** | Position (always starts at `0`, last is `length - 1`) | `1` in `scores[1]` |
| **Element** | Value at that position | `95` |

Creating an empty array of length `5`: `int[] a = new int[5];` (numbers default to `0` / `0.0`, `boolean` to `false`, `String` to `null`). The length of an array is the property `a.length` (no parentheses!).

**Why is the last index `length - 1` instead of `length`?** Because counting starts at `0`. If an array has `3` elements, their indices are `0`, `1`, and `2`. Index `3` does not exist.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int[] scores = new int[3]; // [0, 0, 0]
        scores[0] = 80;
        scores[1] = 95;
        scores[2] = 70;

        System.out.println("First: " + scores[0]);
        System.out.println("Last: " + scores[scores.length - 1]);
        System.out.println("Length: " + scores.length);
    }
}
```

```output
First: 80
Last: 70
Length: 3
```

## Lesson 5.2. Iteration, `for-each`, and Keyboard Input

**Why this matters:** to compute a sum, find a maximum, or print every element, you walk through the array with a loop. A regular `for` loop gives you the index `i` (so you can both read and modify `data[i]`), while `for-each` is shorter when you only need to read values.

```java
// Program, file Main.java
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] data = new int[n];
        for (int i = 0; i < data.length; i++) {
            data[i] = sc.nextInt();
        }
        int sum = 0;
        for (int x : data) { // for-each is read-only!
            sum += x;
        }
        System.out.println("Sum: " + sum);
    }
}
```

```input
4
10 20 30 40
```

```output
Sum: 100
```

Let's trace how both loops run on input `10 20 30 40`:
1. `new int[4]` creates `[0, 0, 0, 0]`.
2. First loop: `i = 0` → `data[0] = 10`; `i = 1` → `data[1] = 20`; `i = 2` → `data[2] = 30`; `i = 3` → `data[3] = 40`. When `i = 4`, `4 < 4` is false, so the loop stops.
3. Second loop (`for-each`): copies `10`, `20`, `30`, `40` into `x` one by one and adds each to `sum`.

> **Remember.** Inside `for (int x : data)`, the variable `x` receives a *copy* of the element's value. Assigning `x = 0;` will not change the array itself—to modify elements, use a regular `for` loop with indices `data[i]`.

## Lesson 5.3. Common Algorithms, Sorting, and the `Arrays` Class

For frequent array operations, Java provides the helper class `java.util.Arrays`:

| Method (`import java.util.Arrays;`) | What it does | Example |
| :--- | :--- | :--- |
| `Arrays.toString(a)` | Converts an array to a readable string | `[7, 3, 9]` |
| `Arrays.sort(a)` | Sorts the array in ascending order | `{1, 2, 3}` |
| `Arrays.fill(a, x)` | Fills all elements with `x` | `[8, 8, 8]` |
| `Arrays.copyOf(a, n)` | Creates a **new** copy of length `n` | Independent copy |
| `Arrays.equals(a, b)` | Compares the contents of two arrays | `true` / `false` |

```java
// Program, file Main.java
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] nums = {7, 3, 9, 1};
        Arrays.sort(nums);
        System.out.println("Sorted: " + Arrays.toString(nums));

        int[] padded = Arrays.copyOf(nums, 6); // extra slots become 0
        System.out.println("Copy of length 6: " + Arrays.toString(padded));
    }
}
```

```output
Sorted: [1, 3, 7, 9]
Copy of length 6: [1, 3, 7, 9, 0, 0]
```

**Bubble sort (manual):** walk through the array, compare adjacent elements `a[j]` and `a[j + 1]`, and swap them using a third temporary variable (`int temp = a[j]; a[j] = a[j + 1]; a[j + 1] = temp;`) if the left one is greater than the right one. On each pass, the largest remaining element "bubbles" to the end.

Let's trace the first pass on `{5, 1, 4}`:
1. `j = 0`: compare `5` and `1`. `5 > 1` → swap: `{1, 5, 4}`.
2. `j = 1`: compare `5` and `4`. `5 > 4` → swap: `{1, 4, 5}`.
3. `5` is now in its final spot at the end! On the next pass, we check `1` and `4` (`1 > 4` is false, no swaps—the array is sorted).

## Lesson 5.4. Two-Dimensional Arrays

**Why this matters:** grade tables, a tic-tac-toe board, or a weekly schedule by day and hour all naturally form a grid of rows and columns.

A two-dimensional array `int[][] grid` is an array where each element is itself an array (one row of the table). `grid.length` is the number of rows, and `grid[row].length` is the length of a specific row.

```java
// Program, file Main.java
public class Main {
    public static void main(String[] args) {
        int[][] grid = {
            {1, 2, 3},
            {4, 5, 6}
        };

        for (int row = 0; row < grid.length; row++) {
            for (int col = 0; col < grid[row].length; col++) {
                System.out.print(grid[row][col] + " ");
            }
            System.out.println();
        }
    }
}
```

```output
1 2 3 
4 5 6 
```

Here, `grid[0][2]` means row `0`, column `2`, which is `3`.

## Lesson 5.5. Arrays as Reference Types: Copying and Comparing

**Why this matters:** without understanding how arrays live in memory, you can accidentally overwrite your original data while thinking you are editing a copy.

The variable `int[] a` does not hold the numbers directly—it holds a **reference (memory address)** pointing to the array object on the heap. Assigning `int[] b = a;` only copies that address, so `a` and `b` point to the **exact same array** (like two remotes controlling one TV). Changing `b[0] = 99` immediately changes `a[0]`, and `a == b` evaluates to `true`.

```java
// Program, file Main.java
import java.util.Arrays;

public class Main {
    public static void main(String[] args) {
        int[] a = {1, 2, 3};
        int[] b = a;                           // same reference!
        int[] c = Arrays.copyOf(a, a.length);  // true independent array

        b[0] = 99;
        System.out.println("a: " + Arrays.toString(a)); // [99, 2, 3]
        System.out.println("c: " + Arrays.toString(c)); // [1, 2, 3]
        System.out.println("a == b: " + (a == b));               // true
        System.out.println("a == c: " + (a == c));               // false
        System.out.println("equals(a, b): " + Arrays.equals(a, b)); // true
    }
}
```

```output
a: [99, 2, 3]
c: [1, 2, 3]
a == b: true
a == c: false
equals(a, b): true
```

## Lesson 5.6. Common Array Mistakes

```error
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 3 out of bounds for length 3
    at Main.main(Main.java:5)
```

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `for (int i = 0; i <= a.length; i++)` | Index reaches `length` | `i < a.length` |
| `a[a.length]` | Out of bounds | `a[a.length - 1]` |
| `System.out.println(a);` | Prints `[I@1b6d3586` | `Arrays.toString(a)` |
| `String[] s = new String[3]; s[0].length();` | Elements default to `null` | Assign strings first |
| `int[] b = a;` instead of copying | Copies the reference | `Arrays.copyOf(a, a.length)` |

### Mini-Practice (Stage 5)

1. Replace the elements of `{1, 2, 3, 4, 5}` with their squares and print using `Arrays.toString`.
2. For `{{1, 2, 3}, {4, 5, 6}, {7, 8, 9}}`, find the sum of the main diagonal (answer: `15`).

### Task 025. Array Statistics

- **What you'll need:** Lessons 2.4, 5.2.
- **Assignment:** read `n`, then `n` integers. Print `Min`, `Max`, `Sum`, and `Average` (with 2 decimal places using `printf(Locale.US, ...)`).
- *Hints: see Appendix A, Task 025.*

### Task 026. Reverse an Array in Place

- **What you'll need:** Lessons 2.1, 5.2, 5.3.
- **Assignment:** read `n` and `n` integers, reverse the array in place (without a second array), and print it using `Arrays.toString`.
- *Hints: see Appendix A, Task 026.*

### Task 027. Count and Find Index

- **What you'll need:** Lessons 4.4, 5.2.
- **Assignment:** read `n`, `n` numbers, and a target `x`. Print `Count: ...` and `First index: ...` (or `-1`).
- *Hints: see Appendix A, Task 027.*

### Task 028. Words in a String (`split`)

- **What you'll need:** Lessons 2.3, 2.11, `split(" ")`.
- **Assignment:** read a line of space-separated words, split it into `String[] words = line.split(" ");` (the `split` method splits a string by spaces), and print the word count and the longest word (if tied, the first one).
- *Hints: see Appendix A, Task 028.*

### Task 029. Grade Table (2D Array)

- **What you'll need:** Lesson 5.4, `printf(Locale.US, ...)`.
- **Assignment:** for `int[][] marks = {{5, 4, 5, 3}, {4, 4, 4, 5}, {3, 5, 5, 5}};`, print each student's average grade (`Student 1: 4.25`) and the best student (`Best: Student 3`).
- *Hints: see Appendix A, Task 029.*

### Task 030. Bubble Sort

- **What you'll need:** Lessons 5.2, 5.3.
- **Assignment:** read `n` and `n` integers, sort the array in ascending order **manually** using bubble sort (without `Arrays.sort`), and print it with `Arrays.toString`.
- *Hints: see Appendix A, Task 030.*

### Check Yourself (Stage 5)

- What is the difference between `a`, `i`, and `a[i]`?
- Why is `int[] b = a;` dangerous when you need an independent copy?
- What error occurs when accessing `a[a.length]`?
- *Answer keys: see Appendix F, Stage 5 (these are answers — go here only to check if you answered correctly).*
