<!-- pagebreak -->

# Stage 7. Wrapper Classes, Collections, and Generics

An array has a fixed length: if you create `new int[5]`, a sixth element will not fit. For dynamic lists, unique sets, and dictionaries, the standard library (`java.util`) provides **collections**.

> **Analogy.** An array is a 10-slot egg carton. An `ArrayList` is an elastic backpack that stretches automatically as you add items. A `HashSet` is a VIP guest list where the same person cannot be added twice. A `HashMap` is a coat-check counter where handing over a ticket (key) immediately retrieves your coat (value). Limitation of the analogy: `HashSet` and `HashMap` do not preserve the order in which you added items.

| Collection | What it stores | Key feature |
| :--- | :--- | :--- |
| `ArrayList` | Ordered list of values | Zero-based indices, resizes automatically |
| `HashSet` | Set without duplicates | Every element is unique, order not guaranteed |
| `HashMap` | "Key → value" pairs | Fast value lookup by key |

## Lesson 7.1. Wrapper Classes, Autoboxing, and `ArrayList`

**Why this matters:** collections in Java can store **only objects** (reference types). You cannot write `ArrayList<int>`—the compiler will reject it. For primitives, Java provides wrapper classes: `int` → `Integer`, `double` → `Double`, `boolean` → `Boolean`, `char` → `Character`, `long` → `Long`.

Java automatically converts `int` to `Integer` (**autoboxing**) and back (**unboxing**), so you can write `nums.add(5)` and `int x = nums.get(0);` with `ArrayList<Integer>`.

| Property | Array | `ArrayList` |
| :--- | :--- | :--- |
| Size | Fixed at creation | Grows and shrinks automatically |
| Types | Primitives and objects | Objects only (`Integer` instead of `int`) |
| Length | `a.length` | `list.size()` |
| Read / write | `a[i]` / `a[i] = x` | `list.get(i)` / `list.set(i, x)` |
| Printing | `Arrays.toString(a)` | `System.out.println(list)` |

```java
// Program, file Main.java
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        ArrayList<String> tasks = new ArrayList<>();
        tasks.add("Buy milk");
        tasks.add("Do homework");
        tasks.add(1, "Call a friend"); // insert at index 1

        System.out.println("Total tasks: " + tasks.size());
        System.out.println("First: " + tasks.get(0));
        System.out.println("List: " + tasks);
        System.out.println("Has homework? " + tasks.contains("Do homework"));
    }
}
```

```output
Total tasks: 3
First: Buy milk
List: [Buy milk, Call a friend, Do homework]
Has homework? true
```

## Lesson 7.2. Core `ArrayList` Operations and the `remove` Trap

**How `ArrayList` works under the hood:** internally it holds a regular array. When that array fills up, `ArrayList` automatically creates a larger one and copies the elements over. When you remove an element from the middle (say, at index `1`), every element to the right **shifts left** by one position so there is no gap.

Because of that, `ArrayList<Integer>` has a famous `remove` trap:
- `nums.remove(1)` — removes the element **at index 1**.
- `nums.remove(Integer.valueOf(5))` — removes **the number 5 itself** (its first occurrence).

```java
// Program, file Main.java
import java.util.ArrayList;
import java.util.Collections;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> nums = new ArrayList<>();
        nums.add(30);
        nums.add(10);
        nums.add(20);
        nums.set(0, 5);
        Collections.sort(nums); // [5, 10, 20]
        System.out.println(nums);

        nums.remove(1);                  // by INDEX 1 (number 10)
        nums.remove(Integer.valueOf(5)); // by VALUE (number 5)
        System.out.println(nums);
    }
}
```

```output
[5, 10, 20]
[20]
```

Tracing the removals: in `[5, 10, 20]`, index `1` holds `10`. After `nums.remove(1)`, the list becomes `[5, 20]` (`20` shifted to index `1`). Then `nums.remove(Integer.valueOf(5))` finds and removes `5`, leaving `[20]`.

## Lesson 7.3. Generics: What the Angle Brackets Mean

**Why this matters:** if a list accepted any kind of data, you could accidentally drop `"hello"` into a list of prices, and the program wouldn't crash until runtime.

Syntax like `ArrayList<String>` is called a **generic type**. The angle brackets tell the compiler what kind of values the collection holds so that type mismatches are caught before the program runs:

```error
Main.java:6: error: incompatible types: int cannot be converted to String
        names.add(5);
                  ^
```

On the right-hand side you only need empty brackets `new ArrayList<>()`—the compiler infers the type from the left side (the *diamond operator*).

## Lesson 7.4. `HashSet`: A Set Without Duplicates

**Why this matters:** use `HashSet` whenever you need to quickly check "have we seen this word before?" or strip duplicates from a list (unique tags, email addresses, or cities).

`HashSet` stores only unique elements (a duplicate `add(...)` returns `false` and is ignored). It has no indices (`get(0)` does not exist), and iteration order is not guaranteed—in exchange, `contains(...)` runs almost instantly even on a million items. A handy trick to remove duplicates from a list: `HashSet<Integer> unique = new HashSet<>(nums);`.

```java
// Program, file Main.java
import java.util.HashSet;

public class Main {
    public static void main(String[] args) {
        HashSet<String> cities = new HashSet<>();
        System.out.println(cities.add("London")); // true
        System.out.println(cities.add("Berlin")); // true
        System.out.println(cities.add("London")); // false — duplicate!

        System.out.println("Unique cities: " + cities.size());
        System.out.println("Has Berlin? " + cities.contains("Berlin"));
    }
}
```

