package com.course.budget;

import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/expenses")
public class ExpenseController {
    private final ExpenseService service;

    public ExpenseController(ExpenseService service) {
        this.service = service;
    }

    @GetMapping
    public List<Expense> list() {
        return service.findAll();
    }

    @GetMapping("/summary")
    public Map<String, Double> summary() {
        return service.summaryByCategory();
    }

    @PostMapping
    public Expense create(@RequestBody Expense req) {
        return service.add(req.title(), req.amount(), req.category());
    }
}
