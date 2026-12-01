<!-- pagebreak -->

# Appendix A. Tasks and Hints

> **Heads up.** Below are hints for the main course tasks (`Task 001`–`Task 063`). Try solving each problem on your own for at least 10–15 minutes first. Open Hint 1 only if you don't know where to start.

## Stage 0–1 (Tasks 001–005)
- **Task 001 (Environment Check):**
  - *Hint 1:* Open a terminal (`cmd` on Windows), not the code editor window in your IDE.
  - *Hint 2:* If `java -version` works but `javac -version` does not, only a JRE is installed or `PATH` is not configured.
- **Task 002 (First Program with Your Own Text):**
  - *Hint 1:* Take the `Main.java` template from Lesson 0.4 and repeat the `System.out.println(...)` line three times.
  - *Hint 2:* Change only the text inside the double quotes.
- **Task 003 (Console Business Card):**
  - *Hint 1:* Five lines of output means five separate `System.out.println(...)` statements.
  - *Hint 2:* Put both the label and value inside the same quotes: `"Name: Ivan"`.
- **Task 004 (Find and Fix 4 Errors):**
  - *Hint 1:* Fix the errors one by one from top to bottom, recompiling each time.
  - *Hint 2:* Missing `;`, lowercase `system`, unclosed `"` quote, and missing closing `}` for the class.
- **Task 005 (Frame with Exact Alignment):**
  - *Hint 1:* Three lines of the frame mean three `println` calls.
  - *Hint 2:* There are exactly 14 hyphens `-` between the `+` signs on the top and bottom lines.

## Stage 2 (Tasks 006–013)
- **Task 006 (Profile in Variables):**
  - *Hint 1:* Declare `String name`, `int age`, `double height`, `boolean isStudent`.
  - *Hint 2:* Concatenate each label with its variable using `+`.
- **Task 007 (Area and Perimeter):**
  - *Hint 1:* Rectangle area is `w * h`, perimeter is `2 * (w + h)`.
  - *Hint 2:* Circle area is `Math.PI * r * r`, circumference is `2 * Math.PI * r`.
- **Task 008 (Seconds to Hours, Minutes, and Seconds):**
  - *Hint 1:* Whole hours: `totalSeconds / 3600`.
  - *Hint 2:* Remainder `int rem = totalSeconds % 3600;`, minutes `rem / 60`, seconds `rem % 60`.
- **Task 009 (Temperature):**
  - *Hint 1:* Call `sc.useLocale(Locale.US)` before `sc.nextDouble()`.
  - *Hint 2:* `double f = c * 9.0 / 5 + 32;` and `System.out.printf(Locale.US, "Fahrenheit: %.1f%n", f);`.
- **Task 010 (Tip Calculator):**
  - *Hint 1:* `double tip = bill * percent / 100.0;`.
  - *Hint 2:* Print `tip` and `bill + tip` using `printf(Locale.US, ..., "%.2f")`.
- **Task 011 (Name Analysis):**
  - *Hint 1:* Read the line with `sc.nextLine()`.
  - *Hint 2:* Length `length()`, first letter `charAt(0)`, last letter `charAt(length() - 1)`, uppercase `toUpperCase()`.
- **Task 012 (Number Checks):**
  - *Hint 1:* Range check: `n >= 1 && n <= 100`.
  - *Hint 2:* Even check: `n % 2 == 0`; divisible by 3 or 5: `n % 3 == 0 || n % 5 == 0`.
- **Task 013 (Find the Logic Error):**
  - *Hint 1:* Division `/` runs before addition `+`.
  - *Hint 2:* Change it to `(a + b + c) / 3.0`.

## Stage 3 (Tasks 014–018)
- **Task 014 (Even or Odd):**
  - *Hint 1:* Check `n % 2 == 0`, not `== 1` (for `-3`, the remainder is `-1`).
  - *Hint 2:* If `n % 2 == 0` → `Even`, otherwise `Odd`.
- **Task 015 (Grade by Score):**
  - *Hint 1:* First check `score < 0 || score > 100` → `Invalid score`.
  - *Hint 2:* Then from top to bottom: `>= 90`, `>= 75`, `>= 60`, `else`.
