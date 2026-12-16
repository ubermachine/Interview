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

* **Value Types (`int`, `struct`, `enum`, `bool`):** Store the actual data directly (typically on the stack or inline inside a containing object) and copy by value on assignment.
* **Reference Types (`class`, `string`, `interface`, arrays):** Stored on the managed heap; variables hold a reference (pointer) to the object.
* **Boxing & Unboxing:** Boxing wraps a value type inside an `object` on the heap (extra allocation + GC pressure). Unboxing extracts the value type back via explicit cast and throws `InvalidCastException` if the exact underlying type does not match.

```csharp
int myInt = 42;
object boxed = myInt;      // Boxing (allocates on heap)
int unboxed = (int)boxed;  // Unboxing (must match original type)
// double bad = (double)boxed; // Throws InvalidCastException
```

---

## 9. `sealed`, `readonly` vs. `const`, Static Members, Extension Methods & Method Hiding

* **`sealed`:** Prevents a class from being inherited (`sealed class MyClass`) or prevents a derived `override` method from being overridden further.
* **`const` vs. `readonly`:**
  * `const`: Compile-time constant, implicitly `static`, must be initialized at declaration with a compile-time expression.
  * `readonly`: Runtime constant, assignable **at declaration** or **inside a constructor**.
* **Static Members in Non-Static Classes & Private Constructors:** A non-static class can still declare `static` fields/methods (e.g., an instance counter or factory). A `private` constructor blocks external `new` instantiation.
* **Extension Methods:** Static methods inside a `static` class using `this` on the first parameter to add behavior to an existing type without modifying its source.
* **Method Hiding (`new` keyword) vs. Overriding (`virtual`/`override`):** Overriding participates in runtime polymorphism; `new` hides the base method only when called through the derived reference (calling through a base reference still runs the base method).
* **Explicit Interface Implementation:** Resolves method-name collisions when a class implements multiple interfaces with matching signatures.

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

* **Execution Pipeline:** C# Source (`.cs`) → **Roslyn Compiler** → **IL (Intermediate Language)** in `.dll`/`.exe` → **CLR + JIT Compiler** → Native Machine Code executed on CPU.
* **Garbage Collector (GC):** Automatically reclaims unused **managed** heap memory (mark-and-sweep across Generations 0, 1, and 2). Avoid calling `GC.Collect()` manually in normal application code.
* **`IDisposable` & `Dispose()` vs. Finalizer (`~ClassName()`):**
  * GC does **not** know how to close unmanaged resources (file handles, DB connections, sockets, GDI handles, streams).
  * `IDisposable` + `using` deterministically calls `Dispose()` immediately when exiting scope (compiled as `try { ... } finally { obj.Dispose(); }`).
  * A **Finalizer** (`~Demo()`) is a fallback invoked non-deterministically by the GC—never called directly.
* **Common Causes of Memory Leaks in C#:** Unsubscribed event handlers (`+=` without `-=`), static collections growing indefinitely, undisposed `IDisposable` objects, active `Timer`s, and unbounded in-memory caches.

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

| Modifier | Caller Must Initialize? | Inside Method | Typical Use |
| :--- | :--- | :--- | :--- |
| **`ref`** | Yes | Can read and modify | In-place mutation of caller's variable |
| **`out`** | No | **Must** assign before returning | Returning extra values (e.g., `int.TryParse`) |
| **`in`** | Yes | **Read-only** reference | Passing large `struct`s without copying |

* **`string` vs. `StringBuilder` vs. `Span<char>`:**
  * `string` is immutable (repeated concatenation allocates new strings).
  * `StringBuilder` is mutable and avoids intermediate allocations in loops.
  * `Span<T>` / `ReadOnlySpan<char>` is a stack-only view for zero-heap-allocation slicing and parsing.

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

