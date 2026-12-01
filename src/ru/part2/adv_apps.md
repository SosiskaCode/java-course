<!-- pagebreak -->

# Приложение А. Задания и подсказки (Часть 2)

> **Внимание.** Дальше находятся подсказки к заданиям продвинутой части (`Задание 064`–`Задание 100`). Сначала попробуй решить задачу сам 10–15 минут.

- **Задание 064 (Этап 13 — Карточка товара на `record` и Text Block):**
  - *Подсказка 1:* Проверку `name == null || name.isBlank()` и `price < 0` добавь в компактный конструктор `ProductCard { ... }`.
  - *Подсказка 2:* В `toJson()` используй Text Block с `.formatted(name, price, currency)`.
- **Задание 065 (Этап 13 — Иерархия фигур на `sealed`):**
  - *Подсказка 1:* Все реализации `record` автоматически являются `final`, поэтому подходят для `sealed interface Shape permits Circle, Rect`.
  - *Подсказка 2:* В методе `describe(Shape s)` проверь `if (s instanceof Circle c)` и `else if (s instanceof Rect r)`.
- **Задание 066 (Этап 14 — Фильтрация списка через `Predicate`):**
  - *Подсказка 1:* Создай пустой `List<T> out = new ArrayList<>();` и пройди циклом `for (T item : items)`.
  - *Подсказка 2:* Если `rule.test(item)` вернул `true`, добавь `item` в `out`.
- **Задание 067 (Этап 14 — Безопасный поиск в `HashMap` через `Optional`):**
  - *Подсказка 1:* `return Optional.ofNullable(catalog.get(item));`.
  - *Подсказка 2:* В `main`: `findPrice(cat, "Coffee").map(p -> "Цена со скидкой: " + (p * 0.9)).orElse("Товар не найден")`.
- **Задание 068 (Этап 15 — Аналитика заказов на Stream API):**
  - *Подсказка 1:* Сумма: `orders.stream().filter(Order::paid).mapToDouble(Order::total).sum()`.
  - *Подсказка 2:* Клиенты: `.filter(o -> o.total() > 500).map(Order::customer).distinct().sorted().toList()`.
- **Задание 069 (Этап 15 — Частотный словарь в 3 строки):**
  - *Подсказка 1:* Разбей текст: `Arrays.stream(text.toLowerCase().split("\\s+"))`.
  - *Подсказка 2:* Собери: `.collect(Collectors.groupingBy(w -> w, Collectors.counting()))`.
- **Задание 070 (Этап 16 — Калькулятор дедлайна и валидатор):**
  - *Подсказка 1:* Формат проверяй через `input.matches("\\d{2}\\.\\d{2}\\.\\d{4}")`.
  - *Подсказка 2:* Парсинг: `LocalDate.parse(input, DateTimeFormatter.ofPattern("dd.MM.yyyy"))`; дни до конца года: `ChronoUnit.DAYS.between(date, LocalDate.of(date.getYear(), 12, 31))`.
- **Задание 071 (Этап 17 — Потокобезопасный счётчик):**
  - *Подсказка 1:* Заведи `AtomicInteger safe = new AtomicInteger(0);` и вызывай `safe.incrementAndGet()` внутри цикла из 1000 шагов.
  - *Подсказка 2:* После `pool.shutdown()` обязательно дождись завершения всех задач через `pool.awaitTermination(5, TimeUnit.SECONDS)`.
- **Задание 072 (Этап 17 — Асинхронная цепочка на `CompletableFuture`):**
  - *Подсказка 1:* `CompletableFuture.supplyAsync(() -> 1000.0).thenApply(p -> p * 0.85).join()`.
  - *Подсказка 2:* Метод `.join()` блокирует текущий поток и возвращает итоговый `Double`.
- **Задание 073 (Этап 18 — Набор JUnit-тестов для `Account`):**
  - *Подсказка 1:* В `@BeforeEach` создавай свежий `account = new Account("Anna");`, чтобы тесты не влияли друг на друга.
  - *Подсказка 2:* Проверь `assertTrue(account.deposit(100))`, `assertFalse(account.deposit(-10))`, `assertFalse(account.withdraw(500))` и `assertEquals(100.0, account.getBalance())`.