```output
true
true
false
Unique cities: 2
Has Berlin? true
```

## Lesson 7.5. `HashMap`: Key-Value Pairs

**Why this matters:** `HashMap` stores associations between two things—"name → phone", "product → price", "word → count". Instead of scanning an entire list, `HashMap` finds a value by its key in a single step.

```java
// Program, file Main.java
import java.util.HashMap;

public class Main {
    public static void main(String[] args) {
        HashMap<String, Integer> ages = new HashMap<>();
        ages.put("Anna", 21);
        ages.put("Boris", 25);
        ages.put("Anna", 22); // overwrites the value for "Anna"

        System.out.println(ages.get("Anna"));               // 22
        System.out.println(ages.get("Clara"));              // null!
        System.out.println(ages.getOrDefault("Clara", 0));  // 0

        for (String key : ages.keySet()) {
            System.out.println(key + " -> " + ages.get(key));
        }
    }
}
```

```output
22
null
0
Anna -> 22
Boris -> 25
```

Keys in a `HashMap` are always **unique**: calling `put("Anna", 22)` again updates the existing entry instead of creating a second one.

> **Heads up.** The `null` from `get` trap: if you write `int age = ages.get("Clara");`, a missing key returns `null`, and unboxing `null` into `int` crashes the program with `NullPointerException`. Always use `getOrDefault(...)` or check `containsKey(...)`.

## Lesson 7.6. Iteration, Safe Removal, and Collection Mistakes

Removing elements from an `ArrayList` inside a `for-each` loop is forbidden—the loop tracks the list structure and immediately throws `ConcurrentModificationException` if you modify it.

And if you remove elements in a regular `for` loop **from left to right** (`i++`), removing at index `i` shifts the next element into position `i`, causing the loop to skip it! The safe approach is to loop over indices **from the end**: `for (int i = nums.size() - 1; i >= 0; i--)`.

```java
// Program, file Main.java
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) {
        ArrayList<Integer> nums = new ArrayList<>();
        nums.add(5);
        nums.add(-2);
        nums.add(-7);
        nums.add(10);

        for (int i = nums.size() - 1; i >= 0; i--) {
            if (nums.get(i) < 0) {
                nums.remove(i);
            }
        }
        System.out.println(nums);
    }
}
```

```output
[5, 10]
```

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `ArrayList<int> nums;` | Primitive inside angle brackets | `ArrayList<Integer>` |
| `list[0]` / `list.length` | Array syntax | `list.get(0)` / `list.size()` |
| `nums.remove(1)` for value `1` | Removes at index `1` | `nums.remove(Integer.valueOf(1))` |
| Removing inside `for-each` | `ConcurrentModificationException` | Iterate indices from the end |
| `int x = map.get("missing");` | `NullPointerException` when unboxing `null` | `getOrDefault` or `containsKey` |

### Mini-Practice (Stage 7)

1. In an `ArrayList<Integer>` with `{10, 20, 30, 40}`, remove `20` by value and the element at index `0`.
2. Count the number of unique letters in `"banana"` using `HashSet<Character>` (answer: `3`).

### Task 037. List of Names (`ArrayList`)

- **What you'll need:** Lessons 7.1, 7.2.
- **Assignment:** the program reads `n`, then `n` names (`next()`), prints the count, the names in reverse order separated by spaces, and `Has Anna: true/false`.
- *Hints: see Appendix A, Task 037.*

### Task 038. List Statistics

- **What you'll need:** `while`, `ArrayList<Integer>`, reverse removal.
- **Assignment:** the program reads integers until `0` (zero is not added), prints the count, sum, maximum, and the list **without negative numbers**.
- *Hints: see Appendix A, Task 038.*

### Task 039. Unique Words (`HashSet`)

- **What you'll need:** `split(" ")`, `HashSet<String>`, `ArrayList<String>`.
- **Assignment:** the program reads a line of space-separated words (e.g., `to be or not to be`) and prints `Unique: 4` and the words themselves **in order of first appearance**.
- *Hints: see Appendix A, Task 039.*

### Task 040. Word Frequency (`HashMap`)

- **What you'll need:** `HashMap<String, Integer>`, `getOrDefault`.
- **Assignment:** the program reads a line of space-separated words and prints the frequency of each word in order of first appearance.
- *Hints: see Appendix A, Task 040.*

### Task 041. Phone Book

- **What you'll need:** `switch`, infinite loop with `break`, `HashMap<String, String>`.
- **Assignment:** the program reads commands: `add name number` (prints `Added`), `find name` (prints the number or `Not found`), and `exit`.
- *Hints: see Appendix A, Task 041.*

### Task 042. Capstone Project "Expense Tracker" (Step 4)

- **What you'll need:** `ArrayList<Double>`, `HashMap<String, Double>`, `Scanner`, `Locale.US`.
- **Assignment:** replace the array with collections. In a loop, the user enters a category (`nextLine()`) and an amount (until the category `"stop"`). Amounts are stored in `ArrayList<Double>`, and category totals in `HashMap<String, Double>`. At the end, print the grand total and a breakdown by category.
- *Hints: see Appendix A, Task 042.*

### Check Yourself (Stage 7)

- Why can't you remove the number `1` from `ArrayList<Integer>` by calling `remove(1)`?
- Which collection should you choose if you need to: 1) remove duplicates; 2) look up a price by product name; 3) preserve insertion order?
- Why does removing elements inside `for-each` throw an error?
- *Answer keys: see Appendix F, Stage 7 (these are answers — go here only to check if you answered correctly).*
