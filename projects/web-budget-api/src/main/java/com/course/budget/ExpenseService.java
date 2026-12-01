package com.course.budget;

import org.springframework.stereotype.Service;
import java.util.*;
import java.util.concurrent.atomic.AtomicLong;
import java.util.stream.Collectors;

@Service
public class ExpenseService {
    private final List<Expense> storage = new ArrayList<>();
    private final AtomicLong seq = new AtomicLong(1);

    public Expense add(String title, double amount, String category) {
        Expense item = new Expense(seq.getAndIncrement(), title, amount, category);
        storage.add(item);
        return item;
    }

    public List<Expense> findAll() {
        return List.copyOf(storage);
    }

    public Map<String, Double> summaryByCategory() {
        return storage.stream()
            .collect(Collectors.groupingBy(
                Expense::category,
                Collectors.summingDouble(Expense::amount)
            ));
    }
}