- **Задание 074 (Этап 19 — SQL и безопасный поиск через JDBC):**
  - *Подсказка 1:* SQL: `"SELECT name FROM users WHERE age > ?"`.
  - *Подсказка 2:* Внутри `try (PreparedStatement ps = conn.prepareStatement(sql))` вызови `ps.setInt(1, minAge)` и читай строки через `while (rs.next())`.
- **Задание 075 (Этап 20 — Мини-API и `Dockerfile`):**
  - *Подсказка 1:* Повесь на класс `@RestController` и `@RequestMapping("/api/tasks")`.
  - *Подсказка 2:* В `Dockerfile` укажи базовый образ `FROM eclipse-temurin:17-jre`, скопируй `.jar` и задай `ENTRYPOINT ["java", "-jar", "app.jar"]`.

- **Задание 076 (Этап 21 — Поиск дубликатов за `O(n)`):** создай `Set<Integer> seen = new HashSet<>();`; если `!seen.add(x)` вернуло `false`, дубликат найден.
- **Задание 077 (Этап 21 — Шкала скидок на `TreeMap`):** метод `map.floorEntry(amount)` сразу возвращает ближайший порог `<= amount` за `O(log n)`.
- **Задание 078 (Этап 22 — LRU-кэш):** унаследуйся от `LinkedHashMap<K, V>(cap, 0.75f, true)` и переопредели `removeEldestEntry(eldest) -> size() > cap`.
- **Задание 079 (Этап 23 — Strategy без `if-else`):** положи лямбды в `Map<String, PaymentStrategy>` и вызывай `strategies.getOrDefault(type, ...).pay(amount)`.
- **Задание 080 (Этап 23 — Потокобезопасный `Builder`):** все поля `ServerConfig` сделай `private final`, а `Builder` пусть возвращает `new ServerConfig(this)` в методе `build()`.
- **Задание 081 (Этап 24 — Транзакция JDBC):** в `try` сделай `conn.setAutoCommit(false)`, оба `UPDATE` и `conn.commit()`, а в `catch` — `conn.rollback()`.
- **Задание 082 (Этап 24 — `@RestControllerAdvice`):** создай класс с `@RestControllerAdvice` и методом `@ExceptionHandler(IllegalArgumentException.class)`.
- **Задание 083 (Этап 25 — PECS копирование):** сигнатура `static <T> void copy(List<? super T> dest, List<? extends T> src)` и цикл `for (T item : src) dest.add(item);`.
- **Задание 084 (Этап 25 — `@Timed` и Reflection):** на классе `obj.getClass().getDeclaredMethods()`, если `m.isAnnotationPresent(Timed.class)` — замерь `System.nanoTime()` до и после `m.invoke(obj)`.
- **Задание 085 (Этап 25 — `StringBuilder` замер):** засеки `long t1 = System.nanoTime();` до и после каждого цикла из 20 000 склеек.
- **Задание 086 (Этап 26 — Producer–Consumer):** в цикле потребителя `while (true) { int v = q.take(); if (v == -1) break; sum += v; }`.
- **Задание 087 (Этап 26 — `CompletableFuture.allOf`):** вызови `CompletableFuture.allOf(f1, f2).join();` и оберни каждый future в `.exceptionally(ex -> "fallback")`.
- **Задание 088 (Этап 26 — `ConcurrentHashMap`):** `return cache.computeIfAbsent(n, k -> k * k);` — вычисление выполнится ровно один раз.
- **Задание 089 (Этап 27 — Сортировка и `partitioningBy`):** `Comparator.comparing(Item::category).thenComparing(Comparator.comparingDouble(Item::price).reversed())`.
- **Задание 090 (Этап 27 — Рефакторинг `Optional`):** замени `isPresent() + get()` на `opt.filter(Objects::nonNull).map(String::trim).orElse("default")`.
- **Задание 091 (Этап 28 — `HttpClient`):** в `try/catch` вызови `client.send(req, HttpResponse.BodyHandlers.ofString()).statusCode()`, при ошибке верни `-1`.
- **Задание 092 (Этап 28 — `Files.lines`):** `try (var s = Files.lines(path)) { return s.filter(l -> l.contains("ERROR")).count(); }`.
- **Задание 093 (Этап 29 — SOLID SRP и DIP):** вынеси сохранение в интерфейс `ReportWriter` и передавай его через конструктор класса `ReportService`.
- **Задание 094 (Этап 29 — Mock/Stub через лямбду):** `List<String> sent = new ArrayList<>(); OrderService s = new OrderService(msg -> sent.add(msg));`.
- **Задание 095 (Этап 30 — JWT Payload):** проверь `if (parts.length != 3) throw new IllegalArgumentException(...)` и декодируй `parts[1]`.
- **Задание 096 (Этап 30 — Чек-лист Middle):** проверь наличие `@RestControllerAdvice`, валидации DTO, логов и 4+ тестов JUnit 5.
- **Задание 097 (Этап 31 — Умный `Enum`):** объяви `private final double monthlyPrice;`, конструктор и метод `double total(int months) { return months == 12 ? monthlyPrice * 12 * 0.8 : monthlyPrice * months; }`.
- **Задание 098 (Этап 31 — Устранение N+1):** `SELECT o.id, u.name, o.total FROM orders o INNER JOIN users u ON o.user_id = u.id;`.
- **Задание 099 (Этап 32 — `@ParameterizedTest` и `Mockito`):** передай `Notifier mock = Mockito.mock(Notifier.class);` в конструктор `OrderService` и проверь `Mockito.verify(mock).send(Mockito.anyString());`.
- **Задание 100 (Этап 32 — Финальный аудит):** проверь каждый пункт чек-листа на своём проекте из `projects/web-budget-api`.
<!-- pagebreak -->

