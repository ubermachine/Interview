# 01. C# OOP, SOLID & Design Patterns

> **Source Gist:** [`C# 1`](https://gist.github.com/ubermachine/bd0e70be14798e07613d3ef793feaed0)  
> **Scope:** Abstract Class vs. Interface, Unit Testing Libraries, Constructors & Chaining, Singleton & Enterprise Design Patterns, Static Classes, OOP Pillars, and SOLID Principles.

---

## 1. Abstract Class vs. Interface

### In Plain Words (How to Say & Remember It)
* **Abstract Class:** A shared parent class you cannot create with `new`. Use it when child classes share **fields, constructors, or common helper code** (*"is-a"* — `UpiProcessor` **is a** `PaymentProcessor`).
* **Interface:** A simple checklist of methods/properties a class agrees to provide (*"can-do"* — `UpiProcessor` **can** send receipts). A class can inherit **only one** base class, but it can implement **multiple** interfaces.
* **Memory Hook:** **Abstract class = your family parent** (only one, shares DNA/fields). **Interface = skill badges** (a person can hold many badges like *CanDrive*, *CanSwim*).
* **Modern C# Note:** Starting with **C# 8 (.NET Core 3.0+)**, interfaces support **default method implementations** so library authors can add new methods without breaking existing callers—but interfaces still cannot hold instance fields or constructors.

| Feature | Abstract Class | Interface |
| :--- | :--- | :--- |
| **Instantiate with `new`?** | No | No |
| **Multiple per class?** | **No** (single inheritance only) | **Yes** (implement many) |
| **Instance fields & constructor?** | **Yes** | **No** |
| **Best for** | Shared base state & *"is-a"* family | Capabilities & loose coupling (*"can-do"*) |

```csharp
public interface INotifiable
{
    void SendReceipt(string recipient);

    // Default interface implementation available since C# 8+
    void LogAudit(string message) => Console.WriteLine($"[AUDIT] {message}");
}

public abstract class PaymentProcessor
{
    // Shared state (not allowed in an interface)
    protected readonly string Currency;

    protected PaymentProcessor(string currency) => Currency = currency;

    // Must be overridden by concrete subclasses
    public abstract bool Process(decimal amount);

    // Shared concrete behavior reused across subclasses
    public void PrintHeader() => Console.WriteLine($"Processing in {Currency}");
}

public sealed class UpiProcessor : PaymentProcessor, INotifiable
{
    public UpiProcessor() : base("INR") { }

    public override bool Process(decimal amount) => amount > 0;

    public void SendReceipt(string recipient) =>
        Console.WriteLine($"UPI receipt sent to {recipient}");
}
```

---

## 2. Unit Testing Frameworks in C#

The three primary unit testing frameworks in the .NET ecosystem are **xUnit**, **NUnit**, and **MSTest** (often paired with mocking libraries such as **Moq** or **NSubstitute**, and assertion libraries like **FluentAssertions** / **Shouldly**):

| Framework | Key Characteristics | Common Attributes |
| :--- | :--- | :--- |
| **xUnit** | Default modern choice for .NET Core / ASP.NET Core; creates a fresh test-class instance per test method for isolation | `[Fact]`, `[Theory]`, `[InlineData]` |
| **NUnit** | Feature-rich parameterized assertions and flexible test lifecycle hooks | `[Test]`, `[TestCase]`, `[SetUp]` |
| **MSTest** | Official Microsoft framework integrated directly into Visual Studio templates | `[TestClass]`, `[TestMethod]`, `[DataRow]` |

```csharp
using Xunit;

public class PricingCalculatorTests
{
    [Theory]
    [InlineData(1000, 10, 900)]
    [InlineData(500, 0, 500)]
    public void ApplyDiscount_ReturnsExpectedTotal(decimal price, decimal percent, decimal expected)
    {
        decimal actual = price - (price * percent / 100m);
        Assert.Equal(expected, actual);
    }
}
```

---

## 3. Constructors & Constructor Chaining

### What is a Constructor?
A **constructor** is a special method sharing the class's exact name (with no return type) that runs automatically when an instance is created to establish a valid initial object state. Constructors can be parameterless, parameterized, overloaded, `private` (for factories/singletons), or `static` (runs once before first type access).

### What is Constructor Chaining?
**Constructor chaining** lets one constructor delegate initialization to another constructor to eliminate duplicate validation or setup code:
* `: this(...)` calls an overloaded constructor inside the **same class**.
* `: base(...)` calls a constructor on the **parent (base) class**.

```csharp
public class Person
{
    public string Name { get; }
    public int Age { get; }

    // Primary constructor with validation
    public Person(string name, int age)
    {
        Name = string.IsNullOrWhiteSpace(name) ? "Unknown" : name;
        Age = Math.Max(0, age);
    }

    // Chains to primary constructor in the same class via `this`
    public Person(string name) : this(name, 0) { }

    public Person() : this("Unknown", 0) { }
}

public sealed class Employee : Person
{
    public string Department { get; }

    // Chains to the parent class constructor via `base`
    public Employee(string name, int age, string department)
        : base(name, age)
    {
        Department = department;
    }
}
```

---

## 4. Design Patterns Used in Production

### Thread-Safe Singleton Pattern
The **Singleton** pattern guarantees a class has only one instance across the application domain and provides a single global access point.

> **Important Interview Fix:** A naive `if (_instance == null) _instance = new Singleton();` check is **not thread-safe**—two threads entering simultaneously will create two instances. In modern C#, use **`Lazy<T>`** (thread-safe by default) or register the service as `AddSingleton<T>()` in the `.NET` DI container.

```csharp
public sealed class AppCacheManager
{
    // Thread-safe lazy initialization without manual lock boilerplate
    private static readonly Lazy<AppCacheManager> _lazyInstance =
        new(() => new AppCacheManager());

    public static AppCacheManager Instance => _lazyInstance.Value;

    private AppCacheManager() { }

    public string GetRegionCode() => "ap-south-1";
}
```

### Enterprise Patterns Summary

| Pattern | Core Purpose | Real-World Production Use Case |
| :--- | :--- | :--- |
| **Dependency Injection (DI)** | Inverts dependency creation for loose coupling and mocking | Standard ASP.NET Core service wiring (`IServiceCollection`) |
| **Strategy** | Swaps interchangeable algorithms at runtime without `if/else` sprawl | Choosing `UpiPaymentStrategy`, `CardStrategy`, or `NetBankingStrategy` |
| **Factory** | Encapsulates complex object creation based on runtime inputs | Resolving the right `IPaymentStrategy` by payment method code |
| **Repository & Unit of Work** | Abstracts persistence and groups multi-entity saves into one transaction | Coordinating EF Core `DbContext` saves and domain outbox writes |
| **Mediator / CQRS** | Decouples controllers from handlers and separates reads from writes | Request/handler pipelines (`MediatR`) with validation & logging behaviors |
| **Observer (Events/Pub-Sub)** | Notifies multiple subscribers asynchronously when state changes | Publishing `OrderPlaced` events to notification and billing services |
| **Adapter** | Translates an incompatible external contract into your internal interface | Wrapping third-party bank XML/SOAP SDKs behind `IBankGateway` |
| **Builder** | Constructs complex immutable objects step by step | Building HTTP requests, query filters, or multi-step invoice PDFs |

```csharp
// Strategy + Factory in 12 lines: avoids brittle switch blocks inside checkout controllers
public interface IDiscountStrategy { decimal Apply(decimal total); }
public sealed class VipDiscount : IDiscountStrategy { public decimal Apply(decimal total) => total * 0.85m; }
public sealed class StandardDiscount : IDiscountStrategy { public decimal Apply(decimal total) => total * 0.95m; }

public static class DiscountFactory
{
    public static IDiscountStrategy Create(string tier) => tier switch
    {
        "VIP" => new VipDiscount(),
        _ => new StandardDiscount()
    };
}
```

---

## 5. Static Classes

A **`static class`** in C# cannot be instantiated with `new` and cannot be inherited (sealed and abstract at the IL level). Every member inside a static class must also be `static`.
* **When to use:** Pure, stateless utility helpers and **extension methods** (`Enumerable`, `Math`, string parsers).
* **Caution:** Avoid storing mutable global state inside static fields in ASP.NET Core—it introduces race conditions across concurrent HTTP requests and prevents easy unit testing via mocking. Prefer DI-managed `Singleton` services when state or configuration is involved.

```csharp
public static class MoneyUtility
{
    // Extension method (requires a static class)
    public static decimal ToRoundedInr(this decimal amount) =>
        Math.Round(amount, 2, MidpointRounding.AwayFromZero);

    public static decimal CalculateGst(decimal baseAmount, decimal gstPercent = 18m) =>
        (baseAmount * gstPercent / 100m).ToRoundedInr();
}

// Direct invocation without instantiation:
decimal tax = MoneyUtility.CalculateGst(1000m); // 180.00
```

---

## 6. Object-Oriented Programming (OOP) Pillars

* **Classes & Objects:** A **class** is the blueprint (fields, properties, methods); an **object** is a concrete runtime instance created from that blueprint.
* **Encapsulation:** Hiding internal state behind `private`/`protected` access modifiers and exposing safe public methods or validated properties so invariants cannot be corrupted.
* **Inheritance:** Deriving a child class from a parent class (`class SavingsAccount : BankAccount`) to reuse shared behavior and model hierarchical specialization.
* **Polymorphism:** Allowing one common interface or base reference to execute different concrete behaviors—via **compile-time** method overloading or **runtime** `virtual`/`override` dispatch.
* **Abstraction:** Exposing essential operations while hiding implementation mechanics using `interface` contracts or `abstract` classes.

```csharp
public abstract class BankAccount
{
    private decimal _balance; // Encapsulation: protected from arbitrary negative writes

    public decimal Balance => _balance;

    protected void CreditInternal(decimal amount) => _balance += amount;

    // Abstraction + Polymorphism: derived accounts define interest behavior
    public abstract decimal CalculateMonthlyInterest();
}

public sealed class SavingsAccount : BankAccount
{
    public SavingsAccount(decimal openingDeposit) => CreditInternal(openingDeposit);

    public override decimal CalculateMonthlyInterest() => Balance * 0.0035m;
}
```

---

## 7. SOLID Principles

| Letter | Principle | Core Rule | Practical Benefit |
| :---: | :--- | :--- | :--- |
| **S** | **Single Responsibility (SRP)** | A class should have one focused reason to change | Keeps business, persistence, and formatting decoupled |
| **O** | **Open/Closed (OCP)** | Open for extension, closed for modifying tested existing code | Add new rules via interfaces instead of editing `if/else` chains |
| **L** | **Liskov Substitution (LSP)** | Subtypes must honor parent contracts without surprising callers | Derived classes never throw `NotSupportedException` on base methods |
| **I** | **Interface Segregation (ISP)** | Keep interfaces small and role-specific rather than bloated | Clients don't implement unused dummy methods |
| **D** | **Dependency Inversion (DIP)** | High-level services depend on abstractions (`interface`), not concrete classes | Enables constructor injection and fast unit tests |

```csharp
// ISP + DIP example: focused interface injected into high-level service
public interface IEmailSender
{
    Task SendAsync(string to, string subject, CancellationToken ct);
}

public sealed class WelcomeService(IEmailSender emailSender)
{
    public Task RegisterUserAsync(string email, CancellationToken ct) =>
        emailSender.SendAsync(email, "Welcome aboard!", ct);
}
```
