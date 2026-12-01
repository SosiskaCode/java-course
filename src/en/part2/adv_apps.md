<!-- pagebreak -->

# Appendix A. Tasks and Hints (Part 2)

> **Warning.** Below are hints for the advanced part tasks (`Task 064`–`Task 100`). Try solving each problem on your own for 10–15 minutes first.

- **Task 064 (Stage 13 — Product Card with `record` and Text Block):**
  - *Hint 1:* Add the `name == null || name.isBlank()` and `price < 0` checks inside the compact constructor `ProductCard { ... }`.
  - *Hint 2:* In `toJson()`, use a Text Block with `.formatted(name, price, currency)`.
- **Task 065 (Stage 13 — Shape Hierarchy with `sealed`):**
  - *Hint 1:* All `record` implementations are implicitly `final`, so they work directly with `sealed interface Shape permits Circle, Rect`.
  - *Hint 2:* In `describe(Shape s)`, check `if (s instanceof Circle c)` and `else if (s instanceof Rect r)`.
- **Task 066 (Stage 14 — Filtering a List with `Predicate`):**
  - *Hint 1:* Create an empty `List<T> out = new ArrayList<>();` and iterate with `for (T item : items)`.
  - *Hint 2:* If `rule.test(item)` returns `true`, add `item` to `out`.
- **Task 067 (Stage 14 — Safe `HashMap` Lookup with `Optional`):**
  - *Hint 1:* `return Optional.ofNullable(catalog.get(item));`.
  - *Hint 2:* In `main`: `findPrice(cat, "Coffee").map(p -> "Discounted price: " + (p * 0.9)).orElse("Product not found")`.
- **Task 068 (Stage 15 — Order Analytics with Stream API):**
  - *Hint 1:* Sum: `orders.stream().filter(Order::paid).mapToDouble(Order::total).sum()`.
  - *Hint 2:* Customers: `.filter(o -> o.total() > 500).map(Order::customer).distinct().sorted().toList()`.
- **Task 069 (Stage 15 — Frequency Dictionary in 3 Lines):**
  - *Hint 1:* Split text: `Arrays.stream(text.toLowerCase().split("\\s+"))`.
  - *Hint 2:* Collect: `.collect(Collectors.groupingBy(w -> w, Collectors.counting()))`.
- **Task 070 (Stage 16 — Deadline Calculator and Validator):**
  - *Hint 1:* Validate format via `input.matches("\\d{2}\\.\\d{2}\\.\\d{4}")`.
  - *Hint 2:* Parse: `LocalDate.parse(input, DateTimeFormatter.ofPattern("dd.MM.yyyy"))`; days until year-end: `ChronoUnit.DAYS.between(date, LocalDate.of(date.getYear(), 12, 31))`.
- **Task 071 (Stage 17 — Thread-Safe Counter):**
  - *Hint 1:* Create `AtomicInteger safe = new AtomicInteger(0);` and call `safe.incrementAndGet()` inside the 1,000-step loop.
  - *Hint 2:* After `pool.shutdown()`, be sure to wait for all tasks to finish via `pool.awaitTermination(5, TimeUnit.SECONDS)`.
- **Task 072 (Stage 17 — Asynchronous Chain with `CompletableFuture`):**
  - *Hint 1:* `CompletableFuture.supplyAsync(() -> 1000.0).thenApply(p -> p * 0.85).join()`.
  - *Hint 2:* `.join()` blocks the current thread and returns the final `Double`.
- **Task 073 (Stage 18 — JUnit Test Suite for `Account`):**
  - *Hint 1:* In `@BeforeEach`, create a fresh `account = new Account("Anna");` so tests don't affect each other.
  - *Hint 2:* Check `assertTrue(account.deposit(100))`, `assertFalse(account.deposit(-10))`, `assertFalse(account.withdraw(500))`, and `assertEquals(100.0, account.getBalance())`.
- **Task 074 (Stage 19 — SQL and Safe Lookup via JDBC):**
  - *Hint 1:* SQL: `"SELECT name FROM users WHERE age > ?"`.
  - *Hint 2:* Inside `try (PreparedStatement ps = conn.prepareStatement(sql))`, call `ps.setInt(1, minAge)` and read rows with `while (rs.next())`.
- **Task 075 (Stage 20 — Mini API and `Dockerfile`):**
  - *Hint 1:* Annotate the class with `@RestController` and `@RequestMapping("/api/tasks")`.
  - *Hint 2:* In `Dockerfile`, specify base image `FROM eclipse-temurin:17-jre`, copy the `.jar`, and set `ENTRYPOINT ["java", "-jar", "app.jar"]`.

