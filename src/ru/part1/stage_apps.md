<!-- pagebreak -->

# Приложение А. Задания и подсказки

> **Внимание.** Дальше находятся подсказки к основным заданиям курса (`Задание 001`–`Задание 063`). Сначала попробуй решить задачу сам хотя бы 10–15 минут. Открывай Подсказку 1 только если не знаешь, с чего начать.

## Этап 0–1 (Задания 001–005)
- **Задание 001 (Проверка среды):**
  - *Подсказка 1:* Открой терминал (`cmd` в Windows), а не окно кода в IDE.
  - *Подсказка 2:* Если `java -version` работает, а `javac -version` нет — установлен только JRE или не настроен `PATH`.
- **Задание 002 (Первая программа с твоим текстом):**
  - *Подсказка 1:* Возьми шаблон `Main.java` из урока 0.4 и повтори строку `System.out.println(...)` три раза.
  - *Подсказка 2:* Меняй только текст внутри двойных кавычек.
- **Задание 003 (Консольная визитка):**
  - *Подсказка 1:* Пять строк вывода — это пять отдельных команд `System.out.println(...)`.
  - *Подсказка 2:* Подпись и значение пиши внутри одних кавычек: `"Name: Ivan"`.
- **Задание 004 (Найди и исправь 4 ошибки):**
  - *Подсказка 1:* Исправляй ошибки по одной сверху вниз, каждый раз компилируя заново.
  - *Подсказка 2:* Пропущена `;`, `system` с маленькой буквы, не закрыта кавычка `"` и нет закрывающей `}` у класса.
- **Задание 005 (Рамка с точным выравниванием):**
  - *Подсказка 1:* Три строки рамки — три `println`.
  - *Подсказка 2:* В верхней и нижней строках ровно 14 дефисов `-` между знаками `+`.

## Этап 2 (Задания 006–013)
- **Задание 006 (Анкета в переменных):**
  - *Подсказка 1:* Объяви `String name`, `int age`, `double height`, `boolean isStudent`.
  - *Подсказка 2:* Склеивай подпись с переменной через `+`.
- **Задание 007 (Площадь и периметр):**
  - *Подсказка 1:* Площадь прямоугольника `w * h`, периметр `2 * (w + h)`.
  - *Подсказка 2:* Площадь круга `Math.PI * r * r`, длина окружности `2 * Math.PI * r`.
- **Задание 008 (Секунды в часы, минуты и секунды):**
  - *Подсказка 1:* Полные часы: `totalSeconds / 3600`.
  - *Подсказка 2:* Остаток `int rem = totalSeconds % 3600;`, минуты `rem / 60`, секунды `rem % 60`.
- **Задание 009 (Температура):**
  - *Подсказка 1:* Задай `sc.useLocale(Locale.US)` до `sc.nextDouble()`.
  - *Подсказка 2:* `double f = c * 9.0 / 5 + 32;` и `System.out.printf(Locale.US, "Fahrenheit: %.1f%n", f);`.
- **Задание 010 (Чаевые):**
  - *Подсказка 1:* `double tip = bill * percent / 100.0;`.
  - *Подсказка 2:* Выведи `tip` и `bill + tip` через `printf(Locale.US, ..., "%.2f")`.
- **Задание 011 (Анализ имени):**
  - *Подсказка 1:* Читай строку через `sc.nextLine()`.
  - *Подсказка 2:* Длина `length()`, первая буква `charAt(0)`, последняя `charAt(length() - 1)`, заглавные `toUpperCase()`.
- **Задание 012 (Проверки числа):**
  - *Подсказка 1:* Диапазон `n >= 1 && n <= 100`.
  - *Подсказка 2:* Чётность `n % 2 == 0`; делимость на 3 или 5: `n % 3 == 0 || n % 5 == 0`.
- **Задание 013 (Найди логическую ошибку):**
  - *Подсказка 1:* Деление `/` выполняется раньше сложения `+`.
  - *Подсказка 2:* Замени на `(a + b + c) / 3.0`.

## Этап 3 (Задания 014–018)
- **Задание 014 (Чётное или нечётное):**
  - *Подсказка 1:* Проверяй `n % 2 == 0`, а не `== 1` (для `-3` остаток `-1`).
  - *Подсказка 2:* Если `n % 2 == 0` → `Even`, иначе `Odd`.