* **Generic vs. Non-Generic Collections:** Prefer generic collections (`List<T>`, `Dictionary<TKey, TValue>`, `HashSet<T>`, `Queue<T>`, `Stack<T>`) for type safety and zero boxing over legacy non-generic `ArrayList` / `Hashtable`. Arrays are fixed-size; `List<T>` resizes dynamically.
* **`IEnumerable<T>` vs. `IQueryable<T>`:**
  * `IEnumerable<T>` (`System.Collections.Generic`): LINQ-to-Objects; filters **in memory** after data is loaded.
  * `IQueryable<T>` (`System.Linq`): LINQ-to-SQL / EF Core; translates the expression tree into **SQL** so filtering/sorting happens on the database server.
* **Deferred Execution & `yield return` vs. `return`:**
  * LINQ queries execute only when enumerated (`foreach`, `.ToList()`, `.Count()`).
  * `return list` builds the entire collection in memory first (*"Here is the whole box"*).
  * `yield return` produces items lazily one at a time (*"Vending machine: take one item now, ask again for the next"*).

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

* **`Thread` vs. `Task` vs. `async/await`:**
  * `Thread` is a heavyweight OS thread.
  * `Task` represents a logical unit of work scheduled on the ThreadPool (or I/O completion).
  * `async/await` is non-blocking for **I/O-bound** work (DB, HTTP, files). Use `await Task.Run(...)` only to offload **CPU-bound** work (heavy math, PDF/image processing, `Parallel.For` + `ConcurrentBag<T>`). If a method just forwards a `Task` with no extra logic, return the `Task` directly.
* **`lock` vs. `Monitor` vs. `Interlocked` vs. `volatile`:**
  * `lock (obj)` is compiler syntactic sugar over `Monitor.Enter` + `try/finally` + `Monitor.Exit`. Use `Monitor.TryEnter(obj, timeout)` when you need a timeout instead of waiting forever (or `Wait()`/`Pulse()`/`PulseAll()`).
  * `volatile` guarantees cross-thread **memory visibility** (prevents stale CPU/register caching of a flag like `volatile bool _stop`), **not atomicity** (`counter++` is Read + Increment + Write, so `volatile` does **not** make `counter++` thread-safe—use `Interlocked.Increment(ref counter)` or `lock`).

```csharp
private static readonly object _sync = new();
private static volatile bool _stop;
private static int _counter;

// 1. Atomic increment (faster than lock for a single counter)
Parallel.For(0, 1000, _ => Interlocked.Increment(ref _counter));

// 2. Monitor.TryEnter with timeout (avoids hanging forever)
if (Monitor.TryEnter(_sync, TimeSpan.FromSeconds(2)))
{
    try { _counter++; }
    finally { Monitor.Exit(_sync); }
}

// 3. volatile visibility flag (safe for simple stop signal, NOT for counter++)
Task.Run(() =>
{
    while (!_stop) { /* poll or work */ }
    Console.WriteLine("Stopped cleanly");
});
_stop = true;

// 4. CPU-bound offload (Task.Run) vs I/O-bound (async/await) + ConcurrentBag<T>
var results = new System.Collections.Concurrent.ConcurrentBag<int>();
await Task.Run(() => Parallel.For(0, 100, i => results.Add(i * i)));
```

| Concurrency Bug | Cause | Fix |
| :--- | :--- | :--- |
| **Race Condition / Lost Update** | Two threads read/modify/write shared state concurrently | `lock`, `Interlocked` |
| **Deadlock** | Thread A holds X waiting for Y; Thread B holds Y waiting for X | Consistent lock order, `Monitor.TryEnter` timeout |
| **Livelock** | Threads stay active reacting to each other but make no progress | Randomized backoff / better coordination |
| **Starvation** | Threads never get CPU/resources due to blocking | Keep locks short, avoid sync-over-async on ThreadPool |
| **Memory Visibility** | Thread reads stale cached value | `volatile`, `lock`, or `Interlocked` |
