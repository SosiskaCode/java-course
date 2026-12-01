public class Expense {
    private final String title;
    private final double amount;
    private final String category;

    public Expense(String title, double amount, String category) {
        if (amount <= 0) throw new IllegalArgumentException("Сумма должна быть больше 0");
        this.title = title;
        this.amount = amount;
        this.category = category;
    }

    public String getTitle() { return title; }
    public double getAmount() { return amount; }
    public String getCategory() { return category; }

    public String toCsvLine() {
        return title + ";" + amount + ";" + category;
    }

    public static Expense fromCsvLine(String line) {
        String[] parts = line.split(";");
        return new Expense(parts[0], Double.parseDouble(parts[1]), parts[2]);
    }
}
