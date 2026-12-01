<!-- pagebreak -->

# Этап 10. Основы ООП

До сих пор данные и действия над ними жили раздельно. **Объектно-ориентированное программирование (ООП)** объединяет их в единые «кирпичики» — **классы** и **объекты**.

**Зачем это нужно:** представь, что ты хранишь 50 студентов в трёх отдельных массивах: `names[]`, `ages[]`, `grades[]`. Если отсортировать `names[]`, то имена перемешаются, а оценки останутся на старых местах — данные разъедутся. В ООП мы создаём один класс `Student`, и имя, возраст и оценка каждого студента всегда живут вместе внутри одного объекта.

> **Аналогия.** Класс — это чертёж дома, а объект — построенный по нему конкретный дом. По одному чертежу можно построить много домов с разными адресами и цветами. Ограничение аналогии: у класса в Java бывают общие `static`-данные, принадлежащие самому чертежу.

## Урок 10.1. Классы и объекты

```java
// Программа, файл Main.java
class Student {
    String name;
    int age;

    void introduce() {
        System.out.println("Меня зовут " + name + ", мне " + age);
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
Меня зовут Anna, мне 20
Меня зовут Boris, мне 22
```

Что происходит в памяти:
- `new Student()` каждый раз выделяет **отдельную область памяти** (новый объект).
- Переменная `first` хранит ссылку на первый дом (`name = "Anna"`, `age = 20`), а `second` — на второй (`name = "Boris"`, `age = 22`).
- Когда мы вызываем `first.introduce()`, метод `introduce` берёт `name` и `age` именно у объекта `first`.

| Проблема без ООП | Как помогает ООП |
| :--- | :--- |
| Данные разбросаны по разным массивам | Все поля объекта собраны в одном классе |
| Любой код может испортить значение | Доступ можно закрыть через `private` и проверять в методах |
| Код разрастается в одну простыню в `main` | Логика разбита на классы с понятной ответственностью |

## Урок 10.2. Конструкторы и `this`

**Зачем это нужно:** создавать пустой объект `new Student()` и потом в 3 строчках вручную заполнять поля неудобно — можно забыть важное поле. **Конструктор** позволяет сразу передать все нужные данные при создании: `new Student("Anna", 20)`.

**Конструктор** запускается при `new` и задаёт начальное состояние объекта. У него то же имя, что у класса, и нет возвращаемого типа (даже `void`). Ключевое слово **`this`** ссылается на текущий создаваемый объект — оно нужно, чтобы отличить поле `this.name` от параметра `name`.

```java
// Программа, файл Main.java
class Book {
    String title;
    int pages;

    Book(String title, int pages) {
        this.title = title; // this.title — поле, title — параметр
        this.pages = pages;
    }

    void printInfo() {
        System.out.println(title + " (" + pages + " стр.)");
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
Java 17 (320 стр.)
```

> **Запомни.** Если написать `name = name;` без `this`, параметр присвоит сам себе, а поле останется `null`. И если ты написал хотя бы один свой конструктор с параметрами, скрытый пустой конструктор `new Student()` исчезает.

## Урок 10.3. Ключевые слова `static` и `final`

- **`static`** — поле или метод принадлежит **самому классу** (одно на всех, вызывается как `Student.count`). Из `static`-метода нельзя напрямую обратиться к обычному полю объекта — нужно создать объект.
- **`final`** — значение задаётся один раз (при объявлении или в конструкторе) и больше не меняется (`static final double PI = 3.14159;`).

```java
// Программа, файл Main.java
class Ticket {
    static int totalSold = 0; // общее поле на весь класс
    final int number;         // личный номер каждого билета

    Ticket() {
        totalSold++;
        this.number = totalSold;
    }
}

public class Main {
    public static void main(String[] args) {
        Ticket t1 = new Ticket();
        Ticket t2 = new Ticket();
        System.out.println("Билет 1: #" + t1.number);
        System.out.println("Билет 2: #" + t2.number);
        System.out.println("Всего продано: " + Ticket.totalSold);
    }
}
```

```output
Билет 1: #1
Билет 2: #2
Всего продано: 2
```

## Урок 10.4. Модификаторы доступа и инкапсуляция

**Зачем это нужно:** если оставить поле `balance` открытым (`public`), любой код сможет написать `account.balance = -1000000;`, сломав логику программы. Инкапсуляция защищает данные объекта от некорректных изменений.

| Модификатор | Кто видит |
| :--- | :--- |
| `public` | Все классы программы |
| `private` | Только код внутри этого же класса |
| без модификатора | Классы того же пакета |
| `protected` | Классы того же пакета и наследники (Этап 11) |

**Инкапсуляция** — скрытие полей через `private` и предоставление контролируемого доступа через публичные методы (**геттеры** `getAge()` и **сеттеры** `setAge(int age)` с проверками).

```java
// Программа, файл Main.java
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
        acc.deposit(-100); // проигнорировано проверкой!
        System.out.println("Баланс: " + acc.getBalance());
    }
}
```

```output
Баланс: 500.0
```

## Урок 10.5. Перечисления (`enum`)

