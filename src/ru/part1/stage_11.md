<!-- pagebreak -->

# Этап 11. Основные принципы ООП

Вместе с инкапсуляцией из прошлого этапа **наследование**, **полиморфизм** и **абстракция** позволяют писать расширяемый код без дублирования.

## Урок 11.1. Наследование (`extends` и `super`)

**Зачем это нужно:** представь, что у тебя есть классы `Dog`, `Cat` и `Bird`, и у всех трёх есть поле `name` и метод `sleep()`. Копировать этот код в каждый класс — плохая идея: при правке придётся менять три файла. Наследование выносит всё общее в один **родительский класс** `Animal`.

> **Аналогия.** Наследование похоже на базовую модель автомобиля: на общей платформе (двигатель, колёса, руль) выпускают и седан, и фургон, добавляя каждому свои особенности. Ограничение аналогии: в Java у класса может быть только **один** прямой родитель (`extends`).

**Наследник** (`extends`) получает все доступные (`public`, `protected`) поля и методы родителя и добавляет свои. Конструкторы не наследуются — наследник вызывает конструктор родителя первой строкой через `super(...)`. Класс `final class` запрещает наследование (так устроен `String`).

```java
// Программа, файл Main.java
class Animal {
    protected String name;

    Animal(String name) {
        this.name = name;
    }

    void sleep() {
        System.out.println(name + " спит");
    }
}

class Dog extends Animal {
    Dog(String name) {
        super(name); // вызов конструктора Animal(name)
    }

    void bark() {
        System.out.println(name + ": Гав!");
    }
}

public class Main {
    public static void main(String[] args) {
        Dog d = new Dog("Рекс");
        d.sleep(); // унаследовано от Animal
        d.bark();  // собственный метод Dog
    }
}
```

```output
Рекс спит
Рекс: Гав!
```

## Урок 11.2. Переопределение (`@Override`), `toString` и `equals`

**Зачем это нужно:** любой класс в Java автоматически наследуется от главного класса `Object`. По умолчанию `Object.toString()` печатает непонятную строку вида `Point@4e50df2e`, а `Object.equals()` сравнивает ссылки, как `==`. Переопределение (`@Override`) позволяет задать своё понятное поведение.

```java
// Программа, файл Main.java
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
        System.out.println(a);            // (1, 2) — сработал toString()
        System.out.println(a == b);       // false (разные ссылки)
        System.out.println(a.equals(b));  // true (равны по координатам)
    }
}
```

```output
(1, 2)
false
true
```

Аннотация `@Override` заставляет компилятор проверить, что ты точно переопределяешь метод родителя (защита от опечаток в имени).

## Урок 11.3. Полиморфизм и `instanceof`

**Зачем это нужно:** чтобы написать один цикл, который обработает сразу и собак, и кошек, и птиц (или оплату картой, наличными и бонусами) без длинных `if-else` на каждый тип.

**Полиморфизм** («много форм»): в переменную или массив родительского типа (`Animal[] zoo = {new Dog(), new Cat()};`) можно положить любых наследников. При вызове `a.sound()` Java во время выполнения сама выберет метод **реального объекта**. Запомни правило: **тип переменной** определяет, *какие* методы видны компилятору, а **тип реального объекта** — *какая* версия метода выполнится.

```java
// Программа, файл Main.java
class Animal {
    void sound() { System.out.println("..."); }
}

class Dog extends Animal {
    @Override void sound() { System.out.println("Гав!"); }
}

class Cat extends Animal {
    @Override void sound() { System.out.println("Мяу!"); }
}

public class Main {
    public static void main(String[] args) {
        Animal[] zoo = {new Dog(), new Cat()};
        for (Animal a : zoo) {
            a.sound(); // вызовется версия реального объекта!
        }
    }
}
```

```output
Гав!
Мяу!
```

Если нужно проверить реальный тип объекта (например, чтобы вызвать особый метод `Dog`), используют оператор `a instanceof Dog`.

## Урок 11.4. Абстрактные классы (`abstract`)

**Зачем это нужно:** в жизни не бывает «просто фигуры» или «просто животного» — бывают конкретные `Circle`, `Rectangle`, `Dog`. Абстрактный класс задаёт общий каркас, но запрещает создавать «абстрактную заготовку» напрямую.

