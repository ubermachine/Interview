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