# Приложение Б. Карта навыков (Этапы 13–20)

| Этап | Конкретные навыки после прохождения |
| :--- | :--- |
| **Этап 13** | Использует `var`, Text Blocks (`"""`), `record`, `sealed`-классы и Pattern Matching в `instanceof`/`switch`. |
| **Этап 14** | Пишет лямбды для `Predicate`, `Function`, `Consumer`, `Supplier`, применяет `::` и защищает код через `Optional`. |
| **Этап 15** | Строит конвейеры Stream API (`filter`, `map`, `flatMap`, `distinct`, `sorted`, `groupingBy`, `toList`). |
| **Этап 16** | Работает с `LocalDate`, `LocalDateTime`, `DateTimeFormatter`, `Period` и проверяет форматы регулярными выражениями. |
| **Этап 17** | Запускает задачи в `ExecutorService`, предотвращает гонки через `AtomicInteger`/`synchronized`, знает `CompletableFuture` и Virtual Threads (Java 21+). |
| **Этап 18** | Понимает `pom.xml`/`build.gradle` и пишет модульные тесты на JUnit 5 (`@Test`, `@BeforeEach`, `assertEquals`, `assertThrows`). |
| **Этап 19** | Пишет базовые SQL-запросы (CRUD, `JOIN`) и безопасно выполняет их из Java через JDBC `PreparedStatement`. |
| **Этап 20** | Понимает архитектуру REST API в Spring Boot (`@RestController`, `@Service`, JPA) и умеет упаковать приложение в `Dockerfile`. |

<!-- pagebreak -->

# Приложение В. Шпаргалка по новым конструкциям и аннотациям