Абстрактный класс (`abstract class Shape`) нельзя создать через `new Shape()`. В нём могут быть обычные поля, конструкторы, обычные методы и **абстрактные методы** без тела (`abstract double area();`), которые каждый наследник обязан реализовать по-своему.

```java
// Программа, файл Main.java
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

## Урок 11.5. Интерфейсы (`interface`, `implements`, `Comparable`)

**Интерфейс** — чистый контракт умений без состояния объекта. Класс может реализовать сколько угодно интерфейсов (`implements Flyable, Swimmable`). Методы интерфейса по умолчанию `public` (в реализации обязательно писать `public`).

В стандартной библиотеке `List` — это интерфейс для `ArrayList` и `LinkedList`, поэтому часто пишут `List<String> names = new ArrayList<>();` (так позже легко заменить реализацию на другую). А интерфейс `Comparable<T>` с методом `compareTo` учит объекты сравнивать себя друг с другом, чтобы работала сортировка `Collections.sort()`.

```java
// Программа, файл Main.java
interface Discountable {
    double applyDiscount(double price);
}

class VipDiscount implements Discountable {
    @Override
    public double applyDiscount(double price) {
        return price * 0.85; // скидка 15%
    }
}

public class Main {
    public static void main(String[] args) {
        Discountable d = new VipDiscount();
        System.out.println("Итого: " + d.applyDiscount(1000));
    }
}
```

```output
Итого: 850.0
```

| Свойство | Абстрактный класс | Интерфейс |
| :--- | :--- | :--- |
| Ключевые слова | `abstract class`, `extends` | `interface`, `implements` |
| Сколько можно взять | Только одного родителя | Сколько угодно интерфейсов |
| Обычные поля и конструкторы | Да | Нет (только константы и `default`-методы) |
| Смысл | «Является и имеет общий код» | «Умеет делать» (контракт) |

## Урок 11.6. Композиция и наследование

Если класс *является* другим классом (`Dog` — это `Animal`) — это **наследование**. Если класс *содержит* другой класс как поле (`Car` имеет `Engine`, а не *является* двигателем; `Order` содержит `List<Item>`) — это **композиция**. В реальных проектах композицию используют чаще, так как она делает связи гибкими и позволяет легко менять компоненты.

## Урок 11.7. Свои исключения

**Зачем это нужно:** стандартных ошибок вроде `IllegalArgumentException` не всегда достаточно — в большом проекте понятнее видеть точное имя проблемы, например `InsufficientFundsException` или `InvalidAgeException`.

Свой тип исключения создаётся наследованием от `Exception` (проверяемое) или `RuntimeException` (непроверяемое) с передачей сообщения в `super(message)`:

```java
// Фрагмент: своё проверяемое исключение
class InvalidAgeException extends Exception {
    InvalidAgeException(String message) {
        super(message);
    }
}
```

## Урок 11.8. Типичные ошибки в ООП (Этап 11)

| Неправильный код | В чём ошибка | Как исправить |
| :--- | :--- | :--- |
| `@Override void sond()` | Опечатка в имени метода | Исправить имя (`@Override` поймала ошибку) |
| `Dog() {}` без `super("...")` при родителе без пустого конструктора | Нет подходящего конструктора | Вызвать `super("name")` первой строкой |
| `String toString()` без `public` | Нельзя сужать доступ (`was public`) | `public String toString()` |
| `new Shape()` для `abstract class` | Нельзя создать абстрактный класс | Создавать объект наследника |
| `class A extends B, C` | Множественное наследование запрещено | Один `extends` и сколько угодно `implements` |

### Задание 056. Фигуры (`abstract class Shape`)

- **Что понадобится:** уроки 11.2, 11.4.
- **Условие:** абстрактный класс `Shape` с `abstract double area()`, `abstract double perimeter()` и `void print()`, выводящим `toString(): area=..., perimeter=...`. Реализуй `Rectangle` и `Circle` и посчитай общую площадь массива `Shape[]`.
- *Подсказки: см. Приложение А, Задание 056.*

### Задание 057. Зоопарк (`instanceof` и `ArrayList<Animal>`)

- **Что понадобится:** уроки 11.1, 11.3, 11.4.
- **Условие:** абстрактный `Animal(name)` с `abstract String sound()` и `void describe()`. Наследники `Dog` (`Woof`) и `Cat` (`Meow`). Собери `ArrayList<Animal>`, вызови `describe()` у каждого и посчитай количество собак через `instanceof Dog`.
- *Подсказки: см. Приложение А, Задание 057.*

### Задание 058. Способы оплаты (`interface Payment`)

- **Что понадобится:** урок 11.5 (`implements`, полиморфизм).
- **Условие:** интерфейс `Payment` (`String name()`, `double pay(double amount)`). Реализуй `CardPayment` (+2% комиссии) и `CashPayment` (без комиссии). Примени массив `Payment[]` к сумме `100`.
- *Подсказки: см. Приложение А, Задание 058.*

### Задание 059. Сортировка студентов (`Comparable<Student>`)

- **Что понадобится:** урок 11.5 (`Comparable`, `Collections.sort`).
- **Условие:** класс `Student(name, age)` реализует `Comparable<Student>`: сортировка по возрастанию возраста, при равном возрасте — по имени (`a.compareTo(b)`). Выведи отсортированный список.
- *Подсказки: см. Приложение А, Задание 059.*

### Задание 060. Свои исключения (`InvalidAgeException`)

- **Что понадобится:** урок 11.7 (`extends Exception`, `throw`, `throws`, `try-catch`).
- **Условие:** создай проверяемое исключение `InvalidAgeException` и класс `Person(String name, int age) throws InvalidAgeException` (при `< 0` или `> 150` бросает ошибку). Обработай `{20, -3, 200}` в цикле через `try-catch`.
- *Подсказки: см. Приложение А, Задание 060.*

## Итог сквозного проекта «Трекер расходов»: как всё работает вместе

После Шага 6 (Этап 11) все темы Части 1 собираются в одну живую программу:

- **Этапы 1–2 (`println`, `printf`, `Scanner`, `Locale.US`):** вывод меню, форматирование сумм и чтение ввода.
- **Этапы 3–4 (`if/else`, `switch`, `while`):** выбор пункта меню и повтор до команды выхода.
- **Этапы 6–8 (методы, `try-catch`, `ArrayList`, `HashMap`):** безопасное чтение числа (`readDouble`) и подсчёт итогов по категориям.
- **Этап 9 (файлы `Path`, `Files`):** сохранение трат в `expenses.txt` и загрузка при следующем запуске.
- **Этапы 10–11 (ООП, `enum`, инкапсуляция):** классы `Expense` и `BudgetTracker` с проверками данных.

```java
// Программа, файл Main.java (итоговый Трекер расходов, Часть 1)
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
            if (amount <= 0) throw new IllegalArgumentException("Сумма <= 0");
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
            System.out.printf(Locale.US, "Всего трат: %.2f%n", total);
            for (Category c : byCat.keySet()) {
                System.out.printf(Locale.US, "  %s: %.2f%n", c, byCat.get(c));
            }
        }
    }

    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in).useLocale(Locale.US);
        BudgetTracker tracker = new BudgetTracker();
        while (true) {
            System.out.print("1-Добавить, 2-Отчёт, 0-Выход: ");
            String cmd = sc.nextLine().strip();
            if (cmd.equals("0")) break;
            if (cmd.equals("1")) {
                try {
                    System.out.print("Название: ");
                    String title = sc.nextLine();
                    System.out.print("Сумма: ");
                    double amt = Double.parseDouble(sc.nextLine().strip());
                    System.out.print("Категория (FOOD/TRANSPORT/OTHER): ");
                    Category cat = Category.valueOf(sc.nextLine().strip().toUpperCase());
                    tracker.add(new Expense(title, amt, cat));
                    tracker.save();
                } catch (IllegalArgumentException e) {
                    System.out.println("Ошибка ввода: " + e.getMessage());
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
Обед
350.5
FOOD
2
0
```

```output
1-Добавить, 2-Отчёт, 0-Выход: Название: Сумма: Категория (FOOD/TRANSPORT/OTHER): 1-Добавить, 2-Отчёт, 0-Выход: Всего трат: 350.50
  FOOD: 350.50
1-Добавить, 2-Отчёт, 0-Выход: 
```

### Проверь себя (Этап 11)

- Чем перегрузка метода (Этап 6) отличается от переопределения (Этап 11)?
- Зачем проверять `instanceof` перед приведением типа `(Dog) a`?
- Почему `List<String> list = new ArrayList<>();` пишут именно так?
- *Ключи к ответам: см. Приложение Е, Этап 11 (это ответы — переходи только чтобы проверить, правильно ли ты ответил).*