- **Задание 015 (Оценка по баллам):**
  - *Подсказка 1:* Сначала проверь `score < 0 || score > 100` → `Invalid score`.
  - *Подсказка 2:* Далее сверху вниз: `>= 90`, `>= 75`, `>= 60`, `else`.
- **Задание 016 (Високосный год):**
  - *Подсказка 1:* Проверяй остаток от деления `%`.
  - *Подсказка 2:* `(year % 4 == 0 && year % 100 != 0) || (year % 400 == 0)`.
- **Задание 017 (Калькулятор на `switch`):**
  - *Подсказка 1:* Прочитай знак в `String op = sc.next();`.
  - *Подсказка 2:* В ветке `"/"` проверь `if (b == 0)` до деления.
- **Задание 018 (Трекер расходов, Шаг 1):**
  - *Подсказка 1:* После `nextDouble()` для лимита вызови пустой `sc.nextLine()` перед чтением названия покупки.
  - *Подсказка 2:* Сравни `cost < limit`, `cost == limit` и `else` (перерасход `cost - limit`).

## Этап 4 (Задания 019–024)
- **Задание 019 (Таблица умножения):**
  - *Подсказка 1:* Цикл `for (int i = 1; i <= 10; i++)`.
  - *Подсказка 2:* `n + " x " + i + " = " + (n * i)`.
- **Задание 020 (FizzBuzz):**
  - *Подсказка 1:* Внутри `for (int i = 1; i <= 15; i++)` используй `if / else if`.
  - *Подсказка 2:* Проверку `i % 3 == 0 && i % 5 == 0` ставь самой первой!
- **Задание 021 (Сумма и количество цифр):**
  - *Подсказка 1:* Последняя цифра `n % 10`, отрезать `n /= 10`.
  - *Подсказка 2:* Используй `do { ... } while (n > 0);`, чтобы корректно посчитать `0`.
- **Задание 022 (Простое число):**
  - *Подсказка 1:* Если `n < 2` — сразу `Not prime`.
  - *Подсказка 2:* `boolean isPrime = true;`, цикл от `2` до `n - 1`: если делится, `isPrime = false; break;`.
- **Задание 023 (Угадай число):**
  - *Подсказка 1:* До цикла `int target = new Random().nextInt(100) + 1;`.
  - *Подсказка 2:* В `while (true)` увеличивай свой счётчик попыток (например, `attempts++`), сравнивай догадку и выходи через `break`.
- **Задание 024 (Трекер расходов, Шаг 2):**
  - *Подсказка 1:* До цикла `double total = 0; int count = 0;`.
  - *Подсказка 2:* При `0` → `break`, при `< 0` → предупреждение и `continue`. Перед делением проверь `count > 0`.

## Этап 5 (Задания 025–030)
- **Задание 025 (Статистика массива):**
  - *Подсказка 1:* Начальные `min = a[0]`, `max = a[0]`.
  - *Подсказка 2:* Среднее выведи через `printf(Locale.US, "Average: %.2f%n", (double) sum / n)`.
- **Задание 026 (Разворот массива на месте):**
  - *Подсказка 1:* Цикл до середины: `for (int i = 0; i < a.length / 2; i++)`.
  - *Подсказка 2:* Меняй `a[i]` и `a[a.length - 1 - i]` через `int temp = a[i];`.
- **Задание 027 (Подсчёт и поиск индекса):**
  - *Подсказка 1:* `int firstIndex = -1;`.
  - *Подсказка 2:* Запоминай индекс только если `firstIndex == -1`.
- **Задание 028 (Слова в строке):**
  - *Подсказка 1:* `String[] words = line.split(" ");`.
  - *Подсказка 2:* `String longest = words[0];`, обновляй при `words[i].length() > longest.length()`.
- **Задание 029 (Таблица оценок):**
  - *Подсказка 1:* Внешний цикл по строкам, внутренний по столбцам; сбрасывай сумму в начале каждой строки.
  - *Подсказка 2:* Сравнивай среднее каждого ученика с `bestAvg`.
- **Задание 030 (Сортировка пузырьком):**
  - *Подсказка 1:* Во внутреннем цикле сравнивай `a[j] > a[j + 1]` и меняй через временную переменную (например, `temp`).
  - *Подсказка 2:* Следи, чтобы `j + 1` не вышел за границы (`j < a.length - 1`).

## Этап 6 (Задания 031–036)
- **Задание 031 (Методы-помощники):**
  - *Подсказка 1:* Методы объявляй внутри класса рядом с `main` со словом `static`.
  - *Подсказка 2:* В `abs(int n)`: `return (n < 0) ? -n : n;`.