| Инструмент / Аннотация | Где используется | Зачем нужен |
| :--- | :--- | :--- |
| `var` | Локальные переменные | Сокращает дублирование длинного типа |
| `record` | Классы-данные (DTO) | Автоматически создаёт конструктор, геттеры, `equals`, `hashCode`, `toString` |
| `sealed` / `permits` | Иерархии классов | Разрешает наследование только явно указанным классам |
| `Optional<T>` | Возвращаемые значения | Делает возможное отсутствие значения явным (защита от `null`) |
| `.stream()` | Коллекции | Потоковая фильтрация, преобразование и группировка данных |
| `AtomicInteger` | Многопоточность | Безопасный счётчик без ручного `synchronized` |
| `@Test` / `@BeforeEach` | JUnit 5 | Отмечает автотест и метод подготовки перед каждым тестом |
| `PreparedStatement` | JDBC | Защита SQL-запросов от SQL-инъекций |
| `@RestController` / `@GetMapping` | Spring Boot | Создаёт HTTP-эндпоинты, возвращающие JSON |
| `Dockerfile` | Docker | Инструкция для сборки переносимого контейнера с приложением |

<!-- pagebreak -->

| `List<? extends T>` / `? super T` | PECS: чтение из Producer / запись в Consumer |
| `volatile` / `ConcurrentHashMap` | Видимость флага между потоками / потокобезопасная карта |
| `BlockingQueue` | Очередь Producer–Consumer (`put` / `take`) |
| `HttpClient.newHttpClient()` | Встроенный HTTP/2 клиент в Java 11–17 |
| `Files.lines(path)` | Ленивое построчное чтение больших файлов |
| `@RestControllerAdvice` | Глобальный перехватчик ошибок REST API |
| `EnumMap` / `EnumSet` | Быстрые коллекции на массивах для ключей-`enum` |
| `ObjectMapper` (Jackson) | Сериализация и разбор JSON в Java (`@JsonProperty`) |
| `HikariCP` / `N+1` | Пул соединений БД / лишние запросы в цикле |
| `@ParameterizedTest` / `Mockito` | Табличные тесты JUnit 5 и моки (`when` / `verify`) |

# Приложение Г. Эталонные решения к заданиям (Часть 2)

> **Совет.** Проверяй своё решение с эталонным только после самостоятельной попытки.

**Задание 064–065 (`record` и `sealed`):**
```java
record ProductCard(String name, double price, String currency) {
    ProductCard {
        if (name == null || name.isBlank() || price < 0)
            throw new IllegalArgumentException("Invalid product");
    }
    String toJson() {
        return """
                {"name": "%s", "price": %.2f, "currency": "%s"}
                """.formatted(name, price, currency);
    }
}

sealed interface Shape permits Circle, Rect {}
record Circle(double r) implements Shape {}
record Rect(double w, double h) implements Shape {}
```

**Задание 066–067 (`Predicate` и `Optional`):**
```java
static <T> List<T> filter(List<T> items, Predicate<T> rule) {
    List<T> out = new ArrayList<>();
    for (T x : items) if (rule.test(x)) out.add(x);
    return out;
}
static Optional<Double> findPrice(Map<String, Double> cat, String item) {
    return Optional.ofNullable(cat.get(item));
}
```

**Задание 068–069 (Stream API):**
```java
double sum = orders.stream().filter(Order::paid).mapToDouble(Order::total).sum();
List<String> vip = orders.stream()
        .filter(o -> o.total() > 500)
        .map(Order::customer).distinct().sorted().toList();
Map<String, Long> freq = Arrays.stream(text.toLowerCase().split("\\s+"))
        .collect(Collectors.groupingBy(w -> w, Collectors.counting()));
```

**Задание 070 (`LocalDate` и regex):**
```java
if (input.matches("\\d{2}\\.\\d{2}\\.\\d{4}")) {
    LocalDate d = LocalDate.parse(input, DateTimeFormatter.ofPattern("dd.MM.yyyy"));
    System.out.println("Deadline: " + d.plusDays(14));
    System.out.println("To NY: " + ChronoUnit.DAYS.between(
            d, LocalDate.of(d.getYear(), 12, 31)));
}
```

**Задание 071–072 (Многопоточность):**
```java
AtomicInteger safe = new AtomicInteger(0);
ExecutorService pool = Executors.newFixedThreadPool(4);
for (int i = 0; i < 10; i++) {
    pool.submit(() -> { for (int k = 0; k < 1000; k++) safe.incrementAndGet(); });
}
pool.shutdown();
pool.awaitTermination(5, TimeUnit.SECONDS);

double finalPrice = CompletableFuture.supplyAsync(() -> 1000.0)
        .thenApply(p -> p * 0.85).join();
```