- **Task 076 (Stage 21 — Finding Duplicates in `O(n)`):** create `Set<Integer> seen = new HashSet<>();`; if `!seen.add(x)` is true, a duplicate is found.
- **Task 077 (Stage 21 — Discount Tier Table with `TreeMap`):** `map.floorEntry(amount)` immediately returns the nearest threshold `<= amount` in `O(log n)`.
- **Task 078 (Stage 22 — LRU Cache):** extend `LinkedHashMap<K, V>(cap, 0.75f, true)` and override `removeEldestEntry(eldest) -> size() > cap`.
- **Task 079 (Stage 23 — Strategy Without `if-else`):** store lambdas in `Map<String, PaymentStrategy>` and call `strategies.getOrDefault(type, ...).pay(amount)`.
- **Task 080 (Stage 23 — Thread-Safe `Builder`):** make all fields of `ServerConfig` `private final`, and have `Builder.build()` return `new ServerConfig(this)`.
- **Task 081 (Stage 24 — JDBC Transaction):** in `try`, call `conn.setAutoCommit(false)`, both `UPDATE` statements, and `conn.commit()`; in `catch`, call `conn.rollback()`.
- **Task 082 (Stage 24 — `@RestControllerAdvice`):** create a class annotated with `@RestControllerAdvice` and a method annotated with `@ExceptionHandler(IllegalArgumentException.class)`.
- **Task 083 (Stage 25 — PECS Copy):** signature `static <T> void copy(List<? super T> dest, List<? extends T> src)` and loop `for (T item : src) dest.add(item);`.
- **Task 084 (Stage 25 — `@Timed` and Reflection):** iterate `obj.getClass().getDeclaredMethods()`; if `m.isAnnotationPresent(Timed.class)`, measure `System.nanoTime()` before and after `m.invoke(obj)`.
- **Task 085 (Stage 25 — `StringBuilder` Benchmark):** record `long t1 = System.nanoTime();` before and after each loop of 20,000 concatenations.
- **Task 086 (Stage 26 — Producer–Consumer):** in the consumer loop, `while (true) { int v = q.take(); if (v == -1) break; sum += v; }`.
- **Task 087 (Stage 26 — `CompletableFuture.allOf`):** call `CompletableFuture.allOf(f1, f2).join();` and wrap each future with `.exceptionally(ex -> "fallback")`.
- **Task 088 (Stage 26 — `ConcurrentHashMap`):** `return cache.computeIfAbsent(n, k -> k * k);` — the computation runs only once.
- **Task 089 (Stage 27 — Sorting and `partitioningBy`):** `Comparator.comparing(Item::category).thenComparing(Comparator.comparingDouble(Item::price).reversed())`.
- **Task 090 (Stage 27 — Refactoring `Optional`):** replace `isPresent() + get()` with `opt.filter(Objects::nonNull).map(String::trim).orElse("default")`.
- **Task 091 (Stage 28 — `HttpClient`):** inside `try/catch`, call `client.send(req, HttpResponse.BodyHandlers.ofString()).statusCode()`, returning `-1` on error.
- **Task 092 (Stage 28 — `Files.lines`):** `try (var s = Files.lines(path)) { return s.filter(l -> l.contains("ERROR")).count(); }`.
- **Task 093 (Stage 29 — SOLID SRP and DIP):** extract persistence into a `ReportWriter` interface and pass it through the `ReportService` constructor.
- **Task 094 (Stage 29 — Mock/Stub via Lambda):** `List<String> sent = new ArrayList<>(); OrderService s = new OrderService(msg -> sent.add(msg));`.
- **Task 095 (Stage 30 — JWT Payload):** check `if (parts.length != 3) throw new IllegalArgumentException(...)` and decode `parts[1]`.
- **Task 096 (Stage 30 — Middle Checklist):** verify `@RestControllerAdvice`, DTO validation, logging, and 4+ JUnit 5 tests.
- **Task 097 (Stage 31 — Smart `Enum`):** declare `private final double monthlyPrice;`, a constructor, and `double total(int months) { return months == 12 ? monthlyPrice * 12 * 0.8 : monthlyPrice * months; }`.
- **Task 098 (Stage 31 — Eliminating N+1):** `SELECT o.id, u.name, o.total FROM orders o INNER JOIN users u ON o.user_id = u.id;`.
- **Task 099 (Stage 32 — `@ParameterizedTest` and `Mockito`):** pass `Notifier mock = Mockito.mock(Notifier.class);` into `OrderService` and assert `Mockito.verify(mock).send(Mockito.anyString());`.
- **Task 100 (Stage 32 — Final Audit):** check every checklist item against your project in `projects/web-budget-api`.
<!-- pagebreak -->

# Appendix B. Skills Map (Stages 13–32)