- **Task 016 (Leap Year):**
  - *Hint 1:* Check the remainder using `%`.
  - *Hint 2:* `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.
- **Task 017 (Calculator with `switch`):**
  - *Hint 1:* Read the operator into `String op = sc.next();`.
  - *Hint 2:* In the `"/"` branch, check `if (b == 0)` before dividing.
- **Task 018 (Expense Tracker, Step 1):**
  - *Hint 1:* After `nextDouble()` for the limit, call an extra `sc.nextLine()` before reading the purchase name.
  - *Hint 2:* Compare `cost < limit`, `cost == limit`, and `else` (overspend `cost - limit`).

## Stage 4 (Tasks 019–024)
- **Task 019 (Multiplication Table):**
  - *Hint 1:* Loop `for (int i = 1; i <= 10; i++)`.
  - *Hint 2:* `n + " x " + i + " = " + (n * i)`.
- **Task 020 (FizzBuzz):**
  - *Hint 1:* Inside `for (int i = 1; i <= 15; i++)`, use `if / else if`.
  - *Hint 2:* Put the `i % 3 == 0 && i % 5 == 0` check first!
- **Task 021 (Sum and Count of Digits):**
  - *Hint 1:* Last digit is `n % 10`, strip it with `n /= 10`.
  - *Hint 2:* Use `do { ... } while (n > 0);` so `0` is counted properly.
- **Task 022 (Prime Number Check):**
  - *Hint 1:* If `n < 2`, immediately print `Not prime`.
  - *Hint 2:* `boolean isPrime = true;`, loop from `2` to `n - 1`: if divisible, `isPrime = false; break;`.
- **Task 023 (Guess the Number):**
  - *Hint 1:* Before the loop: `int target = new Random().nextInt(100) + 1;`.
  - *Hint 2:* Inside `while (true)`, increment your attempt counter (e.g., `attempts++`), compare the guess, and exit with `break`.
- **Task 024 (Expense Tracker, Step 2):**
  - *Hint 1:* Before the loop: `double total = 0; int count = 0;`.
  - *Hint 2:* On `0` → `break`, on `< 0` → print warning and `continue`. Check `count > 0` before dividing.

## Stage 5 (Tasks 025–030)
- **Task 025 (Array Statistics):**
  - *Hint 1:* Initial `min = a[0]`, `max = a[0]`.
  - *Hint 2:* Print the average with `printf(Locale.US, "Average: %.2f%n", (double) sum / n)`.
- **Task 026 (Reverse an Array in Place):**
  - *Hint 1:* Loop up to the middle: `for (int i = 0; i < a.length / 2; i++)`.
  - *Hint 2:* Swap `a[i]` and `a[a.length - 1 - i]` using `int temp = a[i];`.
- **Task 027 (Count and Find Index):**
  - *Hint 1:* `int firstIndex = -1;`.
  - *Hint 2:* Record the index only when `firstIndex == -1`.
- **Task 028 (Words in a String):**
  - *Hint 1:* `String[] words = line.split(" ");`.
  - *Hint 2:* `String longest = words[0];`, update when `words[i].length() > longest.length()`.
- **Task 029 (Grade Table):**
  - *Hint 1:* Outer loop over rows, inner loop over columns; reset the sum at the start of each row.
  - *Hint 2:* Compare each student's average against `bestAvg`.
- **Task 030 (Bubble Sort):**
  - *Hint 1:* In the inner loop, compare `a[j] > a[j + 1]` and swap using a temporary variable (e.g., `temp`).
  - *Hint 2:* Make sure `j + 1` stays in bounds (`j < a.length - 1`).

## Stage 6 (Tasks 031–036)
- **Task 031 (Helper Methods):**
  - *Hint 1:* Declare the methods inside the class next to `main` with `static`.
  - *Hint 2:* In `abs(int n)`: `return (n < 0) ? -n : n;`.
- **Task 032 (Power and Factorial):**
  - *Hint 1:* Start with `long res = 1;` and multiply in a loop.
  - *Hint 2:* When `exp == 0` or `n == 0`, the loop doesn't run and `1` is returned.
- **Task 033 (Overloading `average`):**
  - *Hint 1:* Three signatures: `(int a, int b)`, `(int a, int b, int c)`, `(int[] arr)`.
  - *Hint 2:* Divide by `2.0`, `3.0`, and `(double) sum / arr.length`.
- **Task 034 (Methods and Arrays):**
  - *Hint 1:* `fill` modifies the passed array: `arr[i] = value;`.
  - *Hint 2:* `doubled` creates `int[] res = new int[arr.length];` and returns it.
- **Task 035 (Expense Tracker, Step 3):**
  - *Hint 1:* Pass `double[] expenses` as a parameter to each of the three methods.
  - *Hint 2:* Inside `printReport`, call `calculateTotal` and `findMaxExpense`.
- **Task 036 (Recursion):**
  - *Hint 1:* `sumTo`: `if (n <= 1) return n; return n + sumTo(n - 1);`.
  - *Hint 2:* `fib`: `if (n <= 2) return 1; return fib(n - 1) + fib(n - 2);`.

## Stage 7 (Tasks 037–042)
- **Task 037 (List of Names):**
  - *Hint 1:* Add with `list.add(sc.next())`, print backwards from `list.size() - 1` down to `0`.
  - *Hint 2:* Check for `"Anna"` with `list.contains("Anna")`.
- **Task 038 (List Statistics):**
  - *Hint 1:* Read in `while (true)` until `0`.
  - *Hint 2:* Remove negatives from the end: `for (int i = list.size() - 1; i >= 0; i--) if (list.get(i) < 0) list.remove(i);`.
- **Task 039 (Unique Words):**
  - *Hint 1:* `HashSet<String>` counts the unique words.
  - *Hint 2:* To preserve order, add the word to an `ArrayList` only when `seen.add(word)` returns `true`.
- **Task 040 (Word Frequency):**
  - *Hint 1:* `counts.put(w, counts.getOrDefault(w, 0) + 1);`.
  - *Hint 2:* Loop over the original word array, printing each word only on its first appearance (tracked in a `HashSet`).
- **Task 041 (Phone Book):**
  - *Hint 1:* A `while (true)` loop with `switch` on the first command token (`sc.next()`).
  - *Hint 2:* In `find`, use `book.getOrDefault(name, "Not found")`.
- **Task 042 (Expense Tracker, Step 4):**
  - *Hint 1:* After `nextDouble()` for the amount, don't forget `sc.nextLine()` before reading the next category.
  - *Hint 2:* `byCat.put(cat, byCat.getOrDefault(cat, 0.0) + amount);`.

## Stage 8–9 (Tasks 043–049)
- **Task 043 (Safe Division):**
  - *Hint 1:* Put both `Integer.parseInt` calls and the division inside a single `try`.
  - *Hint 2:* Add two `catch` blocks (`NumberFormatException`, `ArithmeticException`) and `finally` for `Done`.
- **Task 044 (Number in Range):**
  - *Hint 1:* Read a line via `sc.nextLine().strip()` inside `while (true)`.
  - *Hint 2:* After `parseInt`, check `val >= min && val <= max`—only then `return val;`.
- **Task 045 (Argument Validation `safeSqrt`):**
  - *Hint 1:* In `safeSqrt`: `if (x < 0) throw new IllegalArgumentException("Negative number");`.
  - *Hint 2:* In `main`, wrap the call in `try-catch (IllegalArgumentException e)` and `finally`.
- **Task 046 (Statistics from a File):**
  - *Hint 1:* `List<String> lines = Files.readAllLines(Path.of("data.txt"), StandardCharsets.UTF_8);`.
  - *Hint 2:* Initialize `min` and `max` from the first line of the file.
- **Task 047 (Saving a Word List):**
  - *Hint 1:* Collect the words into an `ArrayList<String>`.
  - *Hint 2:* Write them with `Files.write(Path.of("words.txt"), words, StandardCharsets.UTF_8)`.
- **Task 048 (Log Journal):**
  - *Hint 1:* If `Files.exists(path)`, read the current line count to determine the next number.
  - *Hint 2:* Append with `Files.writeString(..., CREATE, APPEND)`.
- **Task 049 (Expense Tracker, Step 5):**
  - *Hint 1:* If the file exists, split each line with `line.split(";")`.
  - *Hint 2:* Append new expenses in the format `cat + ";" + amount + "\n"`.

## Stage 10–12 (Tasks 050–063)
- **Task 050 (Rectangle):**
  - *Hint 1:* Store `width` and `height` in fields using `this`.
  - *Hint 2:* `isSquare()` returns `width == height`.
- **Task 051 (Students with Unique IDs):**
  - *Hint 1:* `private static int count = 0;` and `private final int id;`.
  - *Hint 2:* In the constructor: `count++; this.id = count;`.
- **Task 052 (Bank Account):**
  - *Hint 1:* In `deposit`, check `amount > 0`; in `withdraw`, check `amount > 0 && amount <= balance`.
  - *Hint 2:* On success, update `balance` and return `true`; otherwise `return false;`.
- **Task 053 (Products in a List):**
  - *Hint 1:* On each input line, create `new Product(name, price, qty)` and add it to the `ArrayList`.
  - *Hint 2:* Total cost: sum of `p.getPrice() * p.getQuantity()`.
- **Task 054 (Points on a Plane):**
  - *Hint 1:* `double dx = this.x - other.x; double dy = this.y - other.y;`.
  - *Hint 2:* Return `Math.sqrt(dx * dx + dy * dy)`.
- **Task 055 (Expense Tracker, Step 6):**
  - *Hint 1:* Store an `ArrayList<Expense>` inside `BudgetTracker`.
  - *Hint 2:* In `printByCategory(Category c)`, compare `e.getCategory() == c`.
- **Task 056 (Shapes `Shape`):**
  - *Hint 1:* Implement `print()` in `Shape` using `this`, `area()`, and `perimeter()`.
  - *Hint 2:* In `Rectangle` and `Circle`, override `toString()`, `area()`, and `perimeter()`.
- **Task 057 (Zoo):**
  - *Hint 1:* `describe()` in `Animal` calls the abstract `sound()`.
  - *Hint 2:* To count dogs: `if (a instanceof Dog) dogs++;`.
- **Task 058 (Payment Methods):**
  - *Hint 1:* Both classes implement `public String name()` and `public double pay(double amount)`.
  - *Hint 2:* In `CardPayment`: `amount + amount * 2 / 100.0`.
- **Task 059 (Sorting Students):**
  - *Hint 1:* In `compareTo`: `int cmp = Integer.compare(this.age, other.age);`.
  - *Hint 2:* If `cmp != 0`, return `cmp`; otherwise `return this.name.compareTo(other.name);`.
- **Task 060 (Custom Exceptions):**
  - *Hint 1:* `class InvalidAgeException extends Exception { InvalidAgeException(String msg) { super(msg); } }`.
  - *Hint 2:* In `Person(...) throws InvalidAgeException`, check `< 0 || > 150`.
- **Task 061 (Project Repository):**
  - *Hint 1:* Check `git config --global --list`.
  - *Hint 2:* `git init` → `git add .` → `git commit -m "..."` → `git log --oneline`.
- **Task 062 (Edits, `diff`, and Rollback):**
  - *Hint 1:* `git diff` shows unstaged changes; `git diff --staged` shows changes after `git add`.
  - *Hint 2:* Roll back to the last commit: `git restore Main.java`.
- **Task 063 (Clean Status with `.gitignore`):**
  - *Hint 1:* Put `*.class`, `out/`, `.idea/` in `.gitignore`.
  - *Hint 2:* Don't forget to run `git add .gitignore` and `git commit`.

<!-- pagebreak -->

# Appendix B. Skills Map ("What I Know and Can Do")

| Stage | Concrete skills after completion |
| :--- | :--- |
| **Stage 0** | Understands the roles of JDK, JRE, and JVM; can install JDK 17 and run a project in an IDE and terminal. |
| **Stage 1** | Understands class and `main` structure; distinguishes expressions from statements; reads compilation errors. |
| **Stage 2** | Uses the 8 primitives, `String`, `int`/`double` division, type casting, `Scanner`, `printf` with `Locale.US`, and debugging. |
| **Stage 3** | Builds ranges with `&&`/`||`, compares strings with `.equals()`, uses `switch` (Java 17). |
| **Stage 4** | Chooses between `for`, `while`, and `do-while`; uses counters, accumulators, `break`, `continue`, and `Random`. |
| **Stage 5** | Works with 1D and 2D arrays, avoids `ArrayIndexOutOfBoundsException`, uses `Arrays.copyOf`. |
| **Stage 6** | Extracts code into methods, understands `pass-by-value`, overloading, the call stack, and basic recursion. |
| **Stage 7** | Understands wrappers (`Integer`), autoboxing, `ArrayList`, `HashSet`, `HashMap`, and safe element removal. |
| **Stage 8** | Distinguishes compilation, runtime, and logic errors; reads `stack trace` and writes `try-catch-finally`, `throw`/`throws`. |
| **Stage 9** | Uses relative paths, `Path` and `Files` in Java 17, and `try-with-resources`. |
| **Stage 10** | Creates encapsulated classes (`private`, constructors, getters/setters), `static`, `final`, and `enum`. |
| **Stage 11** | Applies inheritance, `@Override`, polymorphism, abstract classes, interfaces, composition, and custom exceptions. |
| **Stage 12** | Tracks project history in Git (`init`, `status`, `add`, `commit`, `diff`, `log`, `restore`, `.gitignore`). |

<!-- pagebreak -->

# Appendix C. Java 17 Keyword Dictionary

Important: `String`, `System`, `out`, `println`, `Scanner`, `Math`, `Integer`, and `ArrayList` are **not** keywords—they are class and method names from the standard library.

| Category | Keywords |
| :--- | :--- |
| **Data types** | `boolean`, `byte`, `short`, `int`, `long`, `float`, `double`, `char`, `void` |
| **Control flow** | `if`, `else`, `switch`, `case`, `default`, `while`, `do`, `for`, `break`, `continue`, `return` |
| **Classes and OOP** | `class`, `interface`, `enum`, `extends`, `implements`, `new`, `this`, `super`, `abstract`, `instanceof` |
| **Modifiers** | `public`, `private`, `protected`, `static`, `final` |
| **Exceptions and packages** | `try`, `catch`, `finally`, `throw`, `throws`, `package`, `import` |
| **Other reserved** | `assert`, `const` (unused), `goto` (unused), `native`, `strictfp`, `synchronized`, `transient`, `volatile`, `_` |
| **Contextual (Java 17)** | `var`, `yield`, `record`, `sealed`, `non-sealed`, `permits`, `module`, `open`, `requires`, `exports` |
| **Literals (not keywords)** | `true`, `false`, `null` (fixed values, also forbidden as variable names) |

<!-- pagebreak -->

# Appendix D. Real-Life Analogies

| Java concept | Real-life analogy | Important limitation of the analogy |
| :--- | :--- | :--- |
| **Program and algorithm** | Cooking recipe | A chef can guess when instructions are vague, whereas a computer stops with an error. |
| **Variable** | Labeled box holding one value | In Java, the "box" has a strict type, and for reference types it holds the object's address, not the object itself. |
| **Array** | Row of numbered lockers | Length is fixed once and cannot change; numbering starts at `0`. |
| **Method** | Recipe or button with parameters | Primitive arguments inside a method are copies, and there may be no return value (`void`). |
| **Class and object** | House blueprint and a built house | A class can have `static` members shared across all objects at once. |
| **Encapsulation** | ATM: buttons instead of direct access to the vault | Safety checks don't happen automatically—the programmer writes them in setters and methods. |
| **Interface** | Standard wall outlet | An interface does not store instance fields; it only defines a list of methods. |
| **Git commit** | Save point in a video game | In Git, you can have as many saves as you want, and each stores a full snapshot of selected files. |

<!-- pagebreak -->

# Appendix E. Reference Solutions to Tasks

> **Tip.** Check these solutions only after making your own attempt. Many solutions below show the main `main` method or key class (don't forget the required `import` statements when copying into your `Main.java`).

## Stages 0–2 (Tasks 001–013)

**Task 001–002:**
```terminal
java -version
javac -version
```
```java
public class Main {
    public static void main(String[] args) {
        System.out.println("Ivan");
        System.out.println("Java for beginners");
        System.out.println("My first program works");
    }
}
```

**Task 003–005:**
```java
// 003: five println calls; 004: fix ;, System, " and }; 005:
System.out.println("+--------------+");
System.out.println("| Hello, Java! |");
System.out.println("+--------------+");
```

**Task 006:**
```java
String name = "Ivan";
int age = 20;
double height = 1.78;
boolean isStudent = true;
System.out.println("Name: " + name + "\nAge: " + age);
System.out.println("Height: " + height + "\nStudent: " + isStudent);
```

**Task 007:**
```java
int w = 7, h = 4;
double r = 3.0;
System.out.println("Rect area: " + (w * h) + ", perim: " + (2 * (w + h)));
System.out.printf(Locale.US, "Circle: %.2f, %.2f%n",
        Math.PI * r * r, 2 * Math.PI * r);
