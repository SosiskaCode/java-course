<!-- pagebreak -->

# Этап 9. Работа с файлами (Java 17)

Оперативная память очищается при закрытии программы. Чтобы сохранять данные между запусками, программы работают с файлами.

**Зачем это нужно:** без файлов любая игра забывала бы рекорд после закрытия окна, а трекер расходов терял бы все покупки. Работа с файлами позволяет сохранять результаты на диск и загружать их при следующем запуске.

> **Аналогия.** Оперативная память (переменные) — это школьная доска: пока программа работает, на ней удобно писать и стирать, но вечером уборщица всё смывает. Файл на диске — это бумажная тетрадь: записи в ней останутся и завтра, и через год. Ограничение аналогии: чтобы записать или прочитать файл, программа должна открыть поток к диску и потом аккуратно его закрыть.

## Урок 9.1. Пути к файлам и рабочая директория

- **Абсолютный путь** начинается от корня диска и привязан к конкретному компьютеру (`C:\Users\Admin\Desktop\data.txt`) — **не используй такие пути в коде**, иначе программа сломается на другом компьютере.
- **Относительный путь** (`data.txt`, `files/notes.txt`) считается от **рабочей директории** программы (в IntelliJ IDEA это корень проекта рядом с папкой `src`, а не сама папка `src`!).

```text
my-project/            <-- рабочая директория (сюда ищет Path.of("data.txt"))
 |-- src/
 |    `-- Main.java
 |-- data.txt          <-- Path.of("data.txt")
 `-- files/
      `-- notes.txt    <-- Path.of("files/notes.txt")
```

Проверить рабочую директорию можно одной строкой: `System.out.println(Path.of("").toAbsolutePath());` (нужен `import java.nio.file.Path;`).

> **Внимание.** В строках Java `\` начинает escape-последовательность, поэтому `"files\notes.txt"` сломается из-за `\n`. Всегда пиши прямую косую черту `"files/notes.txt"` — она работает одинаково и в Windows, и в macOS, и в Linux.

## Урок 9.2. Чтение данных из файла (`Path` и `Files`)

**Как это работает шаг за шагом:**
1. `Path.of("grades.txt")` не открывает файл, а просто создаёт объект-адрес (маршрут к файлу).
2. `Files.readAllLines(file, StandardCharsets.UTF_8)` открывает файл, считывает все строки в `List<String>` и **сам закрывает файл**.
3. Так как файла может не оказаться на диске, метод бросает проверяемое исключение `IOException` — поэтому его обязательно оборачивают в `try-catch` (или объявляют `throws IOException`).

```java
// Программа, файл Main.java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        Path file = Path.of("grades.txt");
        try {
            List<String> lines = Files.readAllLines(
                    file, StandardCharsets.UTF_8);
            for (int i = 0; i < lines.size(); i++) {
                System.out.println((i + 1) + ": " + lines.get(i));
            }
        } catch (IOException e) {
            System.out.println("Ошибка чтения: " + e.getMessage());
        }
    }
}
```

```file
Anna 5
Boris 4
Clara 5
```

```output
1: Anna 5
2: Boris 4
3: Clara 5
```

Если файла `grades.txt` нет в рабочей директории, `Files.readAllLines` бросит `NoSuchFileException` (подвид `IOException`), программа перейдёт в `catch` и вежливо выведет сообщение вместо падения.

## Урок 9.3. Запись и добавление в файл

**Зачем это нужно:** иногда файл нужно полностью перезаписать (например, сохранить актуальный список товаров), а иногда — дописать новую строку в конец, не трогая старые (журнал событий или история покупок).

| Метод (`java.nio.file.Files`, кодировка `StandardCharsets.UTF_8`, режимы `StandardOpenOption`) | Что делает |
| :--- | :--- |
| `Files.writeString(path, text, UTF_8)` | Записывает текст (если файл был — **стирает старое!**) |
| `Files.writeString(path, text, UTF_8, CREATE, APPEND)` | **Дописывает** в конец файла, если файла нет — создаёт |
| `Files.exists(path)` | Проверяет, существует ли файл |
| `Files.createDirectories(path.getParent())` | Создаёт недостающие подпапки перед записью в `files/notes.txt` |

```java
// Программа, файл Main.java
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;

