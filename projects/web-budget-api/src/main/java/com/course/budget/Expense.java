package com.course.budget;

public record Expense(long id, String title, double amount, String category) {
    public Expense {
        if (amount <= 0) throw new IllegalArgumentException("Сумма должна быть > 0");
    }
}
