<!-- pagebreak -->

# Stage 11. Core Principles of OOP

Together with encapsulation from the previous stage, **inheritance**, **polymorphism**, and **abstraction** let you write extensible code without duplication.

## Lesson 11.1. Inheritance (`extends` and `super`)

**Why this matters:** suppose you have `Dog`, `Cat`, and `Bird` classes, and all three share a `name` field and a `sleep()` method. Copying that code into three classes is a maintenance trap—any fix has to be repeated three times. Inheritance moves shared code into one **parent class** `Animal`.

> **Analogy.** Inheritance is like a car platform: on one shared base (engine, wheels, steering), a factory builds both a sedan and a van, adding each model's own features. Limitation of the analogy: in Java, a class can have only **one** direct parent (`extends`).

A **subclass** (`extends`) inherits all accessible (`public`, `protected`) fields and methods from the parent and adds its own. Constructors are not inherited—the subclass calls the parent constructor on its first line using `super(...)`. `final class` forbids inheritance (that's how `String` is defined).

```java
// Program, file Main.java
class Animal {
    protected String name;

    Animal(String name) {
        this.name = name;
    }

    void sleep() {
        System.out.println(name + " is sleeping");
    }
}

class Dog extends Animal {
    Dog(String name) {
        super(name); // calls Animal(name)
    }

    void bark() {
        System.out.println(name + ": Woof!");
    }
}

public class Main {
    public static void main(String[] args) {
        Dog d = new Dog("Rex");
        d.sleep(); // inherited from Animal
        d.bark();  // Dog's own method
    }
}
```

```output
Rex is sleeping
Rex: Woof!
```

## Lesson 11.2. Overriding (`@Override`), `toString`, and `equals`

**Why this matters:** every class in Java automatically inherits from the root `Object` class. By default, `Object.toString()` prints a cryptic string like `Point@4e50df2e`, and `Object.equals()` compares references just like `==`. Overriding (`@Override`) lets you define clean, meaningful behavior.

```java
// Program, file Main.java
class Point {
    private final int x, y;
    Point(int x, int y) { this.x = x; this.y = y; }

    @Override
    public String toString() { return "(" + x + ", " + y + ")"; }

    @Override
    public boolean equals(Object o) {
        if (!(o instanceof Point)) return false;
        Point other = (Point) o;
        return x == other.x && y == other.y;
    }
}

public class Main {
    public static void main(String[] args) {
        Point a = new Point(1, 2), b = new Point(1, 2);
        System.out.println(a);            // (1, 2) — toString() was called
        System.out.println(a == b);       // false (different references)
        System.out.println(a.equals(b));  // true (equal coordinates)
    }
}
```

```output
(1, 2)
false
true
```

The `@Override` annotation tells the compiler to verify that you are actually overriding a parent method (protecting against typos in the method name).

## Lesson 11.3. Polymorphism and `instanceof`

**Why this matters:** polymorphism lets you write a single loop that handles dogs, cats, and birds (or card, cash, and bonus payments) without a giant `if-else` for each type.

**Polymorphism** ("many forms"): a variable or array of a parent type (`Animal[] zoo = {new Dog(), new Cat()};`) can hold any subclass objects. When calling `a.sound()`, Java chooses at runtime the method of the **actual object**. Remember the rule: the **variable's type** determines *which* methods are visible to the compiler, while the **actual object's type** determines *which* version runs.

```java
// Program, file Main.java
class Animal {
    void sound() { System.out.println("..."); }
}

class Dog extends Animal {
    @Override void sound() { System.out.println("Woof!"); }
}

class Cat extends Animal {
    @Override void sound() { System.out.println("Meow!"); }
}

public class Main {
    public static void main(String[] args) {
        Animal[] zoo = {new Dog(), new Cat()};
        for (Animal a : zoo) {
            a.sound(); // runs the actual object's version!
        }
    }
}
```

```output
Woof!
Meow!
```

When you need to check an object's real runtime type (for example, to call a `Dog`-only method), use `a instanceof Dog`.

## Lesson 11.4. Abstract Classes (`abstract`)

**Why this matters:** in reality there is no generic "just a shape" or "just an animal"—there are specific `Circle`, `Rectangle`, and `Dog` instances. An abstract class defines a shared blueprint while preventing anyone from instantiating the incomplete base directly.

An abstract class (`abstract class Shape`) cannot be instantiated with `new Shape()`. It can contain regular fields, constructors, regular methods, and **abstract methods** without a body (`abstract double area();`) that every subclass must implement.

```java
// Program, file Main.java
abstract class Shape {
    abstract double area();
}

class Circle extends Shape {
    private final double r;
    Circle(double r) { this.r = r; }

    @Override
    double area() { return Math.PI * r * r; }
}

public class Main {
    public static void main(String[] args) {
        Shape s = new Circle(2.0);
        System.out.printf("%.2f%n", s.area());
    }
}
```

```output
12.57
```

## Lesson 11.5. Interfaces (`interface`, `implements`, `Comparable`)

An **interface** is a pure contract of capabilities with no object state. A class can implement as many interfaces as it likes (`implements Flyable, Swimmable`). Interface methods are `public` by default (you must write `public` when implementing them).

In the standard library, `List` is an interface for `ArrayList` and `LinkedList`, which is why developers write `List<String> names = new ArrayList<>();` (making it easy to swap implementations later). Meanwhile, `Comparable<T>` with `compareTo` teaches objects how to compare themselves so `Collections.sort()` can sort them.

```java
// Program, file Main.java
interface Discountable {
    double applyDiscount(double price);
}

class VipDiscount implements Discountable {
    @Override
    public double applyDiscount(double price) {
        return price * 0.85; // 15% discount
    }
}

public class Main {
    public static void main(String[] args) {
        Discountable d = new VipDiscount();
        System.out.println("Total: " + d.applyDiscount(1000));
    }
}
```

```output
Total: 850.0
```

| Property | Abstract class | Interface |
| :--- | :--- | :--- |
| Keywords | `abstract class`, `extends` | `interface`, `implements` |
| How many you can use | Only one parent class | Any number of interfaces |
| Regular fields and constructors | Yes | No (only constants and `default` methods) |
| Meaning | "Is-a and shares code" | "Can do" (contract) |

## Lesson 11.6. Composition vs. Inheritance

When one class *is* another (`Dog` is an `Animal`), that is **inheritance**. When a class *contains* another class as a field (`Car` has an `Engine`, rather than *being* an engine; `Order` contains `List<Item>`), that is **composition**. In real-world projects, composition is used more often because it keeps relationships flexible and makes components easy to swap.

## Lesson 11.7. Custom Exceptions

**Why this matters:** generic errors like `IllegalArgumentException` aren't always descriptive enough—in a real project, a specific name like `InsufficientFundsException` or `InvalidAgeException` makes problems immediately clear.

You create a custom exception type by extending `Exception` (checked) or `RuntimeException` (unchecked) and passing the message to `super(message)`:

```java
// Snippet: custom checked exception
class InvalidAgeException extends Exception {
    InvalidAgeException(String message) {
        super(message);
    }
}
```

## Lesson 11.8. Common OOP Mistakes (Stage 11)

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `@Override void sond()` | Typo in method name | Fix the name (`@Override` caught it) |
| `Dog() {}` without `super("...")` when parent has no no-arg constructor | No matching constructor | Call `super("name")` on the first line |
| `String toString()` without `public` | Cannot weaken visibility (`was public`) | `public String toString()` |
| `new Shape()` on an `abstract class` | Cannot instantiate an abstract class | Instantiate a subclass |
| `class A extends B, C` | Multiple class inheritance is forbidden | One `extends` and any number of `implements` |

### Task 056. Shapes (`abstract class Shape`)

- **What you'll need:** Lessons 11.2, 11.4.
- **Assignment:** create an abstract class `Shape` with `abstract double area()`, `abstract double perimeter()`, and `void print()` that outputs `toString(): area=..., perimeter=...`. Implement `Rectangle` and `Circle`, and compute the total area of a `Shape[]` array.
- *Hints: see Appendix A, Task 056.*

### Task 057. Zoo (`instanceof` and `ArrayList<Animal>`)

- **What you'll need:** Lessons 11.1, 11.3, 11.4.
- **Assignment:** create abstract `Animal(name)` with `abstract String sound()` and `void describe()`. Create subclasses `Dog` (`Woof`) and `Cat` (`Meow`). Build an `ArrayList<Animal>`, call `describe()` on each, and count the dogs using `instanceof Dog`.
- *Hints: see Appendix A, Task 057.*

### Task 058. Payment Methods (`interface Payment`)

- **What you'll need:** Lesson 11.5 (`implements`, polymorphism).
- **Assignment:** create interface `Payment` (`String name()`, `double pay(double amount)`). Implement `CardPayment` (+2% fee) and `CashPayment` (no fee). Apply a `Payment[]` array to the amount `100`.
- *Hints: see Appendix A, Task 058.*

### Task 059. Sorting Students (`Comparable<Student>`)

- **What you'll need:** Lesson 11.5 (`Comparable`, `Collections.sort`).
- **Assignment:** class `Student(name, age)` implements `Comparable<Student>`: sort by ascending age, and on equal age by name (`a.compareTo(b)`). Print the sorted list.
- *Hints: see Appendix A, Task 059.*

### Task 060. Custom Exceptions (`InvalidAgeException`)

- **What you'll need:** Lesson 11.7 (`extends Exception`, `throw`, `throws`, `try-catch`).
- **Assignment:** create a checked exception `InvalidAgeException` and a class `Person(String name, int age) throws InvalidAgeException` (throws if `< 0` or `> 150`). Process `{20, -3, 200}` in a loop with `try-catch`.
- *Hints: see Appendix A, Task 060.*

## Capstone Project Summary "Expense Tracker": How Everything Fits Together

After Step 6 (Stage 11), all topics from Part 1 come together in a single working program:

- **Stages 1–2 (`println`, `printf`, `Scanner`, `Locale.US`):** displaying the menu, formatting amounts, and reading input.
- **Stages 3–4 (`if/else`, `switch`, `while`):** choosing a menu item and looping until the exit command.
- **Stages 6–8 (methods, `try-catch`, `ArrayList`, `HashMap`):** safe number input and computing totals by category.
- **Stage 9 (files `Path`, `Files`):** saving expenses to `expenses.txt` and loading them on the next run.
- **Stages 10–11 (OOP, `enum`, encapsulation):** `Expense` and `BudgetTracker` classes with data validation.

```java
// Program, file Main.java (final Expense Tracker, Part 1)
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

public class Main {
    enum Category { FOOD, TRANSPORT, OTHER }

    static class Expense {
        private final String title;
        private final double amount;
        private final Category category;

        Expense(String title, double amount, Category category) {
            if (amount <= 0) throw new IllegalArgumentException("Amount <= 0");
            this.title = title;
            this.amount = amount;
            this.category = category;
        }
        String getTitle() { return title; }
        double getAmount() { return amount; }
        Category getCategory() { return category; }
    }

    static class BudgetTracker {
        private final List<Expense> items = new ArrayList<>();
        private final Path file = Path.of("expenses.txt");

        void add(Expense e) { items.add(e); }

        void save() throws IOException {
            List<String> lines = new ArrayList<>();
            for (Expense e : items) {
                lines.add(e.getCategory() + ";" + e.getTitle()
                        + ";" + e.getAmount());
            }
            Files.write(file, lines, StandardCharsets.UTF_8);
        }

        void printReport() {
            Map<Category, Double> byCat = new HashMap<>();
            double total = 0;
            for (Expense e : items) {
                total += e.getAmount();
                byCat.put(e.getCategory(),
                        byCat.getOrDefault(e.getCategory(), 0.0) + e.getAmount());
            }
            System.out.printf(Locale.US, "Total expenses: %.2f%n", total);
            for (Category c : byCat.keySet()) {
                System.out.printf(Locale.US, "  %s: %.2f%n", c, byCat.get(c));
            }
        }
    }

    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in).useLocale(Locale.US);
        BudgetTracker tracker = new BudgetTracker();
        while (true) {
            System.out.print("1-Add, 2-Report, 0-Exit: ");
            String cmd = sc.nextLine().strip();
            if (cmd.equals("0")) break;
            if (cmd.equals("1")) {
                try {
                    System.out.print("Title: ");
                    String title = sc.nextLine();
                    System.out.print("Amount: ");
                    double amt = Double.parseDouble(sc.nextLine().strip());
                    System.out.print("Category (FOOD/TRANSPORT/OTHER): ");
                    Category cat = Category.valueOf(sc.nextLine().strip().toUpperCase());
                    tracker.add(new Expense(title, amt, cat));
                    tracker.save();
                } catch (IllegalArgumentException e) {
                    System.out.println("Input error: " + e.getMessage());
                }
            } else if (cmd.equals("2")) {
                tracker.printReport();
            }
        }
    }
}
```

```input
1
Lunch
350.5
FOOD
2
0
```

```output
1-Add, 2-Report, 0-Exit: Title: Amount: Category (FOOD/TRANSPORT/OTHER): 1-Add, 2-Report, 0-Exit: Total expenses: 350.50
  FOOD: 350.50
1-Add, 2-Report, 0-Exit: 
```

### Check Yourself (Stage 11)

- How does method overloading (Stage 6) differ from method overriding (Stage 11)?
- Why should you check `instanceof` before casting `(Dog) a`?
- Why do developers write `List<String> list = new ArrayList<>();`?
- *Answer keys: see Appendix F, Stage 11 (these are answers — go here only to check if you answered correctly).*