public class Main {
    public static void main(String[] args) {
        Path log = Path.of("logs/app.txt");
        try {
            Files.createDirectories(log.getParent()); // создаст папку logs, если её нет
            Files.writeString(log, "Старт\n", StandardCharsets.UTF_8);
            Files.writeString(log, "Готово\n", StandardCharsets.UTF_8,
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
            System.out.println(Files.readString(log, StandardCharsets.UTF_8));
        } catch (IOException e) {
            System.out.println("Ошибка записи: " + e.getMessage());
        }
    }
}
```

```output
Старт
Готово
```

## Урок 9.4. Закрытие ресурсов и `try-with-resources`

**Зачем это нужно:** когда программа открывает файл через поток (`BufferedReader` или `BufferedWriter`), операционная система выделяет ей ресурс и иногда блокирует файл для других программ. Если забыть закрыть поток (или программа упадёт с ошибкой до строки `close()`), ресурс останется «висеть».

Методы `Files.readAllLines` и `Files.writeString` закрывают файл сами. Но при построчной работе с большими файлами (на сотни мегабайт, чтобы не загружать весь файл в память сразу) используют `BufferedReader`. Для гарантированного автоматического закрытия (даже при ошибке) используй **`try-with-resources`** — ресурс объявляется в круглых скобках после `try`:

```java
// Фрагмент: автозакрытие BufferedReader
Path p = Path.of("squares.txt");
try (BufferedReader reader = Files.newBufferedReader(p, StandardCharsets.UTF_8)) {
    String line;
    while ((line = reader.readLine()) != null) {
        System.out.println(line.toUpperCase());
    }
} catch (IOException e) {
    System.out.println("Ошибка чтения: " + e.getMessage());
}
```

Как только выполнение выйдет из блока `try { ... }` (обычным путём или через исключение), Java сама вызовет `reader.close()`.

## Урок 9.5. Типичные ошибки при работе с файлами

| Неправильный код или ситуация | В чём ошибка | Как исправить |
| :--- | :--- | :--- |
| `NoSuchFileException: data.txt` | Файл лежит не в рабочей директории | Проверить `Path.of("data.txt").toAbsolutePath()` |
| Запись в `files/notes.txt` без папки `files` | Папки нет | Вызвать `Files.createDirectories(file.getParent())` |
| Запись без `APPEND` | Старое содержимое стёрто | Добавить `StandardOpenOption.CREATE, StandardOpenOption.APPEND` |
| Только `APPEND` без `CREATE` | Упадёт, если файла ещё нет | Указывать оба режима |
| `Scanner(System.in)` в `try-with-resources` | Закроет ввод с клавиатуры для всей программы | `System.in` закрывать не нужно |

### Задание 046. Статистика чисел из файла

- **Что понадобится:** `Path.of`, `Files.readAllLines`, `try-catch (IOException)`.
- **Условие:** создай файл `data.txt` со строками `12`, `7`, `25`, `3`. Программа выводит `Count: 4`, `Sum: 47`, `Max: 25`, `Min: 3`. Если файла нет — `File not found: data.txt`.
- *Подсказки: см. Приложение А, Задание 046.*

### Задание 047. Сохранение списка слов

- **Что понадобится:** `ArrayList<String>`, `Files.write`.
- **Условие:** программа читает `n` и `n` слов, записывает их в `words.txt` (по слову в строке), затем читает обратно и выводит `Saved N lines`.
- *Подсказки: см. Приложение А, Задание 047.*

### Задание 048. Журнал записей (APPEND)

- **Что понадобится:** `Files.exists`, `CREATE, APPEND`, `readAllLines`.
- **Условие:** при каждом запуске программа читает строку и дописывает её в `journal.txt` с порядковым номером (`1: Hello`, `2: World`), затем печатает весь журнал.
- *Подсказки: см. Приложение А, Задание 048.*

### Задание 049. Сквозной проект «Трекер расходов» (Шаг 5)

- **Что понадобится:** `Files.exists`, `Files.readAllLines`, `Files.writeString` (`CREATE, APPEND`), `split(";")`.
- **Условие:** при старте трекер проверяет `expenses.txt`: если файл есть, загружает прошлые траты вида `Еда;250.0` в `HashMap<String, Double>` и выводит текущую статистику, а затем позволяет добавить новые траты, дописывая их в конец файла.
- *Подсказки: см. Приложение А, Задание 049.*

### Проверь себя (Этап 9)

- Как узнать, где программа ищет файл по относительному пути `"data.txt"`?
- Почему в Windows файл `data.txt`, созданный в «Блокноте», иногда оказывается `data.txt.txt`?
- Зачем нужен `try-with-resources`?
- *Ключи к ответам: см. Приложение Е, Этап 9 (это ответы — переходи только чтобы проверить, правильно ли ты ответил).*
