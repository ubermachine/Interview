# Quick Gists Hub & Revision Notes

> **Purpose:** Your original quick-reference gists, organized into topic pages under **Notes**—keeping your own clear, direct wording with typos fixed and practical code examples added.

---

## 📑 Notes Index (Topic Pages)

| Note Page | Topics Covered | Original Gist |
| :--- | :--- | :--- |
| [01. C# OOP, SOLID & Design Patterns](01_CSharp_OOP_Design_Patterns.md) | Abstract Class vs. Interface, Unit Test Libraries, Constructor & Chaining, Design Patterns, Static Class, OOP, SOLID | [`C# 1`](https://gist.github.com/ubermachine/bd0e70be14798e07613d3ef793feaed0) |
| [02. C# Delegates & Dependency Injection](02_CSharp_Delegates_And_DI.md) | Delegates (`Custom`, `Action`, `Func`, `Predicate<T>`), Dependency Injection (Constructor, Property, Method) | [`Advanced c#`](https://gist.github.com/ubermachine/52f41999c54db20955c413e37e9caa12) & [`.net tc`](https://gist.github.com/ubermachine/a61c537c5c238a3850186719d6dc590f) |
| [03. SQL Server, Statistics & Indexes](03_SQL_Server_Quick_Notes.md) | Database & ADO.NET, Stored Procedure Optimization, Table/Index/Query Statistics, CTE, Stored Procedure, Normalization, Clustered vs. Non-Clustered Index | [`SQL 1`](https://gist.github.com/ubermachine/27ed98e121c17d342c908b4895e94023) |
| [04. Angular Directives & Async RxJS](04_Angular_Quick_Notes.md) | Component, Structural & Attribute Directives, Custom `HighlightDirective`, Promises vs. Observables | [`Angular 1`](https://gist.github.com/ubermachine/743bc31a84bab82e8ace0874009e7e2f) |
| [05. Coding Practice & DSA Patterns (C#)](05_Coding_Practice_DSA_Guide.md) | Arrays & Strings, Searching & Sorting, Linked Lists, Stacks & Queues, Recursion & Backtracking, Dynamic Programming, Graphs | [`Coding Practice`](https://gist.github.com/ubermachine/b8899fe890f6cffe8b29ba9d053ca6c2) |
| [06. System Architecture & SDLC](06_System_Architecture_SDLC_Notes.md) | 8 SDLC Phases (Elicitation through Maintenance) & ASP.NET Core Deployment Health Checks | [`System Architech`](https://gist.github.com/ubermachine/cc66b661e5b41e1a0d5f8784a55702a1) |

---

## ⚡ Quick Gist Summary (Last-Minute Scan)

* **Abstract Class vs. Interface:** An **abstract class** cannot be instantiated directly and can contain both abstract and concrete methods (defines a common base structure and supports code reuse). An **interface** is a contract defining what a class must do/have (and starting with C# 8 / .NET Core 3.0+, default method implementations are allowed).
* **Delegates:** A delegate is a type-safe pointer to a function—`Action` returns nothing, `Func` returns a value (the last type is the return type), and `Predicate<T>` takes one argument and returns `bool`.
* **Dependency Injection:** Dependencies are injected into a class instead of created inside it—use **Constructor Injection** by default, **Property Injection** only for optional dependencies, and **Method Injection** sparingly.
* **SQL Server:** Optimize stored procedures using indexes and updating statistics; check **Table**, **Index**, and **Query Execution** statistics; use **CTEs** for readable temporary result sets; remember a table can have only **one clustered index** (the data rows themselves) and multiple **non-clustered indexes**.
* **Angular:** Component, Structural (`*ngIf`/`*ngFor` or `@if`/`@for`), and Attribute (`ngStyle`/`ngClass`) directives; use **Promises** for simple one-time async operations and **Observables** for complex or continuous async streams.