- **Задание 032 (Степень и факториал):**
  - *Подсказка 1:* Начни `long res = 1;` и умножай в цикле.
  - *Подсказка 2:* При `exp == 0` или `n == 0` цикл не сработает и вернётся `1`.
- **Задание 033 (Перегрузка `average`):**
  - *Подсказка 1:* Три сигнатуры: `(int a, int b)`, `(int a, int b, int c)`, `(int[] arr)`.
  - *Подсказка 2:* Дели на `2.0`, `3.0` и `(double) sum / arr.length`.
- **Задание 034 (Методы и массивы):**
  - *Подсказка 1:* `fill` меняет переданный `arr[i] = value;`.
  - *Подсказка 2:* `doubled` создаёт `int[] res = new int[arr.length];` и возвращает его.
- **Задание 035 (Трекер расходов, Шаг 3):**
  - *Подсказка 1:* Передай `double[] expenses` параметром в каждый из трёх методов.
  - *Подсказка 2:* В `printReport` вызови `calculateTotal` и `findMaxExpense`.
- **Задание 036 (Рекурсия):**
  - *Подсказка 1:* `sumTo`: `if (n <= 1) return n; return n + sumTo(n - 1);`.
  - *Подсказка 2:* `fib`: `if (n <= 2) return 1; return fib(n - 1) + fib(n - 2);`.

## Этап 7 (Задания 037–042)
- **Задание 037 (Список имён):**
  - *Подсказка 1:* Добавляй `list.add(sc.next())`, выводи с конца от `list.size() - 1` до `0`.
  - *Подсказка 2:* Наличие `"Anna"` проверяй через `list.contains("Anna")`.
- **Задание 038 (Статистика списка):**
  - *Подсказка 1:* Читай в `while (true)` до `0`.
  - *Подсказка 2:* Удаляй отрицательные с конца: `for (int i = list.size() - 1; i >= 0; i--) if (list.get(i) < 0) list.remove(i);`.
- **Задание 039 (Уникальные слова):**
  - *Подсказка 1:* `HashSet<String>` посчитает количество уникальных.
  - *Подсказка 2:* Для сохранения порядка добавляй слово в `ArrayList`, если `seen.add(word)` вернул `true`.
- **Задание 040 (Частота слов):**
  - *Подсказка 1:* `counts.put(w, counts.getOrDefault(w, 0) + 1);`.
  - *Подсказка 2:* Пройди по исходному массиву слов, печатая каждое только при первом вхождении (отмечая в `HashSet`).
- **Задание 041 (Телефонная книга):**
  - *Подсказка 1:* Цикл `while (true)` с `switch` по первому слову команды (`sc.next()`).
  - *Подсказка 2:* В `find` используй `book.getOrDefault(name, "Not found")`.
- **Задание 042 (Трекер расходов, Шаг 4):**
  - *Подсказка 1:* После `nextDouble()` суммы не забудь `sc.nextLine()` перед следующей категорией.
  - *Подсказка 2:* `byCat.put(cat, byCat.getOrDefault(cat, 0.0) + amount);`.

## Этап 8–9 (Задания 043–049)
- **Задание 043 (Безопасное деление):**
  - *Подсказка 1:* Оба `Integer.parseInt` и деление помести в один `try`.
  - *Подсказка 2:* Поставь два `catch` (`NumberFormatException`, `ArithmeticException`) и `finally` для `Done`.
- **Задание 044 (Число в диапазоне):**
  - *Подсказка 1:* Читай строку через `sc.nextLine().strip()` внутри `while (true)`.
  - *Подсказка 2:* После `parseInt` проверь `val >= min && val <= max` — только тогда `return val;`.
- **Задание 045 (Проверка аргументов `safeSqrt`):**
  - *Подсказка 1:* В `safeSqrt`: `if (x < 0) throw new IllegalArgumentException("Negative number");`.
  - *Подсказка 2:* В `main` оберни вызов в `try-catch (IllegalArgumentException e)` и `finally`.
- **Задание 046 (Статистика из файла):**
  - *Подсказка 1:* `List<String> lines = Files.readAllLines(Path.of("data.txt"), StandardCharsets.UTF_8);`.
  - *Подсказка 2:* Начальные `min` и `max` возьми из первой строки файла.