```

**Task 008:**
```java
int total = 3725;
int hours = total / 3600;
int rem = total % 3600;
System.out.println(hours + " h " + (rem / 60) + " min " + (rem % 60) + " s");
```

**Task 009–010:**
```java
Scanner sc = new Scanner(System.in);
sc.useLocale(Locale.US);
// 009:
double c = sc.nextDouble();
System.out.printf(Locale.US, "Fahrenheit: %.1f%n", c * 9.0 / 5 + 32);
// 010:
double bill = sc.nextDouble();
int pct = sc.nextInt();
double tip = bill * pct / 100.0;
System.out.printf(Locale.US, "Tip: %.2f%nTotal: %.2f%n", tip, bill + tip);
```

**Task 011–013:**
```java
// 011:
String s = sc.nextLine();
System.out.println(s.length());
System.out.println(s.charAt(0));
System.out.println(s.charAt(s.length() - 1));
System.out.println(s.toUpperCase());
// 012:
int n = sc.nextInt();
System.out.println(n >= 1 && n <= 100);
System.out.println(n % 2 == 0);
System.out.println(n % 3 == 0 || n % 5 == 0);
// 013:
double average = (a + b + c) / 3.0;
```

## Stages 3–4 (Tasks 014–024)

**Task 014–016:**
```java
// 014:
System.out.println(n % 2 == 0 ? "Even" : "Odd");
// 015:
if (score < 0 || score > 100) System.out.println("Invalid score");
else if (score >= 90) System.out.println("Grade: 5");
else if (score >= 75) System.out.println("Grade: 4");
else if (score >= 60) System.out.println("Grade: 3");
else System.out.println("Grade: 2");
// 016:
boolean leap = (y % 4 == 0 && y % 100 != 0) || (y % 400 == 0);
System.out.println(leap ? "Leap year" : "Not a leap year");
```

**Task 017–018:**
```java
// 017 (calculator):
switch (op) {
    case "+" -> System.out.println(a + b);
    case "-" -> System.out.println(a - b);
    case "*" -> System.out.println(a * b);
    case "/" -> System.out.println(b == 0 ? "Division by zero" : a / b);
    default -> System.out.println("Unknown operation");
}
// 018 (Tracker Step 1):
double limit = sc.nextDouble();
sc.nextLine();
String item = sc.nextLine();
double cost = sc.nextDouble();
if (cost < limit) System.out.println(item + ": OK, left " + (limit - cost));
else if (cost == limit) System.out.println(item + ": exact limit");
else System.out.println(item + ": over by " + (cost - limit));
```

**Task 019–021:**
```java
// 019:
for (int i = 1; i <= 10; i++) System.out.println(n + " x " + i + " = " + (n * i));
// 020:
for (int i = 1; i <= 15; i++) {
    if (i % 15 == 0) System.out.println("FizzBuzz");
    else if (i % 3 == 0) System.out.println("Fizz");
    else if (i % 5 == 0) System.out.println("Buzz");
    else System.out.println(i);
}
// 021:
int sum = 0, cnt = 0;
do { sum += n % 10; n /= 10; cnt++; } while (n > 0);
System.out.println("Sum: " + sum + ", Digits: " + cnt);
```

**Task 022–024:**
```java
// 022:
boolean prime = n >= 2;
for (int d = 2; d < n && prime; d++) {
    if (n % d == 0) prime = false;
}
System.out.println(prime ? "Prime" : "Not prime");
// 023:
int target = new Random().nextInt(100) + 1, attempts = 0;
while (true) {
    int g = sc.nextInt();
    attempts++;
    if (g == target) { System.out.println("Correct! Attempts: " + attempts); break; }
    System.out.println(g < target ? "Higher" : "Lower");
}
// 024 (Tracker Step 2):
double total = 0; int count = 0;
while (true) {
    double x = sc.nextDouble();
    if (x == 0) break;
    if (x < 0) { System.out.println("Ignored"); continue; }
    total += x; count++;
}
System.out.println(count > 0 ? total + " / " + (total / count) : "No data");
```

## Stages 5–7 (Tasks 025–042)

**Task 025–027:**
```java
// 025:
int min = a[0], max = a[0], sum = 0;
for (int x : a) {
    if (x < min) min = x;
    if (x > max) max = x;
    sum += x;
}
System.out.printf(Locale.US, "Min:%d Max:%d Sum:%d Avg:%.2f%n",
        min, max, sum, (double) sum / a.length);
