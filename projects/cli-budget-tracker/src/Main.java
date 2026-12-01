public class Main {
    public static void main(String[] args) {
        BudgetTracker tracker = new BudgetTracker();
        tracker.add(new Expense("Кофе", 250, "Еда"));
        tracker.add(new Expense("Обед", 620, "Еда"));
        tracker.add(new Expense("Метро", 130, "Транспорт"));

        System.out.println("Всего трат: " + tracker.total() + " руб.");
        tracker.byCategory().forEach((cat, sum) ->
            System.out.println("  " + cat + ": " + sum + " руб.")
        );
    }
}