- **Задание 047 (Сохранение списка слов):**
  - *Подсказка 1:* Собери слова в `ArrayList<String>`.
  - *Подсказка 2:* Запиши через `Files.write(Path.of("words.txt"), words, StandardCharsets.UTF_8)`.
- **Задание 048 (Журнал записей):**
  - *Подсказка 1:* Если `Files.exists(path)`, прочитай текущее число строк, чтобы узнать следующий номер.
  - *Подсказка 2:* Дописывай через `Files.writeString(..., CREATE, APPEND)`.
- **Задание 049 (Трекер расходов, Шаг 5):**
  - *Подсказка 1:* Если файл существует, разбивай каждую строку `line.split(";")`.
  - *Подсказка 2:* Дописывай новые траты в формате `cat + ";" + amount + "\n"`.

## Этап 10–12 (Задания 050–063)
- **Задание 050 (Прямоугольник):**
  - *Подсказка 1:* Сохрани `width` и `height` в поля через `this`.
  - *Подсказка 2:* `isSquare()` возвращает `width == height`.
- **Задание 051 (Студенты с номерами):**
  - *Подсказка 1:* `private static int count = 0;` и `private final int id;`.
  - *Подсказка 2:* В конструкторе: `count++; this.id = count;`.
- **Задание 052 (Банковский счёт):**
  - *Подсказка 1:* В `deposit` проверяй `amount > 0`, в `withdraw` — `amount > 0 && amount <= balance`.
  - *Подсказка 2:* При успехе меняй `balance` и возвращай `true`, иначе `return false;`.
- **Задание 053 (Товары в списке):**
  - *Подсказка 1:* На каждой строке ввода создавай `new Product(name, price, qty)` и добавляй в `ArrayList`.
  - *Подсказка 2:* Итоговая стоимость: сумма `p.getPrice() * p.getQuantity()`.
- **Задание 054 (Точки на плоскости):**
  - *Подсказка 1:* `double dx = this.x - other.x; double dy = this.y - other.y;`.
  - *Подсказка 2:* Верни `Math.sqrt(dx * dx + dy * dy)`.
- **Задание 055 (Трекер расходов, Шаг 6):**
  - *Подсказка 1:* Храни в `BudgetTracker` список `ArrayList<Expense>`.
  - *Подсказка 2:* В `printByCategory(Category c)` сравнивай `e.getCategory() == c`.
- **Задание 056 (Фигуры `Shape`):**
  - *Подсказка 1:* `print()` реализуй в `Shape`, используя `this`, `area()`, `perimeter()`.
  - *Подсказка 2:* У `Rectangle` и `Circle` переопредели `toString()`, `area()`, `perimeter()`.
- **Задание 057 (Зоопарк):**
  - *Подсказка 1:* `describe()` в `Animal` вызывает абстрактный `sound()`.
  - *Подсказка 2:* Для подсчёта собак: `if (a instanceof Dog) dogs++;`.
- **Задание 058 (Способы оплаты):**
  - *Подсказка 1:* Оба класса реализуют `public String name()` и `public double pay(double amount)`.
  - *Подсказка 2:* В `CardPayment`: `amount + amount * 2 / 100.0`.
- **Задание 059 (Сортировка студентов):**
  - *Подсказка 1:* В `compareTo`: `int cmp = Integer.compare(this.age, other.age);`.
  - *Подсказка 2:* Если `cmp != 0`, верни `cmp`, иначе `return this.name.compareTo(other.name);`.
- **Задание 060 (Свои исключения):**
  - *Подсказка 1:* `class InvalidAgeException extends Exception { InvalidAgeException(String msg) { super(msg); } }`.
  - *Подсказка 2:* В `Person(...) throws InvalidAgeException` проверяй `< 0 || > 150`.
- **Задание 061 (Репозиторий для проекта):**
  - *Подсказка 1:* Проверь `git config --global --list`.
  - *Подсказка 2:* `git init` → `git add .` → `git commit -m "..."` → `git log --oneline`.
- **Задание 062 (Правки, `diff` и откат):**
  - *Подсказка 1:* `git diff` показывает неподготовленное, `git diff --staged` — после `git add`.
  - *Подсказка 2:* Откат до коммита: `git restore Main.java`.
- **Задание 063 (Чистый статус с `.gitignore`):**
  - *Подсказка 1:* Запиши в `.gitignore` строки `*.class`, `out/`, `.idea/`.
  - *Подсказка 2:* Не забудь сделать `git add .gitignore` и `git commit`.

