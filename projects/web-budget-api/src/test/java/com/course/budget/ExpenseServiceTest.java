package com.course.budget;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class ExpenseServiceTest {
    @Test
    void groupsExpensesByCategory() {
        ExpenseService service = new ExpenseService();
        service.add("Кофе", 250, "Еда");
        service.add("Обед", 550, "Еда");
        service.add("Такси", 400, "Транспорт");

        var summary = service.summaryByCategory();
        assertEquals(800.0, summary.get("Еда"));
        assertEquals(400.0, summary.get("Транспорт"));
    }

    @Test
    void rejectsNonPositiveAmount() {
        ExpenseService service = new ExpenseService();
        assertThrows(IllegalArgumentException.class, () ->
            service.add("Ошибка", -10, "Еда")
        );
    }
}