| Stage | Concrete Skills After Completion |
| :--- | :--- |
| **Stage 13** | Uses `var`, Text Blocks (`"""`), `record`, `sealed` classes, and Pattern Matching in `instanceof`/`switch`. |
| **Stage 14** | Writes lambdas for `Predicate`, `Function`, `Consumer`, `Supplier`, uses `::`, and guards code with `Optional`. |
| **Stage 15** | Builds Stream API pipelines (`filter`, `map`, `flatMap`, `distinct`, `sorted`, `groupingBy`, `toList`). |
| **Stage 16** | Works with `LocalDate`, `LocalDateTime`, `DateTimeFormatter`, `Period`, and validates formats with regular expressions. |
| **Stage 17** | Runs tasks in `ExecutorService`, prevents races with `AtomicInteger`/`synchronized`, knows `CompletableFuture` and Virtual Threads (Java 21+). |
| **Stage 18** | Understands `pom.xml`/`build.gradle` and writes unit tests with JUnit 5 (`@Test`, `@BeforeEach`, `assertEquals`, `assertThrows`). |
| **Stage 19** | Writes basic SQL queries (CRUD, `JOIN`) and executes them safely from Java via JDBC `PreparedStatement`. |
| **Stage 20** | Understands REST API architecture in Spring Boot (`@RestController`, `@Service`, JPA) and can package an app in a `Dockerfile`. |

<!-- pagebreak -->

# Appendix C. Cheat Sheet for New Constructs and Annotations

| Construct / Annotation | Where Used | Purpose |
| :--- | :--- | :--- |
| `var` | Local variables | Reduces repetition of long type names |
| `record` | Data classes (DTO) | Automatically generates constructor, getters, `equals`, `hashCode`, `toString` |
| `sealed` / `permits` | Class hierarchies | Restricts inheritance to explicitly listed classes |
| `Optional<T>` | Return values | Makes potential absence explicit (protects against `null`) |
| `.stream()` | Collections | Stream filtering, transformation, and grouping of data |
| `AtomicInteger` | Multithreading | Thread-safe counter without manual `synchronized` |
| `@Test` / `@BeforeEach` | JUnit 5 | Marks an automated test and a setup method run before each test |
| `PreparedStatement` | JDBC | Protects SQL queries from SQL injection |
| `@RestController` / `@GetMapping` | Spring Boot | Creates HTTP endpoints returning JSON |
| `Dockerfile` | Docker | Instructions for building a portable application container |

<!-- pagebreak -->

| `List<? extends T>` / `? super T` | PECS: reading from Producer / writing to Consumer |
| `volatile` / `ConcurrentHashMap` | Cross-thread flag visibility / thread-safe map |
| `BlockingQueue` | Producer–Consumer queue (`put` / `take`) |
| `HttpClient.newHttpClient()` | Built-in HTTP/2 client in Java 11–17 |
| `Files.lines(path)` | Lazy line-by-line reading of large files |
| `@RestControllerAdvice` | Global REST API error handler |
| `EnumMap` / `EnumSet` | Fast array-backed collections for `enum` keys |
| `ObjectMapper` (Jackson) | JSON serialization and parsing in Java (`@JsonProperty`) |
| `HikariCP` / `N+1` | DB connection pool / redundant queries in a loop |
| `@ParameterizedTest` / `Mockito` | JUnit 5 data-driven tests and mocks (`when` / `verify`) |

# Appendix D. Reference Solutions (Part 2)

> **Tip.** Compare your solution against the reference only after trying it yourself.

**Tasks 064–065 (`record` and `sealed`):**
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

**Tasks 066–067 (`Predicate` and `Optional`):**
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

**Tasks 068–069 (Stream API):**
```java
double sum = orders.stream().filter(Order::paid).mapToDouble(Order::total).sum();
List<String> vip = orders.stream()
        .filter(o -> o.total() > 500)
        .map(Order::customer).distinct().sorted().toList();
Map<String, Long> freq = Arrays.stream(text.toLowerCase().split("\\s+"))
        .collect(Collectors.groupingBy(w -> w, Collectors.counting()));
```

**Task 070 (`LocalDate` and regex):**
```java
if (input.matches("\\d{2}\\.\\d{2}\\.\\d{4}")) {
    LocalDate d = LocalDate.parse(input, DateTimeFormatter.ofPattern("dd.MM.yyyy"));
    System.out.println("Deadline: " + d.plusDays(14));
    System.out.println("To NY: " + ChronoUnit.DAYS.between(
            d, LocalDate.of(d.getYear(), 12, 31)));
}
```

**Tasks 071–072 (Multithreading):**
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

**Tasks 073–075 (JUnit, JDBC, Spring Boot + Docker):**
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

