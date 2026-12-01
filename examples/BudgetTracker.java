import java.util.ArrayList;
import java.util.List;

public class BudgetTracker {
    static class Expense {
        String title;
        double amount;

        Expense(String title, double amount) {
            this.title = title;
            this.amount = amount;
        }
    }

    public static void main(String[] args) {
        List<Expense> expenses = new ArrayList<>();
        expenses.add(new Expense("Кофе", 250));
        expenses.add(new Expense("Обед", 620));
        expenses.add(new Expense("Транспорт", 130));

        double total = 0;
        for (Expense e : expenses) {
            total += e.amount;
            System.out.println(e.title + ": " + e.amount + " руб.");
        }
        System.out.println("Итого: " + total + " руб.");
    }
}