**`enum`** — специальный тип для жёстко ограниченного набора вариантов (категории, статусы, дни), который защищает от опечаток в строках (если написать `"FOOOD"` в `String`, компилятор промолчит, а `Category.FOOOD` сразу не скомпилируется) и удобно сравнивается через `==` или `switch`:

```java
// Программа, файл Main.java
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
            throw new IllegalArgumentException("Сумма должна быть > 0");
        }
        this.amount = amount;
    }

    public String getTitle() { return title; }
    public double getAmount() { return amount; }
    public Category getCategory() { return category; }
}

public class Main {
    public static void main(String[] args) {
        Expense e = new Expense("Обед", 350.0, Category.FOOD);
        System.out.println(e.getTitle() + " [" + e.getCategory()
                + "]: " + e.getAmount());
    }
}
```

```output
Обед [FOOD]: 350.0
```

## Урок 10.6. Объекты в массивах и коллекциях

Объекты хранят в `ArrayList<Book>` или `Book[]`. Важно: после `Book[] arr = new Book[3];` все 3 ячейки равны `null` — каждый объект нужно создать через `new Book(...)`. Оператор `==` для объектов сравнивает ссылки; как сравнивать по содержимому — в Этапе 11.

```java
// Программа, файл Main.java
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
        cart.add(new Item("Кофе", 180));
        cart.add(new Item("Булочка", 70));

        double total = 0;
        for (Item item : cart) {
            total += item.price;
        }
        System.out.println("Итого: " + total);
    }
}
```

```output
Итого: 250.0
```

## Урок 10.7. Типичные ошибки в ООП

| Неправильный код | В чём ошибка | Как исправить |
| :--- | :--- | :--- |
| `Student s; s.name = "A";` | Объект не создан (`not initialized`) | `Student s = new Student(...);` |
| `name = name;` в конструкторе | Поле осталось `null` | `this.name = name;` |
| `acc.balance = 100;` при `private` | Прямой доступ запрещён | Использовать сеттер/метод |
| Обращение к полю из `static`-метода | Нет объекта (`non-static cannot be referenced`) | Вызвать у конкретного объекта |
| `Student[] a = new Student[3]; a[0].getName();` | Элемент массива равен `null` | `a[0] = new Student(...);` |

### Задание 050. Прямоугольник (`Rectangle`)

- **Что понадобится:** уроки 10.1, 10.2.
- **Условие:** напиши класс `Rectangle` с полями `width`, `height` (`double`), конструктором и методами `area()`, `perimeter()`, `isSquare()`. Проверь в `main` на `(3, 4)` и `(5, 5)`.
- *Подсказки: см. Приложение А, Задание 050.*

### Задание 051. Студенты с уникальными номерами (`static`, `final`)

- **Что понадобится:** урок 10.3.
- **Условие:** класс `Student` с полями `name`, `grade` и `final int id`, выдаваемым автоматически (`1, 2, 3...`) через статический счётчик. Добавь `introduce()` и `static int getCount()`.
- *Подсказки: см. Приложение А, Задание 051.*

### Задание 052. Банковский счёт (Инкапсуляция)

- **Что понадобится:** урок 10.4 (`private`, проверки).
- **Условие:** класс `Account` с закрытыми полями `owner` и `balance`. Методы `boolean deposit(double amount)` (только `> 0`), `boolean withdraw(double amount)` (`> 0` и `<= balance`) и `double getBalance()`.
- *Подсказки: см. Приложение А, Задание 052.*

### Задание 053. Товары в списке (`ArrayList<Product>`)

- **Что понадобится:** урок 10.6, `Scanner`, `Locale.US`.
- **Условие:** класс `Product` с закрытыми полями `name`, `price`, `quantity` и геттерами. Прочитай `n` товаров в `ArrayList<Product>`, выведи общую стоимость и название самого дорогого товара (за единицу).
- *Подсказки: см. Приложение А, Задание 053.*

### Задание 054. Точки на плоскости

- **Что понадобится:** конструктор, метод с параметром-объектом, `Math.sqrt`.
- **Условие:** класс `Point(double x, double y)` с методами `double distanceTo(Point other)` и `void move(double dx, double dy)`. Проверь расстояние между `(0, 0)` и `(3, 4)` (`5.0`).
- *Подсказки: см. Приложение А, Задание 054.*

### Задание 055. Сквозной проект «Трекер расходов» (Шаг 6)

- **Что понадобится:** `enum Category`, классы `Expense` и `BudgetTracker`, `ArrayList<Expense>`, `Files`.
- **Условие:** переведи трекер на ООП. Создай `BudgetTracker` с полем `ArrayList<Expense>` и методами `addExpense(Expense e)`, `getTotal()`, `printByCategory(Category c)` и `saveToFile(String fileName)`.
- *Подсказки: см. Приложение А, Задание 055.*

### Проверь себя (Этап 10)

- Зачем делать поля `private`, если можно оставить их `public`?
- Почему `static` поле `count` одно на всех студентов?
- Чем `enum Category` надёжнее `String category`?
- *Ключи к ответам: см. Приложение Е, Этап 10 (это ответы — переходи только чтобы проверить, правильно ли ты ответил).*