**Tasks 076–078 (Algorithms and Memory):**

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

**Tasks 079–082 (Patterns and Transactions):**

```java
// 079:
@FunctionalInterface interface PaymentStrategy { void pay(double amount); }
Map<String, PaymentStrategy> ways = Map.of(
    "card", a -> System.out.println("Card: " + a),
    "sbp",  a -> System.out.println("Instant Pay: " + a)
);

// 081 (transaction flow):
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

**Tasks 083–088 (PECS, Reflection, Concurrent):**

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
        System.out.println("Sum: " + sum);
    } catch (InterruptedException ignored) {}
});
prod.start(); cons.start(); prod.join(); cons.join();

// 088 (ConcurrentHashMap):
class SquareCache {
    private final Map<Integer, Integer> cache = new ConcurrentHashMap<>();
    int get(int n) { return cache.computeIfAbsent(n, k -> k * k); }
}
```

**Tasks 089–095 (Stream, NIO.2, SOLID, JWT):**

```java
// 092 (Files.lines):
long errors;
try (var lines = Files.lines(Path.of("app.log"))) {
    errors = lines.filter(l -> l.contains("ERROR")).count();
}

// 095 (JWT Payload):
static String extractPayload(String jwt) {
    String[] parts = jwt.split("\\.");
    if (parts.length != 3) throw new IllegalArgumentException("Invalid JWT");
    return new String(Base64.getUrlDecoder().decode(parts[1]), StandardCharsets.UTF_8);
}
```

**Tasks 097–099 (`Enum`, SQL `JOIN`, `Mockito`):**

```java
// 097 (Smart Enum):
enum Tariff {
    FREE(0), PRO(490), TEAM(1490);
    private final double monthlyPrice;
    Tariff(double monthlyPrice) { this.monthlyPrice = monthlyPrice; }
    double calcTotal(int months) {
        double raw = monthlyPrice * months;
        return months == 12 ? raw * 0.8 : raw;
    }
}

// 098 (Single query instead of N+1):
String sql = "SELECT o.id, u.name, o.total FROM orders o INNER JOIN users u ON o.user_id = u.id";
```

# Appendix E. Answer Keys for "Check Yourself" (Part 2)

- **Stage 13:** 1) `var` cannot be used in class fields, method parameters, return types, or without an initial value (`var x;`). 2) All `record` fields are automatically `final` (immutable). 3) `sealed` restricts inheritance to only the classes explicitly listed after `permits`.
- **Stage 14:** 1) `orElse(...)` always evaluates its argument, whereas `orElseGet(...)` invokes the lambda only if the `Optional` is empty. 2) The interface must have exactly one abstract method. 3) `Optional` explicitly warns callers that a result may be absent and provides `.map(...).orElse(...)` chaining.
- **Stages 15–16:** 1) `LocalDate` objects are immutable — `plusDays` returns a new object. 2) `Period.getDays()` returns only the remaining days beyond months/years, whereas `ChronoUnit.DAYS.between` returns the exact total number of days. 3) The first `\` escapes the backslash in the Java string so the regex engine receives `\.` (a literal dot rather than "any character").
- **Stages 17–18:** 1) `count++` consists of three steps (read, +1, write), so threads overwrite each other's updates. 2) `pom.xml` defines dependencies (libraries), Java version, and Maven build rules. 3) `assertEquals` checks the returned value, while `assertThrows` checks that the code threw the expected exception.
- **Stages 19–20:** 1) String concatenation opens a SQL injection vulnerability (database compromise via user input). 2) `@RestController` marks a class whose methods return JSON over HTTP; `@RequestBody` converts incoming JSON into a Java object. 3) So the application runs identically on any server with its own Java version and libraries.

<!-- pagebreak -->

# Appendix F. Knowledge Path (Stages 13–32)

| Stage | Foundation It Builds On | Real-World Project Application |
| :--- | :--- | :--- |
| **Stage 13 (`var`, `record`, `sealed`)** | Classes, constructors, and `equals` | Concise data models (DTOs) for API responses |
| **Stage 14 (Lambda, `Optional`)** | Interfaces and `null` safety | Clean passing of filtering rules and safe lookups |
| **Stage 15 (Stream API)** | Collections and lambdas | Transforming and grouping data in a few lines |
| **Stage 16 (`java.time`, regex)** | Strings and date handling | Form validation, deadline calculations, and log parsing |
| **Stages 17–18 (Threads, Maven, JUnit)** | Methods, classes, and code builds | Automated test verification and parallel tasks |
| **Stages 19–20 (SQL, Spring Boot, Docker)** | Data models, exceptions, JSON | Full-featured web server with a database in a portable container |
