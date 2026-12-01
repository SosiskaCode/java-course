<!-- pagebreak -->

# Этап 8. Исключения и обработка ошибок

**Исключение (exception)** — это объект ошибки времени выполнения. Если его не перехватить, программа аварийно завершится и выведет `stack trace`.

**Зачем это нужно:** в реальной программе пользователь может ввести буквы вместо числа, нужный файл может отсутствовать, а сеть — оборваться. Без обработки ошибок программа просто «упадёт» и закроется. Исключения позволяют вежливо сообщить о проблеме и продолжить работу.

> **Аналогия.** Исключение похоже на пожарную сигнализацию: если в подвале начался дым (ошибка в глубоком методе), сигнал поднимается наверх по этажам (по стеку вызовов), пока кто-то с огнетушителем (блок `catch`) не потушит его. Если никто не отреагировал — здание эвакуируют (программа аварийно завершается). Ограничение аналогии: после `catch` программа не возвращается в то место, где произошла ошибка, а идёт дальше после блока `try-catch`.

## Урок 8.1. Иерархия исключений и чтение `stack trace`

```text
Throwable
 |-- Error              сбои JVM (StackOverflowError), не ловим
 `-- Exception
      |-- RuntimeException   непроверяемые (/ by zero, null, индекс)
      `-- прочие Exception   проверяемые (IOException и др.)
```

При падении читай `stack trace` так:
1. Первая строка — **тип ошибки и её причина** (например, `ArithmeticException: / by zero`).
2. Найди сверху вниз **первую строку со своим классом** (обычно `Main.java:номер_строки`) — именно там произошёл сбой.
3. Проверь чуть выше этой строки, откуда пришло неверное значение (`0`, `null` или неверный индекс).

## Урок 8.2. `try`, `catch` и `finally`

```java
// Программа, файл Main.java
public class Main {
    static int test(int x) {
        try {
            return 10 / x;
        } catch (ArithmeticException e) {
            return -1;
        } finally {
            System.out.println("finally выполнен"); // сработает всегда
        }
    }

    public static void main(String[] args) {
        System.out.println(test(5));
        System.out.println(test(0));
    }
}
```

```output
finally выполнен
2
finally выполнен
-1
```

Проследим оба запуска шаг за шагом:
- **При `test(5)`:** в `try` вычисляется `10 / 5 = 2`. Ошибки нет, поэтому `catch` пропускается. Перед тем как вернуть `2`, Java **обязательно** заходит в `finally` и печатает `"finally выполнен"`, и только потом возвращает `2`.
- **При `test(0)`:** на `10 / 0` возникает `ArithmeticException`. Выполнение `try` мгновенно обрывается и прыгает в `catch`, который готовит возврат `-1`. Перед возвратом снова срабатывает `finally`, затем возвращается `-1`.

При нескольких `catch` подряд ставь сначала более конкретные типы (`NumberFormatException`), потом более общие (`Exception`). Не оставляй блок `catch` пустым — иначе ошибка пропадёт молча, и её потом невозможно найти.

## Урок 8.3. `throw`, `throws` и `InterruptedException`

**Зачем это нужно:** иногда ошибка — не сбой деления, а нарушение твоих собственных правил (например, отрицательный возраст или пустое имя). С помощью `throw` ты сам сигнализируешь о проблеме.

- **`throw`** бросает исключение вручную: `if (age < 0) throw new IllegalArgumentException("Возраст < 0");`.
- **Проверяемые исключения (`throws`)**: например, `Thread.sleep(100);` может бросить `InterruptedException`. Компилятор требует либо обернуть вызов в `try-catch`, либо добавить `throws InterruptedException` в заголовок метода.

```error
Main.java:3: error: unreported exception InterruptedException; must be caught or declared to be thrown
        Thread.sleep(100);
                    ^
```

```java
// Программа, файл Main.java
public class Main {
    static void checkAge(int age) {
        if (age < 0) {
            throw new IllegalArgumentException("Возраст не может быть < 0");
        }
        System.out.println("Возраст принят: " + age);
    }

    public static void main(String[] args) {
        try {
            checkAge(20);
            checkAge(-5);
        } catch (IllegalArgumentException e) {
            System.out.println("Ошибка: " + e.getMessage());
        }
    }
}
```