<!-- pagebreak -->

# Приложение Б. Карта навыков («Что я знаю и умею»)

| Этап | Конкретные навыки после прохождения |
| :--- | :--- |
| **Этап 0** | Понимает роль JDK, JRE и JVM; умеет установить JDK 17 и запустить проект в IDE и терминале. |
| **Этап 1** | Понимает структуру класса и `main`; отличает выражение от инструкции; читает ошибки компиляции. |
| **Этап 2** | Владеет 8 примитивами, `String`, делением `int`/`double`, приведением типов, `Scanner`, `printf` с `Locale.US` и отладкой. |
| **Этап 3** | Строит диапазоны `&&`/`||`, сравнивает строки через `.equals()`, применяет `switch` (Java 17). |
| **Этап 4** | Выбирает между `for`, `while`, `do-while`; использует счётчики, накопители, `break`, `continue`, `Random`. |
| **Этап 5** | Работает с 1D и 2D массивами, избегает `ArrayIndexOutOfBoundsException`, использует `Arrays.copyOf`. |
| **Этап 6** | Выносит код в методы, понимает `pass-by-value`, перегрузку, стек вызовов и базовую рекурсию. |
| **Этап 7** | Понимает обёртки (`Integer`), `autoboxing`, `ArrayList`, `HashSet`, `HashMap` и безопасное удаление элементов. |
| **Этап 8** | Различает ошибки компиляции, runtime и логические; читает `stack trace` и пишет `try-catch-finally`, `throw`/`throws`. |
| **Этап 9** | Использует относительные пути, `Path` и `Files` в Java 17, `try-with-resources`. |
| **Этап 10** | Создаёт классы с инкапсуляцией (`private`, конструкторы, геттеры/сеттеры), `static`, `final`, `enum`. |
| **Этап 11** | Применяет наследование, `@Override`, полиморфизм, абстрактные классы, интерфейсы, композицию и свои исключения. |
| **Этап 12** | Ведёт историю проекта в Git (`init`, `status`, `add`, `commit`, `diff`, `log`, `restore`, `.gitignore`). |

<!-- pagebreak -->

# Приложение В. Словарь ключевых слов Java 17

Важно: `String`, `System`, `out`, `println`, `Scanner`, `Math`, `Integer`, `ArrayList` — это **не** ключевые слова, а имена классов и методов из стандартной библиотеки.

| Категория | Ключевые слова |
| :--- | :--- |
| **Типы данных** | `boolean`, `byte`, `short`, `int`, `long`, `float`, `double`, `char`, `void` |
| **Управление** | `if`, `else`, `switch`, `case`, `default`, `while`, `do`, `for`, `break`, `continue`, `return` |
| **Классы и ООП** | `class`, `interface`, `enum`, `extends`, `implements`, `new`, `this`, `super`, `abstract`, `instanceof` |
| **Модификаторы** | `public`, `private`, `protected`, `static`, `final` |
| **Исключения и пакеты** | `try`, `catch`, `finally`, `throw`, `throws`, `package`, `import` |
| **Прочие зарезервированные** | `assert`, `const` (не исп.), `goto` (не исп.), `native`, `strictfp`, `synchronized`, `transient`, `volatile`, `_` |
| **Контекстные (Java 17)** | `var`, `yield`, `record`, `sealed`, `non-sealed`, `permits`, `module`, `open`, `requires`, `exports` |
| **Литералы (не ключевые слова)** | `true`, `false`, `null` (фиксированные значения, но тоже запрещены как имена переменных) |

<!-- pagebreak -->

# Приложение Г. Аналогии из реальной жизни

| Понятие Java | Аналогия из жизни | Важное ограничение аналогии |
| :--- | :--- | :--- |
| **Программа и алгоритм** | Кулинарный рецепт | Повар догадается при неточном описании, а компьютер упадёт с ошибкой. |
| **Переменная** | Подписанная коробка с одним значением | В Java у «коробки» жёсткий тип, а у ссылочных типов там лежит адрес объекта, а не сам объект. |
| **Массив** | Ряд пронумерованных шкафчиков | Длина задаётся один раз и не меняется; нумерация идёт с `0`. |
| **Метод** | Рецепт или кнопка с параметрами | Примитивные аргументы внутри метода — это копии, а результата может не быть (`void`). |
| **Класс и объект** | Чертёж дома и построенный дом | В классе бывают `static`-члены, общие для всех объектов сразу. |
| **Инкапсуляция** | Банкомат: кнопки вместо прямого доступа к сейфу | Проверки безопасности не работают сами — их пишет программист в сеттерах и методах. |
| **Интерфейс** | Единый стандарт розетки | Интерфейс не хранит обычные поля объектов, а только задаёт список методов. |
| **Коммит в Git** | Точка сохранения в компьютерной игре | В Git сохранений может быть сколько угодно, и каждое хранит полный снимок выбранных файлов. |

