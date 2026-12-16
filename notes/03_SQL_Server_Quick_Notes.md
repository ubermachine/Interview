# 03. SQL Server, Statistics & Indexes

> **Source Gist:** [`SQL 1`](https://gist.github.com/ubermachine/27ed98e121c17d342c908b4895e94023)  
> **Scope:** Relational Databases & ADO.NET, Stored Procedure Tuning, SQL Server Statistics, CTEs, Stored Procedures, Data Normalization, and Clustered vs. Non-Clustered Indexes.

---

## 1. Database Familiarity & ADO.NET

### How to Frame Database & ADO.NET Experience
In .NET backend interviews, emphasize both **ORMs (Entity Framework Core / Dapper)** for day-to-day productivity and **ADO.NET** (`Microsoft.Data.SqlClient`) for bulk loading (`SqlBulkCopy`), custom data readers, and lowest-overhead stored-procedure calls.

```csharp
// Clean, parameterized ADO.NET query (safe against SQL injection)
await using var conn = new SqlConnection(connectionString);
await conn.OpenAsync(ct);

await using var cmd = new SqlCommand(
    "SELECT CustomerId, FullName FROM dbo.Customers WHERE City = @City;", conn);
cmd.Parameters.Add("@City", SqlDbType.NVarChar, 50).Value = city;

await using var reader = await cmd.ExecuteReaderAsync(ct);
while (await reader.ReadAsync(ct))
{
    Console.WriteLine($"{reader.GetInt32(0)}: {reader.GetString(1)}");
}
```

---

## 2. How to Optimize a Stored Procedure

When an existing stored procedure runs slowly, follow a systematic checklist rather than guessing:
1. **Measure first:** Enable `SET STATISTICS IO, TIME ON` and inspect the **Actual Execution Plan** (look for high logical reads, Table Scans, Key Lookups, or TempDB spills).
2. **Add covering indexes:** Support `WHERE`, `JOIN`, and `ORDER BY` columns and move `SELECT` columns into `INCLUDE (...)`.
3. **Keep predicates SARGable:** Rewrite `WHERE YEAR(CreatedDate) = 2026` as `CreatedDate >= '2026-01-01' AND CreatedDate < '2027-01-01'` so SQL Server uses an **Index Seek**.
4. **Maintain statistics & address parameter sniffing:** Update stale stats (`UPDATE STATISTICS`) or mitigate skewed plan reuse (`OPTIMIZE FOR UNKNOWN`, Query Store plan forcing).
5. **Minimize row/network churn:** Add `SET NOCOUNT ON`, select only required columns (never `SELECT *`), and avoid row-by-row cursors or scalar UDFs in large queries.

---

## 3. Statistics in SQL Server

**Statistics** are lightweight metadata objects stored by SQL Server summarizing value distribution in table or index columns. The **Query Optimizer** relies on them to estimate **cardinality** (how many rows a predicate will match) so it picks the cheapest execution plan (Index Seek vs. Scan, Nested Loops vs. Hash Match).

### Three Types of Metrics & Statistics You Mention in Interviews

1. **Table & Column Statistics:**
   * **Row / Page Count:** Total rows and 8 KB pages currently occupying the table.
   * **Histogram (max 200 steps) & Density Vector:** Distribution of distinct values and frequency skew—how the optimizer detects rare vs. common values.
2. **Index Statistics:**
   * Automatically created alongside every index to track key selectivity, B-tree depth, and index size in pages.
3. **Query Execution Runtime Metrics:**
   * **Logical Reads:** 8 KB pages read from the in-memory Buffer Pool (best indicator of query cost).
   * **Physical Reads:** Pages fetched from disk when missing from cache.
   * **CPU Time vs. Elapsed Time:** Pure processor work vs. wall-clock time including blocking/I/O waits.

```sql
-- Inspect histogram & density for an index/column statistic
DBCC SHOW_STATISTICS ('dbo.Orders', 'IX_Orders_Status');

-- Measure real logical reads and CPU time for a query
SET STATISTICS IO, TIME ON;
EXEC dbo.GetCustomersByCity @City = N'Bengaluru';
SET STATISTICS IO, TIME OFF;
```

---

## 4. Common Table Expressions (CTEs)

A **CTE (Common Table Expression)** is a temporary named result set scoped strictly to the single `SELECT`, `INSERT`, `UPDATE`, `DELETE`, or `MERGE` statement immediately following it. CTEs improve readability, enable multi-step transformations without temp tables, and support **recursive hierarchies**.

```sql
-- Practical CTE example: rank top 2 latest orders per customer cleanly
WITH RankedOrders AS (
    SELECT
        OrderId,
        CustomerId,
        OrderDate,
        TotalAmount,
        ROW_NUMBER() OVER (PARTITION BY CustomerId ORDER BY OrderDate DESC) AS RowNum
    FROM dbo.Orders
    WHERE Status = 'COMPLETED'
)
SELECT OrderId, CustomerId, OrderDate, TotalAmount
FROM RankedOrders
WHERE RowNum <= 2;
```

---

## 5. Stored Procedures

A **Stored Procedure** is a named, reusable T-SQL module stored inside the database whose compiled execution plan is cached after first execution. Stored procedures accept input/output parameters, encapsulate transactional logic, enforce tighter execute-only security permissions, and reduce SQL roundtrips.

```sql
CREATE OR ALTER PROCEDURE dbo.GetCustomersByCity
    @City NVARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON; -- Prevents extra "N rows affected" TDS packets

    SELECT
        CustomerId,
        FullName,
        City
    FROM dbo.Customers
    WHERE City = @City;
END;
GO

EXEC dbo.GetCustomersByCity @City = N'Pune';
```

---

## 6. Data Normalization

**Data Normalization** structures relational tables to eliminate redundant storage and prevent insert, update, and delete anomalies.

| Normal Form | Rule Summary | Practical Example Fix |
| :--- | :--- | :--- |
| **1NF** | Atomic column values; no repeating comma-separated lists | Split `PhoneNumbers = "981..., 982..."` into a `CustomerPhones` child table |
| **2NF** | In 1NF + no partial dependency on part of a composite key | Move `ProductName` out of `OrderItems(OrderId, ProductId)` into `Products(ProductId)` |
| **3NF** | In 2NF + no transitive dependency between non-key columns | Store `DepartmentName` in `Departments`, not repeated on every `Employee` row |
| **BCNF** | Every determinant is a candidate key (strict 3NF) | Eliminates remaining overlapping candidate-key anomalies |
| **4NF / 5NF** | Removes independent multi-valued & join dependencies | Mostly relevant in specialized many-to-many warehouse schemas |

> **Senior Trade-off:** OLTP systems generally target **3NF** for write integrity; analytics/reporting views may selectively **denormalize** (e.g., caching `OrderItemCount` or historical `UnitPrice` on `OrderItems`) to avoid expensive multi-table joins on hot reads.

---

## 7. Clustered vs. Non-Clustered Indexes

| Feature | Clustered Index | Non-Clustered Index |
| :--- | :--- | :--- |
| **Count per Table** | **Maximum 1** | **Up to 999** per table |
| **Leaf Level Storage** | **The actual table data rows**, sorted by clustered key | **Sorted index keys + Row Locator** (Clustered Key or Heap RID) |
| **Storage Overhead** | Zero extra copy (the clustered index *is* the table) | Separate B-tree structure consuming additional disk & Buffer Pool pages |
| **Best Workload** | Range scans (`BETWEEN`, `>=`) and sequential primary key lookups (`BIGINT IDENTITY`) | Point lookups on non-PK columns (`Email`, `Status`, `CustomerId`) |
| **Primary Key Default** | Creating a `PRIMARY KEY` makes it Clustered **only if the table does not already have a clustered index** | Must be used if the clustered slot is already assigned elsewhere |

```sql
-- 1. Clustered Index on monotonic ID (physically sorts the table by OrderId)
CREATE CLUSTERED INDEX CX_Orders_OrderId
ON dbo.Orders (OrderId);

-- 2. Covering Non-Clustered Index: avoids expensive Key Lookups back to the base table
CREATE NONCLUSTERED INDEX IX_Orders_CustomerId_Status
ON dbo.Orders (CustomerId, Status)
INCLUDE (OrderDate, TotalAmount);
```