// 026 (reverse):
for (int i = 0; i < a.length / 2; i++) {
    int tmp = a[i];
    a[i] = a[a.length - 1 - i];
    a[a.length - 1 - i] = tmp;
}
// 027:
int cnt = 0, first = -1;
for (int i = 0; i < a.length; i++) {
    if (a[i] == x) { cnt++; if (first == -1) first = i; }
}
```

**Task 028–030:**
```java
// 028:
String[] words = line.split(" ");
String longest = words[0];
for (String w : words) if (w.length() > longest.length()) longest = w;
System.out.println(words.length + " | " + longest);
// 029 (2D):
int bestIdx = 0; double bestAvg = -1;
for (int i = 0; i < marks.length; i++) {
    int s = 0;
    for (int m : marks[i]) s += m;
    double avg = (double) s / marks[i].length;
    System.out.printf(Locale.US, "Student %d: %.2f%n", i + 1, avg);
    if (avg > bestAvg) { bestAvg = avg; bestIdx = i + 1; }
}
System.out.println("Best: Student " + bestIdx);
// 030 (bubble sort):
for (int i = 0; i < a.length - 1; i++) {
    for (int j = 0; j < a.length - 1 - i; j++) {
        if (a[j] > a[j + 1]) {
            int tmp = a[j]; a[j] = a[j + 1]; a[j + 1] = tmp;
        }
    }
}
```

**Task 031–036 (Methods):**
```java
static boolean isEven(int n) { return n % 2 == 0; }
static int max(int a, int b) { return a > b ? a : b; }
static int abs(int n) { return n < 0 ? -n : n; }
static long power(int b, int e) {
    long r = 1; for (int i = 0; i < e; i++) r *= b; return r;
}
static long factorial(int n) {
    long r = 1; for (int i = 2; i <= n; i++) r *= i; return r;
}
static double average(int a, int b) { return (a + b) / 2.0; }
static double average(int a, int b, int c) { return (a + b + c) / 3.0; }
static double average(int[] a) {
    int s = 0; for (int x : a) s += x; return (double) s / a.length;
}
static int sum(int[] a) { int s = 0; for (int x : a) s += x; return s; }
static void fill(int[] a, int v) { for (int i = 0; i < a.length; i++) a[i] = v; }
static int[] doubled(int[] a) {
    int[] r = new int[a.length];
    for (int i = 0; i < a.length; i++) r[i] = a[i] * 2;
    return r;
}
static int sumTo(int n) { return n <= 1 ? n : n + sumTo(n - 1); }
static int fib(int n) { return n <= 2 ? 1 : fib(n - 1) + fib(n - 2); }
```

**Task 037–042 (Collections):**
```java
// 037–038:
for (int i = list.size() - 1; i >= 0; i--) {
    if (list.get(i) < 0) list.remove(i);
}
// 039:
HashSet<String> seen = new HashSet<>();
ArrayList<String> order = new ArrayList<>();
for (String w : words) if (seen.add(w)) order.add(w);
System.out.println("Unique: " + seen.size() + " -> " + order);
// 040–042:
HashMap<String, Double> byCat = new HashMap<>();
while (true) {
    String cat = sc.nextLine();
    if (cat.equals("stop")) break;
    double amt = Double.parseDouble(sc.nextLine());
    byCat.put(cat, byCat.getOrDefault(cat, 0.0) + amt);
}
```

## Stages 8–12 (Tasks 043–063)

**Task 043–045 (Exceptions):**
```java
// 043:
try {
    int a = Integer.parseInt(sc.next()), b = Integer.parseInt(sc.next());
    System.out.println("Result: " + (a / b));
} catch (NumberFormatException e) { System.out.println("Not integers"); }
  catch (ArithmeticException e) { System.out.println("Cannot divide by zero"); }
  finally { System.out.println("Done"); }