<!-- pagebreak -->

# Приложение Д. Эталонные решения к заданиям

> **Совет.** Сверяйся с решением только после самостоятельной попытки. Во многих задачах ниже показан основной метод `main` или ключевой класс (не забудь `import` при переносе в свой файл `Main.java`).

## Этапы 0–2 (Задания 001–013)

**Задание 001–002:**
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

**Задание 003–005:**
```java
// 003: пять вызовов println; 004: исправь ;, System, " и }; 005:
System.out.println("+--------------+");
System.out.println("| Hello, Java! |");
System.out.println("+--------------+");
```

**Задание 006:**
```java
String name = "Ivan";
int age = 20;
double height = 1.78;
boolean isStudent = true;
System.out.println("Name: " + name + "\nAge: " + age);
System.out.println("Height: " + height + "\nStudent: " + isStudent);
```

**Задание 007:**
```java
int w = 7, h = 4;
double r = 3.0;
System.out.println("Rect area: " + (w * h) + ", perim: " + (2 * (w + h)));
System.out.printf(Locale.US, "Circle: %.2f, %.2f%n",
        Math.PI * r * r, 2 * Math.PI * r);
```

**Задание 008:**
```java
int total = 3725;
int hours = total / 3600;
int rem = total % 3600;
System.out.println(hours + " h " + (rem / 60) + " min " + (rem % 60) + " s");
```

**Задание 009–010:**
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

**Задание 011–013:**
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

## Этапы 3–4 (Задания 014–024)

**Задание 014–016:**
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

**Задание 017–018:**
```java
// 017 (калькулятор):
switch (op) {
    case "+" -> System.out.println(a + b);
    case "-" -> System.out.println(a - b);
    case "*" -> System.out.println(a * b);
    case "/" -> System.out.println(b == 0 ? "Division by zero" : a / b);
    default -> System.out.println("Unknown operation");
}
// 018 (Трекер Шаг 1):
double limit = sc.nextDouble();
sc.nextLine();
String item = sc.nextLine();
double cost = sc.nextDouble();
if (cost < limit) System.out.println(item + ": OK, left " + (limit - cost));
else if (cost == limit) System.out.println(item + ": exact limit");
else System.out.println(item + ": over by " + (cost - limit));
```

**Задание 019–021:**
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

**Задание 022–024:**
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
// 024 (Трекер Шаг 2):
double total = 0; int count = 0;
while (true) {
    double x = sc.nextDouble();
    if (x == 0) break;
    if (x < 0) { System.out.println("Ignored"); continue; }
    total += x; count++;
}
System.out.println(count > 0 ? total + " / " + (total / count) : "No data");
```

## Этапы 5–7 (Задания 025–042)

**Задание 025–027:**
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
// 026 (разворот):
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

**Задание 028–030:**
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
// 030 (пузырёк):
for (int i = 0; i < a.length - 1; i++) {
    for (int j = 0; j < a.length - 1 - i; j++) {
        if (a[j] > a[j + 1]) {
            int tmp = a[j]; a[j] = a[j + 1]; a[j + 1] = tmp;
        }
    }
}
```

**Задание 031–036 (Методы):**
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

**Задание 037–042 (Коллекции):**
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
    if (cat.equals("стоп")) break;
    double amt = Double.parseDouble(sc.nextLine());
    byCat.put(cat, byCat.getOrDefault(cat, 0.0) + amt);
}
```

## Этапы 8–12 (Задания 043–063)

**Задание 043–045 (Исключения):**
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

**Задание 046–049 (Файлы):**
```java
// 046–048:
Path p = Path.of("journal.txt");
int num = Files.exists(p) ? Files.readAllLines(p, StandardCharsets.UTF_8).size() + 1 : 1;
Files.writeString(p, num + ": " + line + "\n", StandardCharsets.UTF_8,
        StandardOpenOption.CREATE, StandardOpenOption.APPEND);
