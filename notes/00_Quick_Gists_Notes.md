# Quick Gists Hub & Revision Notes

> **Purpose:** Your personal quick-reference gists, organized cleanly under **Notes** for rapid pre-interview revision—polished into crisp, interview-ready English with runnable C#, T-SQL, and Angular examples.

---

## 📑 Notes Index (Topic Pages)

| Note Page | Topic Scope | Source Gist | Quick Focus |
| :--- | :--- | :--- | :--- |
| [01. C# OOP, SOLID & Design Patterns](01_CSharp_OOP_Design_Patterns.md) | Abstract Class vs. Interface, Unit Testing, Constructors & Chaining, Thread-Safe Singleton & Enterprise Patterns, Static Classes, OOP, SOLID | [`C# 1`](https://gist.github.com/ubermachine/bd0e70be14798e07613d3ef793feaed0) | Core OOP + clean patterns & code |
| [02. C# Delegates & Dependency Injection](02_CSharp_Delegates_And_DI.md) | Custom Delegates, `Action`, `Func`, `Predicate<T>`, Constructor vs. Property vs. Method Injection, .NET DI Lifetimes | [`Advanced c#`](https://gist.github.com/ubermachine/52f41999c54db20955c413e37e9caa12) & [`.net tc`](https://gist.github.com/ubermachine/a61c537c5c238a3850186719d6dc590f) | Functional callbacks + loose coupling |
| [03. SQL Server, Statistics & Indexes](03_SQL_Server_Quick_Notes.md) | SQL Server & ADO.NET, Stored Procedure Tuning, Table/Index/Query Statistics, CTEs, Normalization, Clustered vs. Non-Clustered Indexes | [`SQL 1`](https://gist.github.com/ubermachine/27ed98e121c17d342c908b4895e94023) | Query optimizer + T-SQL snippets |
| [04. Angular Directives & Async RxJS](04_Angular_Quick_Notes.md) | Component, Structural & Attribute Directives (`@if`/`@for` + `*ngIf`), Custom `[appHighlight]` Directive, Promises vs. Observables | [`Angular 1`](https://gist.github.com/ubermachine/743bc31a84bab82e8ace0874009e7e2f) | Custom directives + RxJS patterns |
| [05. Coding Practice & DSA Patterns (C#)](05_Coding_Practice_DSA_Guide.md) | Arrays & Strings, Searching & Sorting, Linked Lists, Stacks & Queues, Backtracking, Dynamic Programming, Graphs | [`Coding Practice`](https://gist.github.com/ubermachine/b8899fe890f6cffe8b29ba9d053ca6c2) | Live-coding checklist + C# templates |
| [06. System Architecture & SDLC](06_System_Architecture_SDLC_Notes.md) | 8 SDLC Phases, Architecture & Non-Functional Requirements, Production CI/CD Flow | [`System Architech`](https://gist.github.com/ubermachine/cc66b661e5b41e1a0d5f8784a55702a1) | Delivery lifecycle + architecture flow |

---

## ⚡ 60-Second Rapid Recall (Before Entering the Interview)

### Backend & C#
* **Abstract Class vs. Interface:** Use an **abstract class** for shared state, fields, and an *"is-a"* hierarchy; use an **interface** for capabilities and contracts (*"can-do"*). Since **C# 8 (.NET Core 3.0+)**, interfaces support default method implementations—though they still cannot hold instance fields.
* **Delegates:** `Action` returns `void` (0–16 inputs); `Func` returns a value (last generic type argument is the return type); `Predicate<T>` takes one `T` and returns `bool` (use `Func<T1, T2, bool>` for multiple inputs).
* **Dependency Injection:** Always prefer **Constructor Injection** so required dependencies are explicit and immutable (`private readonly`). Avoid Property Injection unless a dependency is genuinely optional.
* **Singleton Pattern:** Never use an unsynchronized `if (_instance == null)` check in multithreaded C# code—use `Lazy<T>` (thread-safe by default) or let the `.NET` DI container manage `AddSingleton<T>()`.

### SQL Server
* **Table & Index Statistics:** SQL Server stores row counts, column histograms (up to 200 steps), and density vectors so the optimizer estimates cardinality accurately and picks **Index Seek** vs. **Scan** and **Nested Loops** vs. **Hash Match**.
* **Clustered vs. Non-Clustered:** Only **1 clustered index** per table (its leaf level *is* the data rows, physically ordered by key). Up to **999 non-clustered indexes** hold sorted keys plus row locators (or `INCLUDE` columns to prevent Key Lookups).

### Angular & Coding / SDLC
* **Directives:** Component (has a template), Structural (changes DOM layout—prefer `@if`/`@for` in Angular 17+ or legacy `*ngIf`/`*ngFor`), and Attribute (changes behavior/appearance—e.g. custom `[appHighlight]` using `ElementRef` + `Renderer2`).
* **Promises vs. Observables:** Promises are eager, single-value, and non-cancellable; Observables are lazy, multi-value streams that support RxJS operators (`switchMap`, `debounceTime`) and clean cancellation.
* **DSA Mindset:** Recognize the underlying pattern first—Two Pointers / Sliding Window / Dictionary for arrays, Slow & Fast pointers for cycles, Stack for matching/monotone problems, Memoization for overlapping DP subproblems, BFS for shortest unweighted paths.