**Задание 073–075 (JUnit, JDBC, Spring Boot + Docker):**
```java
@BeforeEach void setUp() { account = new Account("Anna"); }
@Test void depositAndWithdraw() {
    assertTrue(account.deposit(100));
    assertFalse(account.deposit(-5));
    assertFalse(account.withdraw(200));
    assertEquals(100.0, account.getBalance());
}
```
```java
List<String> findUsersOlderThan(Connection conn, int minAge) throws SQLException {
    List<String> res = new ArrayList<>();
    try (PreparedStatement ps = conn.prepareStatement(
            "SELECT name FROM users WHERE age > ?")) {
        ps.setInt(1, minAge);
        try (ResultSet rs = ps.executeQuery()) {
            while (rs.next()) res.add(rs.getString("name"));
        }
    }
    return res;
}
```
```java
@RestController
@RequestMapping("/api/tasks")
public class TaskController {
    record TaskItem(long id, String title, boolean done) {}
    @GetMapping public List<TaskItem> all() {
        return List.of(new TaskItem(1, "Learn Java", true));
    }
    @PostMapping public TaskItem add(@RequestBody TaskItem item) { return item; }
}
```

<!-- pagebreak -->

**Задание 076–078 (Алгоритмы и память):**

```java
// 076:
static boolean hasDuplicates(List<Integer> nums) {
    Set<Integer> seen = new HashSet<>();
    for (int x : nums) {
        if (!seen.add(x)) return true;
    }
    return false;
}

// 078:
class LruCache<K, V> extends LinkedHashMap<K, V> {
    private final int maxEntries;
    LruCache(int maxEntries) { super(maxEntries, 0.75f, true); this.maxEntries = maxEntries; }
    @Override
    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) { return size() > maxEntries; }
}
```

**Задание 079–082 (Паттерны и транзакции):**

```java
// 079:
@FunctionalInterface interface PaymentStrategy { void pay(double amount); }
Map<String, PaymentStrategy> ways = Map.of(
    "card", a -> System.out.println("Карта: " + a),
    "sbp",  a -> System.out.println("СБП: " + a)
);

// 081 (схема транзакции):
conn.setAutoCommit(false);
try (var ps1 = conn.prepareStatement("UPDATE acc SET bal = bal - ? WHERE id = ?");
     var ps2 = conn.prepareStatement("UPDATE acc SET bal = bal + ? WHERE id = ?")) {
    ps1.setDouble(1, amount); ps1.setLong(2, fromId); ps1.executeUpdate();
    ps2.setDouble(1, amount); ps2.setLong(2, toId);   ps2.executeUpdate();
    conn.commit();
} catch (Exception e) {
    conn.rollback();
    throw e;
}
```

**Задание 083–088 (PECS, Reflection, Concurrent):**

```java
// 083 (PECS):
static <T> void copy(List<? super T> dest, List<? extends T> src) {
    for (T item : src) dest.add(item);
}

// 086 (Producer-Consumer):
BlockingQueue<Integer> q = new ArrayBlockingQueue<>(4);
Thread prod = new Thread(() -> {
    try { for (int i = 1; i <= 5; i++) q.put(i); q.put(-1); } catch (InterruptedException ignored) {}
});
Thread cons = new Thread(() -> {
    try {
        int sum = 0;
        while (true) { int v = q.take(); if (v == -1) break; sum += v; }
        System.out.println("Сумма: " + sum);
    } catch (InterruptedException ignored) {}
});
prod.start(); cons.start(); prod.join(); cons.join();

// 088 (ConcurrentHashMap):
class SquareCache {
    private final Map<Integer, Integer> cache = new ConcurrentHashMap<>();
    int get(int n) { return cache.computeIfAbsent(n, k -> k * k); }
}
```

**Задание 089–095 (Stream, NIO.2, SOLID, JWT):**