// 049 (Трекер Шаг 5):
for (String s : Files.readAllLines(Path.of("expenses.txt"), StandardCharsets.UTF_8)) {
    String[] parts = s.split(";");
    byCat.put(parts[0], byCat.getOrDefault(parts[0], 0.0) + Double.parseDouble(parts[1]));
}
```

**Задание 050–055 (ООП):**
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

**Задание 056–060 (Наследование и интерфейсы):**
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

**Задание 061–063 (Git):**
```terminal
git init
git add .
git commit -m "Initial commit"
git diff
git restore Main.java
```

<!-- pagebreak -->

# Приложение Е. Ключи к «Проверь себя»

- **Этап 0:** 1) `.java` — текст программы, который пишет человек, а `.class` — скомпилированный байт-код для JVM. 2) `javac` проверяет ошибки и переводит `.java` в `.class`, а JVM только выполняет готовый байт-код. 3) В Java 17 классический синтаксис (`public class`, `main`) совпадает с большинством проектов и учебников.
- **Этап 1:** 1) `2 + 3` только вычисляет значение, а `System.out.println(2 + 3);` — законченная команда вывода. 2) Следующие ошибки часто возникают из-за первой. 3) По правилам Java `public`-класс должен лежать в файле с таким же именем, чтобы компилятор сразу его находил.
- **Этап 2:** 1) В двоичной памяти компьютера числа `0.1` и `0.2` хранятся приближённо. 2) `(double) 7 / 2` даёт `3.5`, а `(double) (7 / 2)` сначала делит нацело (`3`) и превращает в `3.0`. 3) Добавить пустой `sc.nextLine();` после `nextInt()` или читать всё через `nextLine()`.
- **Этап 3:** 1) Выполнение «провалится» в следующий `case` ниже. 2) Если `answer` окажется `null`, `"yes".equals(answer)` вернёт `false`, а `answer.equals("yes")` упадёт с `NullPointerException`. 3) `a <= 1 || a >= 10`.
- **Этап 4:** 1) `for` — когда заранее известно число шагов, `while` — когда цикл зависит от условия или ввода. 2) Если все числа отрицательные, `0` окажется больше любого из них и ответ будет неверным. 3) `break` полностью завершает цикл, `continue` пропускает только текущую итерацию.
- **Этап 5:** 1) `a` — весь массив, `i` — индекс (позиция), `a[i]` — значение в этой ячейке. 2) Копируется только ссылка, поэтому изменение через `b` изменит и `a`. 3) `ArrayIndexOutOfBoundsException` (последний индекс всегда `a.length - 1`).
- **Этап 6:** 1) `doubleAll` меняет элементы внутри общего объекта по копии ссылки, а `replace` переназначает только локальную копию ссылки. 2) Нет, компилятор различает перегруженные методы только по параметрам. 3) Условие остановки, при котором функция больше не вызывает сама себя.
- **Этап 7:** 1) `remove(1)` удалит элемент с *индексом* `1`, а не число `1` (нужно `Integer.valueOf(1)`). 2) 1 — `HashSet`; 2 — `HashMap`; 3 — `ArrayList`. 3) Меняется размер списка во время обхода (`ConcurrentModificationException`).
- **Этап 8:** 1) `nextLine()` читает всю строку без застревания символа Enter в потоке. 2) Ошибка пропадёт молча, и найти баг будет невозможно. 3) Для проверяемых (*checked*) исключений вроде `IOException` или `InterruptedException`.
- **Этап 9:** 1) Вывести `Path.of("data.txt").toAbsolutePath()`. 2) «Блокнот» автоматически дописывает `.txt` к имени файла, если не выбрать тип «Все файлы». 3) Чтобы поток или файл гарантированно закрылись сами даже при ошибке.
- **Этап 10:** 1) Чтобы защитить данные от неверных значений проверками в сеттерах/методах. 2) Поле `static` принадлежит самому классу, а не отдельному объекту. 3) `enum` защищает от опечаток ещё на этапе компиляции.
- **Этап 11:** 1) Перегрузка — разные параметры в одном классе; переопределение (`@Override`) — замена метода родителя с теми же параметрами в наследнике. 2) Чтобы не получить `ClassCastException`, если внутри лежит другой тип. 3) Переменную объявляют типом интерфейса `List`, чтобы при необходимости легко заменить `ArrayList` на другую реализацию.
- **Этап 12:** 1) `git add` выбирает файлы, которые войдут в следующий снимок (`commit`). 2) Они создаются заново при компиляции и засоряют историю. 3) `git restore` безвозвратно стирает несохранённые в коммит правки в файле.

<!-- pagebreak -->

# Приложение Ж. Словарь частых ошибок компилятора и JVM

| Сообщение на английском | Перевод и смысл | Куда смотреть и как исправить |
| :--- | :--- | :--- |
| `';' expected` | Ожидалась точка с запятой `;` | Поставь `;` в конце строки (или строкой выше) |
| `unclosed string literal` | Не закрыта строковая кавычка `"` | Закрой текст двойной кавычкой `"` |
| `reached end of file while parsing` | Код оборвался раньше конца блока | Не хватает закрывающей фигурной скобки `}` |
| `cannot find symbol` | Не найдено имя (переменная, метод, класс) | Проверь опечатку, регистр букв или `import` |
| `package system does not exist` | Пакет `system` не найден | Напиши `System` с заглавной буквы |
| `class Main is public, should be declared in a file named Main.java` | Имя файла не совпадает с `public`-классом | Переименуй файл или класс, чтобы имена совпали |
| `variable x might not have been initialized` | Переменной `x` не задано значение | Присвой начальное значение до чтения |
| `variable x is already defined` | Переменная `x` уже объявлена | Убери повторный тип (`x = 2;` вместо `int x = 2;`) |
| `incompatible types: X cannot be converted to Y` | Несовместимые типы данных | Проверь тип переменной или приведи `(int)` / `parseInt` |
| `possible lossy conversion from double to int` | Потеря дробной части при присваивании | Поставь явное приведение `(int)` или поменяй тип на `double` |
| `missing return statement` | Не все ветки метода возвращают значение | Добавь `return` в конце метода или во всех ветках `if/else` |
| `non-static method X cannot be referenced from a static context` | Вызов обычного метода из `main` без объекта | Добавь `static` к методу или создай объект `new` |
| `illegal start of expression` | Неверное начало выражения | Лишняя/забытая скобка или метод написан внутри другого метода |
| `array required, but int found` | Обращение `[i]` не к массиву | Проверь, что переменная действительно массив `int[]` |
| `ArithmeticException: / by zero` | Деление целого числа на ноль | Проверь делитель `!= 0` до деления |
| `NullPointerException` | Вызов метода или поля у `null` | Инициализируй объект/строку или проверь `!= null` |
| `ArrayIndexOutOfBoundsException` | Индекс вышел за границы массива | Индексы идут от `0` до `length - 1` |
| `StringIndexOutOfBoundsException` | Индекс вышел за границы строки | Проверь `charAt(i)` и `s.length()` |
| `NumberFormatException` | Строку нельзя превратить в число | В строке лишние буквы или пробелы (поможет `.strip()` и `try`) |
| `InputMismatchException` | `Scanner` ждал число, а ввели текст | Вводи число или читай через `nextLine()` + `try-catch` |
| `ConcurrentModificationException` | Список меняется прямо во время `for-each` | Удаляй элементы обычным циклом с конца |

<!-- pagebreak -->

# Приложение З. Путь знаний: как темы складываются в единую картину

Эта карта помогает видеть общую логику курса без привязки к отдельным урокам — как простые кирпичики постепенно образуют настоящие программы:

| Ступень | На что естественно опирается | Где открывает новые возможности дальше |
| :--- | :--- | :--- |
| **Этап 1. Вывод и синтаксис** | Работа с файлом `.java` и терминалом | Любой отчёт, меню и проверка результатов на всех этапах |
| **Этап 2. Переменные, строки, ввод** | Печать на экран и чтение ошибок | Хранение данных для условий, циклов и диалога с пользователем |
| **Этапы 3–4. Условия и циклы** | Переменные, сравнения, ввод с клавиатуры | Повторное меню, поиск, фильтрация и обход любых наборов данных |
| **Этапы 5–7. Массивы, методы, коллекции** | Циклы и локальные переменные | Разделение логики на чистые функции и хранение списков и словарей |
| **Этапы 8–9. Исключения и файлы** | Методы, строки и коллекции | Защита программ от сбоев ввода и сохранение данных между запусками |
| **Этапы 10–11. ООП и архитектура** | Методы, типы данных и коллекции | Модели реальных сущностей, модульный код и фундамент для веб-серверов |
| **Этап 12. Git** | Любой готовый проект | Безопасная работа над кодом, история правок и командная разработка |
