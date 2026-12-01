<!-- pagebreak -->

# Stage 10. OOP Fundamentals

Up until now, data and the actions on it lived separately. **Object-Oriented Programming (OOP)** combines them into unified building blocks—**classes** and **objects**.

**Why this matters:** imagine storing 50 students across three separate arrays: `names[]`, `ages[]`, `grades[]`. If you sort `names[]`, the names move around while the grades stay in their old spots—the data falls out of sync. In OOP, you create a single `Student` class so each student's name, age, and grade always live together inside one object.

> **Analogy.** A class is a blueprint for a house, and an object is a specific house built from that blueprint. From a single blueprint, you can build many houses with different addresses and colors. Limitation of the analogy: a class in Java can also have shared `static` data belonging to the blueprint itself.

## Lesson 10.1. Classes and Objects

```java
// Program, file Main.java
class Student {
    String name;
    int age;

    void introduce() {
        System.out.println("My name is " + name + ", I am " + age);
    }
}

public class Main {
    public static void main(String[] args) {
        Student first = new Student();
        first.name = "Anna";
        first.age = 20;

        Student second = new Student();
        second.name = "Boris";
        second.age = 22;

        first.introduce();
        second.introduce();
    }
}
```

```output
My name is Anna, I am 20
My name is Boris, I am 22
```

What happens in memory:
- Each `new Student()` allocates a **separate block of memory** (a new object on the heap).
- `first` holds a reference to the first house (`name = "Anna"`, `age = 20`), while `second` points to the second house (`name = "Boris"`, `age = 22`).
- When we call `first.introduce()`, `introduce` reads `name` and `age` from `first`.

| Problem without OOP | How OOP helps |
| :--- | :--- |
| Data is scattered across separate arrays | All fields of an object are grouped in one class |
| Any code can corrupt a value | Access can be restricted with `private` and validated in methods |
| Code grows into a single giant wall in `main` | Logic is split into classes with clear responsibilities |

## Lesson 10.2. Constructors and `this`

**Why this matters:** creating an empty `new Student()` and manually filling in fields on three separate lines is tedious and error-prone—it's easy to forget a field. A **constructor** lets you pass all required data right at creation: `new Student("Anna", 20)`.

A **constructor** runs when `new` is called and sets the object's initial state. It has the same name as the class and no return type (not even `void`). The keyword **`this`** refers to the current object being constructed—it is needed to distinguish the field `this.name` from the parameter `name`.

```java
// Program, file Main.java
class Book {
    String title;
    int pages;

    Book(String title, int pages) {
        this.title = title; // this.title is the field, title is the parameter
        this.pages = pages;
    }

    void printInfo() {
        System.out.println(title + " (" + pages + " pp.)");
    }
}

public class Main {
    public static void main(String[] args) {
        Book b = new Book("Java 17", 320);
        b.printInfo();
    }
}
```

```output
Java 17 (320 pp.)
```

> **Remember.** If you write `name = name;` without `this`, the parameter assigns to itself and the field stays `null`. Also, once you write at least one custom constructor with parameters, the hidden empty constructor `new Student()` disappears.

## Lesson 10.3. The `static` and `final` Keywords

- **`static`** — a field or method belongs to the **class itself** (shared across all instances, accessed as `Student.count`). From a `static` method, you cannot directly access a regular instance field—you need an object.
- **`final`** — a value is assigned once (at declaration or in the constructor) and never changes (`static final double PI = 3.14159;`).

```java
// Program, file Main.java
class Ticket {
    static int totalSold = 0; // shared across the whole class
    final int number;         // unique number for each ticket

    Ticket() {
        totalSold++;
        this.number = totalSold;
    }
}

public class Main {
    public static void main(String[] args) {
        Ticket t1 = new Ticket();
        Ticket t2 = new Ticket();
        System.out.println("Ticket 1: #" + t1.number);
        System.out.println("Ticket 2: #" + t2.number);
        System.out.println("Total sold: " + Ticket.totalSold);
    }
}
```

```output
Ticket 1: #1
Ticket 2: #2
Total sold: 2
```

## Lesson 10.4. Access Modifiers and Encapsulation

**Why this matters:** if you leave `balance` open (`public`), any code anywhere can write `account.balance = -1000000;`, breaking your program's rules. Encapsulation protects an object's data from invalid changes.

| Modifier | Who can see it |
| :--- | :--- |
| `public` | All classes in the program |
| `private` | Only code inside the same class |
| no modifier (package-private) | Classes in the same package |
| `protected` | Classes in the same package and subclasses (Stage 11) |

**Encapsulation** means hiding fields with `private` and providing controlled access through public methods (**getters** like `getAge()` and **setters** like `setAge(int age)` with validation).

```java
// Program, file Main.java
class BankAccount {
    private double balance;

    public void deposit(double amount) {
        if (amount > 0) {
            balance += amount;
        }
    }

    public double getBalance() {
        return balance;
    }
}

public class Main {
    public static void main(String[] args) {
        BankAccount acc = new BankAccount();
        acc.deposit(500);
        acc.deposit(-100); // ignored by validation!
        System.out.println("Balance: " + acc.getBalance());
    }
}
```

```output
Balance: 500.0
```

## Lesson 10.5. Enumerations (`enum`)