```java
// 092 (Files.lines):
long errors;
try (var lines = Files.lines(Path.of("app.log"))) {
    errors = lines.filter(l -> l.contains("ERROR")).count();
}

// 095 (JWT Payload):
static String extractPayload(String jwt) {
    String[] parts = jwt.split("\\.");
    if (parts.length != 3) throw new IllegalArgumentException("Некорректный JWT");
    return new String(Base64.getUrlDecoder().decode(parts[1]), StandardCharsets.UTF_8);
}
```

**Задание 097–099 (`Enum`, SQL `JOIN`, `Mockito`):**

```java
// 097 (Умный Enum):
enum Tariff {
    FREE(0), PRO(490), TEAM(1490);
    private final double monthlyPrice;
    Tariff(double monthlyPrice) { this.monthlyPrice = monthlyPrice; }
    double calcTotal(int months) {
        double raw = monthlyPrice * months;
        return months == 12 ? raw * 0.8 : raw;
    }
}

// 098 (Один запрос вместо N+1):
String sql = "SELECT o.id, u.name, o.total FROM orders o INNER JOIN users u ON o.user_id = u.id";
```

# Приложение Д. Ключи к «Проверь себя» (Часть 2)

- **Этап 13:** 1) `var` нельзя использовать в полях класса, параметрах методов, возвращаемом типе и без начального значения (`var x;`). 2) Все поля `record` автоматически `final` (неизменяемые). 3) `sealed` разрешает наследоваться только явно перечисленным классам после `permits`.
- **Этап 14:** 1) `orElse(...)` вычисляет аргумент всегда, а `orElseGet(...)` вызывает лямбду только если `Optional` пуст. 2) В интерфейсе должен быть ровно один абстрактный метод. 3) `Optional` явно предупреждает вызывающий код, что результата может не быть, и даёт цепочки `.map(...).orElse(...)`.
- **Этапы 15–16:** 1) Объекты `LocalDate` неизменяемы — `plusDays` возвращает новый объект. 2) `Period.getDays()` возвращает только остаток дней сверх месяцев/лет, а `ChronoUnit.DAYS.between` — точное общее число дней. 3) Первый `\` экранирует слэш в Java-строке, чтобы regex получил `\.` (обычную точку, а не «любой символ»).
- **Этапы 17–18:** 1) `count++` состоит из трёх шагов (чтение, +1, запись), и потоки перезаписывают значения друг друга. 2) В `pom.xml` задаются зависимости (библиотеки), версия Java и правила сборки Maven. 3) `assertEquals` проверяет возвращённое значение, а `assertThrows` — что код бросил нужное исключение.
- **Этапы 19–20:** 1) Склейка открывает уязвимость SQL-инъекции (взлом базы через ввод пользователя). 2) `@RestController` отмечает класс, методы которого возвращают JSON по HTTP; `@RequestBody` превращает входной JSON в Java-объект. 3) Чтобы программа запускалась одинаково на любом сервере со своей версией Java и библиотеками.

<!-- pagebreak -->

# Приложение Е. Путь знаний (Этапы 13–20)

| Ступень | На что опирается из базы | Где применяется в реальных проектах |
| :--- | :--- | :--- |
| **Этап 13 (`var`, `record`, `sealed`)** | Классы, конструкторы и `equals` | Лаконичные модели данных (DTO) для ответов API |
| **Этап 14 (Lambda, `Optional`)** | Интерфейсы и защита от `null` | Чистая передача правил фильтрации и безопасный поиск |
| **Этап 15 (Stream API)** | Коллекции и лямбды | Преобразование и группировка данных в несколько строк |
| **Этап 16 (`java.time`, regex)** | Строки и работа с датами | Валидация форм, расчёт сроков и логов |
| **Этапы 17–18 (Потоки, Maven, JUnit)** | Методы, классы и сборка кода | Автоматическая проверка кода тестами и параллельные задачи |
| **Этапы 19–20 (SQL, Spring Boot, Docker)** | Модели данных, исключения, JSON | Полноценный веб-сервер с базой данных в переносимом контейнере |
