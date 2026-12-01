import java.util.*;

public class BudgetTracker {
    private final List<Expense> items = new ArrayList<>();

    public void add(Expense e) {
        items.add(e);
    }

    public double total() {
        double sum = 0;
        for (Expense e : items) sum += e.getAmount();
        return sum;
    }

    public Map<String, Double> byCategory() {
        Map<String, Double> map = new LinkedHashMap<>();
        for (Expense e : items) {
            map.merge(e.getCategory(), e.getAmount(), Double::sum);
        }
        return map;
    }

    public List<Expense> getAll() {
        return Collections.unmodifiableList(items);
    }
}
