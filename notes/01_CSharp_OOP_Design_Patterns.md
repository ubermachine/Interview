# 01. C# OOP, SOLID & Design Patterns

> **Source Gist:** [`C# 1`](https://gist.github.com/ubermachine/bd0e70be14798e07613d3ef793feaed0)

---

## 1. Abstract Class vs. Interface

### What is an Abstract Class and why is it used?
An **abstract class** is a class that cannot be instantiated directly (`new`), and it can contain both `abstract` and concrete methods. It is used to define a common structure or base class, enforce rules, provide default behavior, and support code reuse.

### What is an Interface?
An **interface** is a contract that defines what a class must do or have. A class can inherit only one base class, but it can implement multiple interfaces. *(Starting with C# 8 / .NET Core 3.0+, default method implementations can also be added inside an interface, though interfaces still cannot hold instance fields.)*

```csharp
public interface INotifiable
{
    void SendReceipt(string recipient);

    // Default implementation (supported since C# 8+)
    void LogAudit(string message) => Console.WriteLine($"Audit: {message}");
}

public abstract class PaymentProcessor
{
    public abstract bool Process(decimal amount);

    // Default concrete behavior shared by subclasses
    public void PrintStatus() => Console.WriteLine("Processing payment...");
}

public class UpiProcessor : PaymentProcessor, INotifiable
{
    public override bool Process(decimal amount) => amount > 0;
    public void SendReceipt(string recipient) => Console.WriteLine($"Sent to {recipient}");
}
```

---

## 2. Unit Testing Libraries in C#

Common libraries to write unit test cases in C# are **xUnit**, **NUnit**, and **MSTest** (often used with **Moq** or **NSubstitute** for mocking).

```csharp
using Xunit;

public class MathTests
{
    [Theory]
    [InlineData(2, 3, 5)]
    [InlineData(10, 5, 15)]
    public void Add_ReturnsExpectedSum(int a, int b, int expected)
    {
        Assert.Equal(expected, a + b);
    }
}
```

---

## 3. Constructor & Constructor Chaining

### What is a Constructor?
A **constructor** is a special method in a class that is automatically called when an object of that class is created. Constructors have the same name as the class they belong to, have no return type, and are used to initialize the object's state. Constructors can be parameterized or parameterless (default).

### What is Constructor Chaining?
**Constructor chaining** is a technique where one constructor calls another constructor within the same class or in the base class. This is useful for reusing initialization logic and avoiding code duplication:
* Use **`this(...)`** to call another constructor in the **same class**.
* Use **`base(...)`** to call a constructor in the **base class**.

```csharp
public class Person
{
    private string _name;
    private int _age;

    // Primary constructor
    public Person(string name, int age)
    {
        _name = name;
        _age = age;
    }

    // Secondary constructor (chains to the primary constructor)
    public Person(string name) : this(name, 0) { }

    // Another secondary constructor (chains to the primary constructor)
    public Person() : this("Unknown", 0) { }

    public void Display() => Console.WriteLine($"Name: {_name}, Age: {_age}");
}

public class Employee : Person
{
    public string Department { get; }

    // Calls the base class constructor using `base`
    public Employee(string name, int age, string department) : base(name, age)
    {
        Department = department;
    }
}
```

---

## 4. Design Patterns Used in Production

### Singleton Pattern
The **Singleton** pattern ensures a class has only one instance and provides a global point of access to it.
*(In multi-threaded C# code, avoid an unsynchronized `if (_instance == null)` check—use `Lazy<T>` or `AddSingleton<T>()` in DI so two threads cannot create duplicate instances.)*

```csharp
public sealed class Singleton
{
    // Private constructor prevents instantiation from outside
    private Singleton() { }

    // Thread-safe lazy initialization
    private static readonly Lazy<Singleton> _lazy = new(() => new Singleton());

    public static Singleton Instance => _lazy.Value;

    public void ShowMessage() => Console.WriteLine("Singleton instance method called!");
}
```

### Patterns I Have Used
* **Repository Pattern** — to abstract data access logic and keep the application loosely coupled from Entity Framework / SQL.
* **Unit of Work** — for managing transactions across multiple repositories in a single business operation.
* **Dependency Injection (DI)** — heavily used in ASP.NET Core for loose coupling and testability.
* **Factory Pattern** — when object creation becomes complex or depends on runtime conditions.
* **Strategy Pattern** — for dynamically switching business logic, like payment processing or validation rules.
* **Singleton Pattern** — for shared services like caching or configuration managers where only one instance is needed.
* **Mediator / CQRS** — used in scalable APIs to separate read and write operations and reduce tight coupling between layers.
* **Observer Pattern** — in event-driven scenarios using messaging systems or domain events.
* **Adapter Pattern** — while integrating third-party banking APIs where external contracts differ from internal models.
* **Builder Pattern** — for constructing complex request/response objects step by step.

> In most enterprise applications, I focus more on applying **SOLID** principles and keeping the architecture maintainable rather than using patterns just for the sake of it.

```csharp
// Strategy + Factory example: switch discount rule at runtime without if/else chains
public interface IDiscountStrategy { decimal Apply(decimal amount); }
public class VipDiscount : IDiscountStrategy { public decimal Apply(decimal amount) => amount * 0.85m; }
public class RegularDiscount : IDiscountStrategy { public decimal Apply(decimal amount) => amount * 0.95m; }

public static class DiscountFactory
{
    public static IDiscountStrategy GetStrategy(string tier) =>
        tier == "VIP" ? new VipDiscount() : new RegularDiscount();
}
```

---

## 5. Static Class

A **static class** in C# is a class that cannot be instantiated or inherited, and it can contain only static members (methods, properties, fields). It is useful when you want to group utility methods that do not depend on object state, and for writing **extension methods**.
* **No instances:** You cannot create an object of a static class using `new`.
* **All members must be static:** Every member inside the class must be declared `static`.
* **Cannot be inherited:** Static classes cannot be used as a base class.
* **Memory efficiency:** Loaded once into memory by the CLR when first referenced.

```csharp
public static class MathUtility
{
    public static int Add(int a, int b) => a + b;
    public static int Multiply(int a, int b) => a * b;
}

// Usage: call directly on the class name, no `new` needed
int sum = MathUtility.Add(5, 3);
int product = MathUtility.Multiply(4, 2);
```

---

## 6. OOP Concepts

Object-Oriented Programming (OOP) is a programming paradigm built around four core pillars plus classes and objects:
* **Classes & Objects:** A class is the blueprint of an object, and an object is an instance of a class.
* **Encapsulation:** Protecting internal details using access modifiers (`private`, `protected`, `public`) and exposing controlled methods or properties.
* **Inheritance:** Reusing code from another class (`child : parent`).
* **Polymorphism:** Same method name showing different behavior (compile-time method overloading or runtime `virtual`/`override`).
* **Abstraction:** Hiding complexity and showing only relevant details, done using interfaces (which define contracts) or abstract classes.

```csharp
public abstract class Account
{
    private decimal _balance; // Encapsulation
    public decimal Balance => _balance;

    protected void Deposit(decimal amount) => _balance += amount;
    public abstract decimal GetInterest(); // Abstraction
}

public class SavingsAccount : Account // Inheritance
{
    public SavingsAccount(decimal initial) => Deposit(initial);
    public override decimal GetInterest() => Balance * 0.04m; // Polymorphism
}
```

---

## 7. SOLID Principles

* **S — Single Responsibility Principle (SRP):** A class should have only one reason to change (one focused job).
* **O — Open/Closed Principle (OCP):** Classes should be open for extension, closed for modification.
* **L — Liskov Substitution Principle (LSP):** A child class should be substitutable for its parent class without breaking expected behavior.
* **I — Interface Segregation Principle (ISP):** Keep interfaces small and specific rather than forcing classes to implement unused methods.
* **D — Dependency Inversion Principle (DIP):** High-level modules should depend on abstractions (`interface`), not concrete implementations.

```csharp
// Dependency Inversion + Interface Segregation example
public interface IEmailService
{
    void Send(string to, string subject);
}

public class NotificationManager(IEmailService emailService)
{
    public void NotifyUser(string email) => emailService.Send(email, "Welcome!");
}
```

---

## 8. Value Types, Reference Types, Boxing & Unboxing

* **What is a Value Type?** A type (`int`, `double`, `bool`, `struct`, `enum`) that stores its actual data directly (typically on the stack or inline inside an object) and copies the value on assignment.
* **What is a Reference Type?** A type (`class`, `string`, `interface`, arrays) allocated on the managed heap where the variable holds a reference (memory pointer) to the object.
* **What is Boxing and Unboxing?** **Boxing** is converting a value type into an `object` (or interface) by wrapping it on the managed heap—causing extra memory allocation and GC pressure. **Unboxing** is extracting the original value type back via an explicit cast (and throws `InvalidCastException` if the exact underlying type does not match).

```csharp
int myInt = 42;
object boxed = myInt;      // Boxing (allocates on heap)
int unboxed = (int)boxed;  // Unboxing (must match original type)
// double bad = (double)boxed; // Throws InvalidCastException
```

---

## 9. `sealed`, `readonly` vs. `const`, Static Members, Extension Methods & Method Hiding

* **What is `sealed`?** A keyword that prevents a class from being inherited (`sealed class`) or stops a derived `override` method from being overridden further.
* **What is `const` vs. `readonly`?**
  * **`const`** is a compile-time constant (implicitly `static`) whose value must be known at compile time.
  * **`readonly`** is a runtime constant whose value can be assigned **at declaration** or **inside a constructor** and cannot change afterward.
* **What is a Private Constructor & Static Members in a Non-Static Class?** A non-static class can still contain `static` fields/methods shared across all instances. A **`private` constructor** restricts instantiation to inside the class itself, commonly used for Singletons or static factory methods.
* **What is an Extension Method?** A `static` method inside a `static` class that uses `this` on its first parameter to add new methods to an existing type without modifying its source code.
* **What is Method Hiding (`new`) vs. Overriding (`virtual`/`override`)?** **Method overriding** replaces a base `virtual` method at runtime (polymorphism). **Method hiding** defines a same-named method in the derived class with `new`, so calling through a base reference still runs the base method.
* **What is Explicit Interface Implementation?** Defining an interface member prefixed with its interface name (`void IPrinter.Print()`) to resolve naming conflicts when a class implements multiple interfaces.

```csharp
// 1. sealed class & sealed override
public class BaseLogger
{
    public virtual void Write(string msg) => Console.WriteLine(msg);
}

public class FileLog : BaseLogger
{
    public sealed override void Write(string msg) => Console.WriteLine($"File: {msg}");
}

public sealed class FinalConfig { public string Env => "Prod"; } // Cannot be inherited

// 2. const vs. readonly, static members in non-static class, private constructor
public class AppSettings
{
    public const int MaxRetries = 3;          // Compile-time constant (implicitly static)
    public readonly string EnvironmentName;   // Set at runtime in constructor
    public static int InstanceCount { get; private set; } // Static member in non-static class

    private AppSettings(string env)           // Private constructor blocks external `new`
    {
        EnvironmentName = env;
        InstanceCount++;
    }

    public static AppSettings Create(string env) => new(env); // Static factory
}

// 3. Extension Method (static method in static class with `this` first parameter)
public static class StringExtensions
{
    public static int WordCount(this string str) =>
        str.Split([' ', '.', '?'], StringSplitOptions.RemoveEmptyEntries).Length;
}

int words = "Hello C# extension methods".WordCount(); // Output: 4

// 4. Method Hiding (`new`) vs. Overriding (`override`)
public class BaseClass
{
    public virtual void Greet() => Console.WriteLine("Base virtual");
    public void Show() => Console.WriteLine("Base Show");
}

public class DerivedClass : BaseClass
{
    public override void Greet() => Console.WriteLine("Derived override");
    public new void Show() => Console.WriteLine("Derived new (hiding)");
}

BaseClass asBase = new DerivedClass();
DerivedClass asDerived = new DerivedClass();
asBase.Greet();    // Output: Derived override (runtime polymorphism)
asBase.Show();     // Output: Base Show (method hiding follows variable type!)
asDerived.Show();  // Output: Derived new (hiding)

// 5. Explicit Interface Implementation (resolves name collision)
public interface IPrinter { void Print(); }
public interface IScanner { void Print(); }

public class MultiFunctionDevice : IPrinter, IScanner
{
    void IPrinter.Print() => Console.WriteLine("Printing...");
    void IScanner.Print() => Console.WriteLine("Scanning...");
}

var mfd = new MultiFunctionDevice();
((IPrinter)mfd).Print(); // Printing...
((IScanner)mfd).Print(); // Scanning...
```

---

## 10. CLR Compilation, Garbage Collection, Finalizers & `IDisposable`

* **What is the CLR & How Does C# Compile?** The **CLR (Common Language Runtime)** is .NET's managed execution engine (handling memory, type safety, exceptions, threads, and JIT compilation). **Pipeline:** C# Source (`.cs`) → **Roslyn Compiler** → **IL (Intermediate Language)** in `.dll`/`.exe` → **CLR + JIT Compiler** → Native Machine Code executed by the CPU.
* **What is Garbage Collection (GC)?** The CLR's automatic memory manager that frees unused **managed** heap objects using mark-and-sweep across Generations 0, 1, and 2 (avoid calling `GC.Collect()` manually).
* **What is `IDisposable` & `Dispose()` vs. a Finalizer (`~ClassName()`)?**
  * **`IDisposable`** is a contract (`Dispose()`) for deterministically releasing **unmanaged resources** (file handles, DB connections, sockets, streams) that the GC does not track; `using` calls `Dispose()` automatically via `try/finally`.
  * A **Finalizer** (`~ClassName()`) is a destructor-like safety net invoked non-deterministically by the GC if `Dispose()` was forgotten—you never call it directly.
* **What Causes Memory Leaks in C#?** Holding unintended references so the GC cannot collect objects—most commonly unsubscribed events (`+=` without `-=`), growing `static` collections, undisposed `IDisposable` objects, active `Timer`s, and unbounded caches.

```csharp
public class FileLogger(string path) : IDisposable
{
    private readonly StreamWriter _writer = new(path);
    private bool _disposed;

    public void Log(string message) => _writer.WriteLine(message);

    public void Dispose()
    {
        if (_disposed) return;
        _writer.Dispose();
        _disposed = true;
        GC.SuppressFinalize(this); // Skip finalizer since cleanup already happened
    }

    // Finalizer (fallback called by GC only if caller forgot Dispose)
    ~FileLogger() => _writer.Dispose();
}

using (var logger = new FileLogger("app.log"))
{
    logger.Log("Started");
} // Dispose() runs automatically here
```

---

## 11. Parameter Modifiers (`ref`, `out`, `in`), `StringBuilder` & `Span<T>`

`ref`, `out`, and `in` pass arguments **by reference** instead of copying values:

| Modifier | Definition & Rules | Caller Must Initialize? | Inside Method |
| :--- | :--- | :--- | :--- |
| **`ref`** | Passes a variable by reference so the method can both read and modify the caller's variable | Yes | Can read and modify |
| **`out`** | Passes a variable by reference specifically to return a value through a parameter (e.g., `int.TryParse`) | No | **Must** assign before returning |
| **`in`** | *"Pass by reference, but promise not to modify it"* — read-only reference for large `struct`s | Yes | Read-only |

* **What is `string` vs. `StringBuilder` vs. `Span<T>`?**
  * **`string`** is an **immutable** reference type—every modification allocates a new string object on the heap.
  * **`StringBuilder`** is a **mutable** character buffer designed for repeated string concatenation without creating intermediate string objects.
  * **`Span<T>`** is a **stack-only** (`ref struct`) memory-safe window over contiguous memory (arrays, `stackalloc`, or strings via `ReadOnlySpan<char>`) that allows fast slicing and parsing with **zero heap allocation**.

```csharp
void DoubleRef(ref int x) => x *= 2;
void InitOut(out int y) => y = 10;
void PrintIn(in int z) => Console.WriteLine(z);

int a = 5;
DoubleRef(ref a);     // a is now 10
InitOut(out int b);   // b did not need initialization; now 10
PrintIn(in a);        // Read-only reference

// StringBuilder for repeated mutations
var sb = new System.Text.StringBuilder();
for (int i = 0; i < 3; i++) sb.Append(i).Append(',');

// Span<T> & ReadOnlySpan<char> (zero heap allocation)
Span<int> numbers = stackalloc int[5];
ReadOnlySpan<char> slice = "Order-2026-001".AsSpan(6, 4); // "2026" without substring allocation
```

---

## 12. Collections, `IEnumerable` vs. `IQueryable` & `yield return`

* **What are Collections & LINQ in C#?** **Collections** are data structures for storing and managing groups of objects—prefer generic collections (`List<T>`, `Dictionary<TKey, TValue>`, `HashSet<T>`, `Queue<T>`, `Stack<T>`) for type safety and zero boxing over legacy non-generic `ArrayList` / `Hashtable`. **LINQ (Language Integrated Query)** provides a unified, type-safe syntax to filter, project, and sort data across objects, SQL, and XML.
* **What is `IEnumerable<T>` vs. `IQueryable<T>`?**
  * **`IEnumerable<T>`** (`System.Collections.Generic`) is for **in-memory** collections (LINQ-to-Objects); filtering happens in application memory after rows are loaded.
  * **`IQueryable<T>`** (`System.Linq`) is for **remote data sources** like EF Core / SQL; it builds an expression tree and translates filtering/sorting into **SQL** so it runs on the database server.
* **What is Deferred Execution?** A LINQ query does **not** execute when defined—it executes only when enumerated (`foreach`, `.ToList()`, `.FirstOrDefault()`, `.Count()`).
* **What is `yield return` vs. `return`?** A normal `return` materializes the entire list in memory before returning (*"Here is the whole box"*), whereas **`yield return`** turns a method into a lazy iterator that produces and pauses on one item at a time (*"Vending machine: take one item now, ask again for the next"*).

```csharp
// IEnumerable (in-memory) vs IQueryable (translated to SQL WHERE in database)
IEnumerable<User> memQuery = usersList.Where(u => u.IsActive);          // Runs in .NET memory
IQueryable<User> dbQuery = dbContext.Users.Where(u => u.IsActive);    // Deferred until ToListAsync()
var activeUsers = await dbQuery.ToListAsync();                        // Executes SELECT ... WHERE IsActive = 1

// yield return (streams one item at a time without allocating a 1M-item List)
IEnumerable<int> GetNumbersLazily(int max)
{
    for (int i = 1; i <= max; i++)
        yield return i;
}
```

---

## 13. Concurrency, Thread Safety, `lock` vs. `Monitor`, `volatile` & `Task.Run`

### 13.1 `Thread` vs. `Task` vs. `async/await` vs. `Task.Run()`
* **What is a `Thread`?** A heavyweight OS-level execution path with its own call stack (~1 MB), expensive to create and context-switch.
* **What is a `Task`?** A lightweight logical unit of asynchronous or parallel work managed by the **.NET ThreadPool** (or OS I/O completion ports).
* **What is `async/await`?** A non-blocking programming model for **I/O-bound** work (database queries, HTTP calls, file I/O) that yields the thread back to the pool while waiting for the external operation.
* **What is `Task.Run()`?** A helper that queues **CPU-bound** work (image processing, PDF generation, compression, heavy calculations) onto a background ThreadPool thread so it does not block the caller/UI thread.
* **Pass-through rule:** If a method simply forwards an existing async operation with no extra logic, return the `Task` directly instead of wrapping it in `async`/`await`.

```csharp
// 1. I/O-bound: use async/await (does NOT hold a thread while waiting)
public async Task<string> FetchUserAsync(HttpClient http, int id, CancellationToken ct) =>
    await http.GetStringAsync($"https://api.example.com/users/{id}", ct);

// 2. Forwarding an async call with no extra logic: return Task directly
public Task<string> GetUserShortcutAsync(HttpClient http, int id, CancellationToken ct) =>
    http.GetStringAsync($"https://api.example.com/users/{id}", ct);

// 3. CPU-bound: offload heavy computation to a ThreadPool thread with Task.Run()
public Task<long> ComputePrimesAsync(int limit) =>
    Task.Run(() => CountPrimes(limit));

// 4. Parallel CPU loop with thread-safe ConcurrentBag<T>
var results = new System.Collections.Concurrent.ConcurrentBag<int>();
await Task.Run(() => Parallel.For(0, 100, i => results.Add(i * i)));
```

### 13.2 `lock` vs. `Monitor`
* **What is `lock`?** A C# synchronization keyword that allows **only one thread at a time** to enter a critical section of code protecting shared state. Under the hood, `lock (obj)` is compiler syntactic sugar for `Monitor.Enter(obj)` + `try { ... } finally { Monitor.Exit(obj); }`.
* **What is `Monitor`?** The underlying .NET synchronization class (`System.Threading.Monitor`) that provides mutual exclusion plus advanced controls **`lock` does not expose directly**—specifically **`Monitor.TryEnter(obj, timeout)`** (to avoid waiting forever) and **`Wait()` / `Pulse()` / `PulseAll()`** (thread signaling). *(On .NET 9+, `System.Threading.Lock` also offers a dedicated lock type with `EnterScope()`.)*

* **Interview rule of thumb:** Use `lock` for 99% of cases; use `Monitor` when you need a timeout or `Wait`/`Pulse`.

```csharp
private static readonly object _sync = new();

// Simple mutual exclusion: compiler turns this into Monitor.Enter + try/finally Monitor.Exit
lock (_sync)
{
    DoCriticalWork();
}

// Advanced synchronization: wait at most 2 seconds instead of blocking forever
if (Monitor.TryEnter(_sync, TimeSpan.FromSeconds(2)))
{
    try
    {
        DoCriticalWork();
    }
    finally
    {
        Monitor.Exit(_sync);
    }
}
else
{
    Console.WriteLine("Could not acquire lock within 2 seconds.");
}
```

### 13.3 Race Conditions, Lost Updates & `Interlocked` vs. `lock`
* **What is a Race Condition?** A concurrency bug where two or more threads access and modify the same shared data simultaneously, making the final result depend on unpredictable thread timing.
* **What is a Lost Update?** A specific race condition where two threads read the same initial value, compute an update, and overwrite each other—for example, `counter++` is **not** atomic because internally it executes three steps (`Read → Increment → Write`). If Thread A and Thread B both read `5`, both write `6` instead of `7`.
* **What is `Interlocked` vs. `lock`?** **`Interlocked`** provides fast, lock-free **atomic** operations on a single variable (`Increment`, `Decrement`, `Exchange`, `CompareExchange`), whereas **`lock`** protects multi-statement critical sections or complex shared state.

```csharp
int unsafeCounter = 0;
Parallel.For(0, 1000, _ => unsafeCounter++); // Lost updates! Often < 1000

int safeCounter = 0;
Parallel.For(0, 1000, _ => Interlocked.Increment(ref safeCounter)); // Always 1000
```

### 13.4 `volatile` (Memory Visibility vs. Thread Safety)
* **What is `volatile`?** A field modifier that guarantees **memory visibility** across threads—telling the compiler and CPU not to cache the field in a register so every thread always reads the latest value from memory (commonly used for simple status/stop flags).
* **Interview trap — *Does `volatile` make `counter++` thread-safe?* No.** `volatile` only guarantees visibility of individual reads and writes; it does **not** make compound `Read → Increment → Write` operations atomic.

```csharp
class Worker
{
    private static volatile bool _stop;

    public static async Task RunDemoAsync()
    {
        var task = Task.Run(() =>
        {
            while (!_stop) { /* Keep working until _stop becomes true */ }
            Console.WriteLine("Stopped cleanly");
        });

        await Task.Delay(100);
        _stop = true; // Worker sees the update immediately because _stop is volatile
        await task;
    }
}
```

### 13.5 Deadlock, Livelock & Thread Starvation
* **What is a Deadlock?** A state where two or more threads wait forever because each holds a lock the other needs (Thread A locks `A` waiting for `B`; Thread B locks `B` waiting for `A`). **Fix:** Always acquire locks in the **same consistent order**, keep lock duration short, and use timeouts (`Monitor.TryEnter`).
* **What is a Livelock?** A state where threads are **not** blocked—they stay active continuously reacting or backing off for each other, yet make zero progress. **Fix:** Add randomized backoff or clearer coordination.
* **What is Thread Starvation?** A condition where threads never get CPU or ThreadPool time because other threads hold locks for too long or block ThreadPool threads with synchronous waits (`.Result` / `.Wait()`).

```csharp
// Deadlock prevention: always acquire lockA before lockB in EVERY code path
private static readonly object _lockA = new();
private static readonly object _lockB = new();

void SafeTransfer()
{
    lock (_lockA)
    {
        lock (_lockB)
        {
            // Both Thread 1 and Thread 2 acquire _lockA first, then _lockB -> no circular wait
        }
    }
}
```

| Concurrency Bug | Cause | Fix |
| :--- | :--- | :--- |
| **Race Condition / Lost Update** | Two threads read/modify/write shared data (`counter++`) | `Interlocked` (single var), `lock` (multi-step) |
| **Deadlock** | Circular wait (`A -> B` and `B -> A`) | Consistent lock ordering, `Monitor.TryEnter` timeout |
| **Livelock** | Threads keep retrying/backing off without progress | Randomized backoff / better coordination |
| **Starvation** | ThreadPool blocked (long locks or `.Result`/`.Wait()`) | Keep locks short, use true `async/await` |
| **Memory Visibility** | Thread reads stale CPU-cached variable | `volatile` (for simple flags), `lock`, or `Interlocked` |