// 045:
static double safeSqrt(double x) {
    if (x < 0) throw new IllegalArgumentException("Negative number");
    return Math.sqrt(x);
}
```

**Task 046–049 (Files):**
```java
// 046–048:
Path p = Path.of("journal.txt");
int num = Files.exists(p) ? Files.readAllLines(p, StandardCharsets.UTF_8).size() + 1 : 1;
Files.writeString(p, num + ": " + line + "\n", StandardCharsets.UTF_8,
        StandardOpenOption.CREATE, StandardOpenOption.APPEND);
// 049 (Tracker Step 5):
for (String s : Files.readAllLines(Path.of("expenses.txt"), StandardCharsets.UTF_8)) {
    String[] parts = s.split(";");
    byCat.put(parts[0], byCat.getOrDefault(parts[0], 0.0) + Double.parseDouble(parts[1]));
}
```

**Task 050–055 (OOP):**
```java
class Account {
    private final String owner;
    private double balance;
    Account(String owner) { this.owner = owner; }
    public boolean deposit(double a) {
        if (a <= 0) return false; balance += a; return true;
    }
    public boolean withdraw(double a) {
        if (a <= 0 || a > balance) return false; balance -= a; return true;
    }
    public double getBalance() { return balance; }
}
```

**Task 056–060 (Inheritance and Interfaces):**
```java
interface Payment { String name(); double pay(double amount); }
class CardPayment implements Payment {
    public String name() { return "Card"; }
    public double pay(double a) { return a * 1.02; }
}
class InvalidAgeException extends Exception {
    InvalidAgeException(String msg) { super(msg); }
}
```

**Task 061–063 (Git):**
```terminal
git init
git add .
git commit -m "Initial commit"
git diff
git restore Main.java
```

<!-- pagebreak -->

# Appendix F. Answer Keys for "Check Yourself"

- **Stage 0:** 1) `.java` is the program text written by a human, while `.class` is compiled bytecode for the JVM. 2) `javac` checks for errors and translates `.java` into `.class`, whereas the JVM only executes finished bytecode. 3) In Java 17, the classic syntax (`public class`, `main`) matches the vast majority of projects and textbooks.
- **Stage 1:** 1) `2 + 3` only evaluates to a value, whereas `System.out.println(2 + 3);` is a complete output statement. 2) Subsequent errors are often just side effects of the first one. 3) By Java rules, a `public` class must reside in a file with the exact same name so the compiler can locate it immediately.
- **Stage 2:** 1) In binary computer memory, `0.1` and `0.2` are stored approximately. 2) `(double) 7 / 2` gives `3.5`, whereas `(double) (7 / 2)` performs integer division first (`3`) and converts it to `3.0`. 3) Add an empty `sc.nextLine();` after `nextInt()` or read everything via `nextLine()`.
- **Stage 3:** 1) Execution will "fall through" into the next `case` below. 2) If `answer` is `null`, `"yes".equals(answer)` returns `false`, while `answer.equals("yes")` crashes with `NullPointerException`. 3) `a <= 1 || a >= 10`.
- **Stage 4:** 1) `for` when the number of steps is known in advance; `while` when the loop depends on a condition or input. 2) If all numbers are negative, `0` will be greater than all of them and the answer will be wrong. 3) `break` exits the loop completely; `continue` skips only the current iteration.
- **Stage 5:** 1) `a` is the whole array, `i` is the index (position), and `a[i]` is the value in that slot. 2) Only the reference is copied, so modifying through `b` also modifies `a`. 3) `ArrayIndexOutOfBoundsException` (the last valid index is always `a.length - 1`).
- **Stage 6:** 1) `doubleAll` modifies elements inside the shared object through its copied reference, whereas `replace` only reassigns the local copy of the reference. 2) No, the compiler distinguishes overloaded methods only by their parameters. 3) The stopping condition under which the function stops calling itself.
- **Stage 7:** 1) `remove(1)` removes the element at *index* `1`, not the number `1` (you need `Integer.valueOf(1)`). 2) 1 — `HashSet`; 2 — `HashMap`; 3 — `ArrayList`. 3) Modifying the list's size during iteration triggers `ConcurrentModificationException`.
- **Stage 8:** 1) `nextLine()` reads the entire line without leaving the Enter keystroke stuck in the stream. 2) The error disappears silently, making the bug impossible to find. 3) For *checked* exceptions such as `IOException` or `InterruptedException`.
- **Stage 9:** 1) Print `Path.of("data.txt").toAbsolutePath()`. 2) Windows Notepad automatically appends `.txt` to the filename unless you select "All Files." 3) To guarantee the stream or file closes automatically even if an error occurs.
- **Stage 10:** 1) To protect data from invalid values using validation in setters/methods. 2) A `static` field belongs to the class itself rather than an individual object. 3) `enum` protects against typos at compile time.
- **Stage 11:** 1) Overloading means different parameters in the same class; overriding (`@Override`) means replacing a parent method with the same parameters in a subclass. 2) To avoid `ClassCastException` if the object is actually a different type. 3) Declaring the variable with the `List` interface type makes it easy to swap `ArrayList` for another implementation later.
- **Stage 12:** 1) `git add` selects which files go into the next snapshot (`commit`). 2) They are regenerated on every compile and clutter history. 3) `git restore` permanently discards uncommitted edits in a file.

<!-- pagebreak -->

# Appendix G. Dictionary of Common Compiler and JVM Errors

| Message in English | Meaning | Where to look and how to fix |
| :--- | :--- | :--- |
| `';' expected` | A semicolon `;` was expected | Add `;` at the end of the line (or on the line above) |
| `unclosed string literal` | String quote `"` is not closed | Close the text with a double quote `"` |
| `reached end of file while parsing` | Code ended before a block was closed | Missing a closing curly brace `}` |
| `cannot find symbol` | Identifier not found (variable, method, class) | Check spelling, letter case, or `import` |
| `package system does not exist` | Package `system` not found | Capitalize `System` |
| `class Main is public, should be declared in a file named Main.java` | Filename does not match the `public` class | Rename the file or class so they match |
| `variable x might not have been initialized` | Variable `x` has no assigned value | Assign an initial value before reading it |
| `variable x is already defined` | Variable `x` was already declared | Remove the repeated type (`x = 2;` instead of `int x = 2;`) |
| `incompatible types: X cannot be converted to Y` | Incompatible data types | Check the variable type or cast `(int)` / `parseInt` |
| `possible lossy conversion from double to int` | Fractional part would be lost on assignment | Add an explicit cast `(int)` or change the type to `double` |
| `missing return statement` | Not all paths in the method return a value | Add `return` at the end or in every `if/else` branch |
| `non-static method X cannot be referenced from a static context` | Calling an instance method from `main` without an object | Add `static` to the method or create an object with `new` |
| `illegal start of expression` | Invalid start of an expression | Extra/missing brace, or a method written inside another method |
| `array required, but int found` | Using `[i]` on something that isn't an array | Verify the variable is actually an array like `int[]` |
| `ArithmeticException: / by zero` | Integer division by zero | Check divisor `!= 0` before dividing |
| `NullPointerException` | Calling a method or accessing a field on `null` | Initialize the object/string or check `!= null` |
| `ArrayIndexOutOfBoundsException` | Index is outside the array bounds | Valid indices run from `0` to `length - 1` |
| `StringIndexOutOfBoundsException` | Index is outside the string bounds | Check `charAt(i)` against `s.length()` |
| `NumberFormatException` | String cannot be parsed as a number | Extra letters or spaces in the string (`.strip()` and `try` help) |
| `InputMismatchException` | `Scanner` expected a number, got text | Enter a number or read via `nextLine()` + `try-catch` |
| `ConcurrentModificationException` | List is modified directly during `for-each` | Remove elements using a regular loop from the end |

<!-- pagebreak -->

# Appendix H. Knowledge Path: How Topics Come Together into a Single Picture

This map helps you see the overall logic of the course without tying it to individual lessons—how simple building blocks gradually form real programs:

| Step | What it naturally builds on | Where it unlocks new possibilities next |
| :--- | :--- | :--- |
| **Stage 1. Output and syntax** | Working with a `.java` file and terminal | Every report, menu, and result check across all stages |
| **Stage 2. Variables, strings, input** | Screen printing and reading errors | Storing data for conditionals, loops, and user interaction |
| **Stages 3–4. Conditionals and loops** | Variables, comparisons, keyboard input | Repeating menus, searching, filtering, and traversing any data |
| **Stages 5–7. Arrays, methods, collections** | Loops and local variables | Splitting logic into clean functions and storing lists and maps |
| **Stages 8–9. Exceptions and files** | Methods, strings, and collections | Protecting programs from bad input and saving data between runs |
| **Stages 10–11. OOP and architecture** | Methods, data types, and collections | Modeling real-world entities, modular code, and backend foundations |
| **Stage 12. Git** | Any finished project | Safe coding, edit history, and team collaboration |