An **`enum`** is a special type for a strictly limited set of choices (categories, statuses, days) that protects against typos in strings (a typo like `"FOOOD"` in a `String` compiles silently, whereas `Category.FOOOD` fails to compile immediately) and compares cleanly with `==` or `switch`:

```java
// Program, file Main.java
enum Category {
    FOOD, TRANSPORT, OTHER
}

class Expense {
    private final String title;
    private double amount;
    private final Category category;

    Expense(String title, double amount, Category category) {
        this.title = title;
        setAmount(amount);
        this.category = category;
    }

    public void setAmount(double amount) {
        if (amount <= 0) {
            throw new IllegalArgumentException("Amount must be > 0");
        }
        this.amount = amount;
    }

    public String getTitle() { return title; }
    public double getAmount() { return amount; }
    public Category getCategory() { return category; }
}

public class Main {
    public static void main(String[] args) {
        Expense e = new Expense("Lunch", 350.0, Category.FOOD);
        System.out.println(e.getTitle() + " [" + e.getCategory()
                + "]: " + e.getAmount());
    }
}
```

```output
Lunch [FOOD]: 350.0
```

## Lesson 10.6. Objects in Arrays and Collections

Objects are stored in `ArrayList<Book>` or `Book[]`. Important: after `Book[] arr = new Book[3];`, all 3 slots are `null`—each object must be created with `new Book(...)`. For objects, `==` compares references; how to compare by contents is covered in Stage 11.

```java
// Program, file Main.java
import java.util.ArrayList;

class Item {
    String name;
    double price;
    Item(String name, double price) {
        this.name = name;
        this.price = price;
    }
}

public class Main {
    public static void main(String[] args) {
        ArrayList<Item> cart = new ArrayList<>();
        cart.add(new Item("Coffee", 180));
        cart.add(new Item("Croissant", 70));

        double total = 0;
        for (Item item : cart) {
            total += item.price;
        }
        System.out.println("Total: " + total);
    }
}
```

```output
Total: 250.0
```

## Lesson 10.7. Common OOP Mistakes

| Incorrect code | What's wrong | How to fix |
| :--- | :--- | :--- |
| `Student s; s.name = "A";` | Object not created (`not initialized`) | `Student s = new Student(...);` |
| `name = name;` in constructor | Field remains `null` | `this.name = name;` |
| `acc.balance = 100;` when `private` | Direct access is forbidden | Use a setter/method |
| Accessing an instance field from a `static` method | No object (`non-static cannot be referenced`) | Call on a specific object |
| `Student[] a = new Student[3]; a[0].getName();` | Array element is `null` | `a[0] = new Student(...);` |

### Task 050. Rectangle (`Rectangle`)

- **What you'll need:** Lessons 10.1, 10.2.
- **Assignment:** write a `Rectangle` class with `width` and `height` (`double`) fields, a constructor, and methods `area()`, `perimeter()`, and `isSquare()`. Test in `main` with `(3, 4)` and `(5, 5)`.
- *Hints: see Appendix A, Task 050.*

### Task 051. Students with Unique IDs (`static`, `final`)

- **What you'll need:** Lesson 10.3.
- **Assignment:** create a `Student` class with `name`, `grade`, and `final int id` assigned automatically (`1, 2, 3...`) via a static counter. Add `introduce()` and `static int getCount()`.
- *Hints: see Appendix A, Task 051.*

### Task 052. Bank Account (Encapsulation)

- **What you'll need:** Lesson 10.4 (`private`, validation).
- **Assignment:** create an `Account` class with private `owner` and `balance` fields. Add `boolean deposit(double amount)` (only `> 0`), `boolean withdraw(double amount)` (`> 0` and `<= balance`), and `double getBalance()`.
- *Hints: see Appendix A, Task 052.*

### Task 053. Products in a List (`ArrayList<Product>`)

- **What you'll need:** Lesson 10.6, `Scanner`, `Locale.US`.
- **Assignment:** create a `Product` class with private `name`, `price`, and `quantity` fields and getters. Read `n` products into `ArrayList<Product>`, and print the total cost and the name of the most expensive product (per unit).
- *Hints: see Appendix A, Task 053.*

### Task 054. Points on a Plane

- **What you'll need:** constructor, method with an object parameter, `Math.sqrt`.
- **Assignment:** create a `Point(double x, double y)` class with `double distanceTo(Point other)` and `void move(double dx, double dy)`. Test the distance between `(0, 0)` and `(3, 4)` (`5.0`).
- *Hints: see Appendix A, Task 054.*

### Task 055. Capstone Project "Expense Tracker" (Step 6)

- **What you'll need:** `enum Category`, `Expense` and `BudgetTracker` classes, `ArrayList<Expense>`, `Files`.
- **Assignment:** refactor the tracker to OOP. Create `BudgetTracker` with an `ArrayList<Expense>` field and methods `addExpense(Expense e)`, `getTotal()`, `printByCategory(Category c)`, and `saveToFile(String fileName)`.
- *Hints: see Appendix A, Task 055.*

### Check Yourself (Stage 10)

- Why make fields `private` when you could just leave them `public`?
- Why is a `static` field `count` shared across all students?
- Why is `enum Category` safer than `String category`?
- *Answer keys: see Appendix F, Stage 10 (these are answers — go here only to check if you answered correctly).*