```output
Возраст принят: 20
Ошибка: Возраст не может быть < 0
```

## Урок 8.4. Проверяемые и непроверяемые исключения: сводка

Почему в Java два вида исключений? **Непроверяемые (`RuntimeException`)** обычно возникают из-за ошибок в логике программиста (забыл проверить делитель или индекс), поэтому компилятор не заставляет оборачивать каждую строчку в `try-catch`. **Проверяемые (`Checked`)** связаны с внешним миром (файлы, сеть, паузы) — такие сбои случаются даже в идеальном коде, поэтому Java заранее требует решить, как их обрабатывать.

| Исключение | Вид | Причина | Как избежать |
| :--- | :--- | :--- | :--- |
| `ArithmeticException` | Unchecked | Деление целого на `0` | Проверить делитель |
| `NumberFormatException` | Unchecked | `"abc"` нельзя в число | `try-catch` вокруг `parseInt` |
| `ArrayIndexOutOfBoundsException` | Unchecked | Индекс вне массива | Проверить границы цикла |
| `NullPointerException` | Unchecked | Вызов метода у `null` | Проверить на `null` |
| `IOException` | **Checked** | Ошибка файла (Этап 9) | `try-catch` или `throws` |

## Урок 8.5. Практика: безопасный ввод данных (`readInt`)

Почему здесь читают всю строку через `sc.nextLine()`, а не `sc.nextInt()`? Если пользователь введёт `"abc"` при вызове `sc.nextInt()`, то `nextInt()` упадёт, но **оставит `"abc"` в буфере клавиатуры** — при следующем повторе цикла `nextInt()` снова наткнётся на `"abc"`, и программа уйдёт в бесконечный цикл. Чтение всей строки `nextLine()` гарантированно очищает буфер.

```java
// Программа, файл Main.java
import java.util.Scanner;

public class Main {
    static int readInt(Scanner sc, String prompt) {
        while (true) {
            System.out.print(prompt);
            String line = sc.nextLine();
            try {
                return Integer.parseInt(line.strip());
            } catch (NumberFormatException e) {
                System.out.println("Это не целое число, попробуй ещё раз");
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int age = readInt(sc, "Возраст: ");
        System.out.println("Принято: " + age);
    }
}
```

```input
abc
25
```

```output
Возраст: Это не целое число, попробуй ещё раз
Возраст: Принято: 25
```

### Задание 043. Безопасное деление

- **Что понадобится:** `Integer.parseInt`, два `catch` и `finally`.
- **Условие:** программа читает два слова (`next()`), переводит в `int` и делит первое на второе. Выводит `Result: ...`, либо `Not integers`, либо `Cannot divide by zero`, а в конце всегда `Done`.
- *Подсказки: см. Приложение А, Задание 043.*

### Задание 044. Число в диапазоне (`readIntInRange`)

- **Что понадобится:** цикл `while (true)`, `try-catch`, `nextLine()`.
- **Условие:** напиши `static int readIntInRange(Scanner sc, int min, int max)`. При нечисле выводит `Not a number`, вне диапазона — `Out of range`, повторяя запрос до корректного числа `1..100`.
- *Подсказки: см. Приложение А, Задание 044.*

### Задание 045. Проверка аргументов (`safeSqrt`)

- **Что понадобится:** `throw new IllegalArgumentException(...)`, `try-catch-finally`, `Math.sqrt`.
- **Условие:** `static double safeSqrt(double x)` при `x < 0` бросает `IllegalArgumentException("Negative number")`. Вызови из `main` в `try-catch-finally`, выводя `Checked` в `finally`.
- *Подсказки: см. Приложение А, Задание 045.*

### Проверь себя (Этап 8)

- Почему `readInt` читает через `nextLine()`, а не `nextInt()`?
- Что произойдёт, если `catch` оставить пустым?
- Когда Java требует `try-catch` или `throws` уже на этапе компиляции?
- *Ключи к ответам: см. Приложение Е, Этап 8 (это ответы — переходи только чтобы проверить, правильно ли ты ответил).*
