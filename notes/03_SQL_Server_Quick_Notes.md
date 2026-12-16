# 03. SQL Server, Statistics & Indexes

> **Source Gist:** [`SQL 1`](https://gist.github.com/ubermachine/27ed98e121c17d342c908b4895e94023)

---

## 1. Which Database Are You Familiar With?
Microsoft **SQL Server (MSSQL)** for transactional backends (stored procedures, indexing, execution plans, isolation levels), along with relational querying across **PostgreSQL** and caching in **Redis**.

---

## 2. Have You Used ADO.NET?
Yes—while day-to-day CRUD typically uses **EF Core** or **Dapper**, **ADO.NET** (`SqlConnection`, `SqlCommand`, `SqlDataReader`, `SqlBulkCopy`) gives direct low-overhead database access and bulk inserts with parameterized SQL.

```csharp
await using var conn = new SqlConnection(connectionString);
await conn.OpenAsync(ct);

await using var cmd = new SqlCommand(
    "SELECT CustomerID, Name, City FROM dbo.Customers WHERE City = @City;", conn);
cmd.Parameters.Add("@City", SqlDbType.VarChar, 50).Value = city;

await using var reader = await cmd.ExecuteReaderAsync(ct);
while (await reader.ReadAsync(ct))
{
    Console.WriteLine($"{reader.GetInt32(0)} - {reader.GetString(1)}");
}
```

---

## 3. How Do You Optimize a Stored Procedure?
* Create proper **indexes** (especially covering indexes with `INCLUDE`) on `WHERE`, `JOIN`, and `ORDER BY` columns.
* Keep **statistics** up to date so the query optimizer estimates row counts accurately.
* Inspect the **Actual Execution Plan** and `SET STATISTICS IO, TIME ON` to fix table scans, key lookups, or non-SARGable filters (like `YEAR(CreatedDate) = 2026`).
* Add `SET NOCOUNT ON` and handle parameter sniffing when input skew causes bad cached plans.

---

## 4. What Are Statistics in a Table?
In **Microsoft SQL Server (MSSQL)**, **statistics** summarize and analyze the distribution of data stored in tables and indexes. They help the query optimizer estimate how many rows a query will return so it can pick the best execution plan.

### 1. Table Statistics
Metadata SQL Server maintains about data distribution in a table:
* **Row Count:** The total number of rows in the table.
* **Column Statistics:** Distribution of values in a column (histogram, density, and selectivity).

### 2. Index Statistics
Statistics tied to table indexes that help SQL Server decide whether to use an index:
* **Index Depth:** Number of B-tree levels in the index.
* **Index Size:** Size of the index in 8 KB pages.
* **Index Usage:** How often the index is used (seek/scan/lookup counts in DMVs).

### 3. Query Execution Statistics
Runtime metrics used to measure query performance and find bottlenecks:
* **Execution Time:** Total wall-clock time taken by the query.
* **Logical Reads:** Number of 8 KB pages read from memory (Buffer Pool).
* **Physical Reads:** Number of pages read from disk.
* **CPU Time:** CPU time spent executing the query.

```sql
-- Check histogram & column statistics
DBCC SHOW_STATISTICS ('dbo.Customers', 'IX_Customers_City');

-- View Logical Reads, Physical Reads, and CPU Time for a query
SET STATISTICS IO, TIME ON;
EXEC dbo.GetCustomersByCity @City = 'Pune';
SET STATISTICS IO, TIME OFF;
```

---

## 5. What is a CTE?
A **CTE (Common Table Expression)** in SQL is a temporary named result set that you can reference within a `SELECT`, `INSERT`, `UPDATE`, `DELETE`, or `MERGE` statement. CTEs are useful for simplifying complex queries, improving readability, and breaking large queries into smaller parts.

```sql
WITH cte_name AS (
    -- CTE query definition
    SELECT CustomerID, Name, City
    FROM dbo.Customers
    WHERE City = 'Bengaluru'
)
-- Main query that uses the CTE
SELECT *
FROM cte_name;
```

---

## 6. What is a Stored Procedure & Example
A **stored procedure** is a precompiled collection of T-SQL statements saved in the database. It can accept input/output parameters, perform operations, and return results—helping encapsulate logic, improve performance via plan reuse, and promote code reuse.

```sql
CREATE OR ALTER PROCEDURE dbo.GetCustomersByCity
    @City VARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    SELECT
        CustomerID,
        Name,
        City
    FROM dbo.Customers
    WHERE City = @City;
END;
GO

EXEC dbo.GetCustomersByCity @City = 'Mumbai';
```

---

## 7. What is Data Normalization?
**Data normalization** is the process of organizing data in tables to reduce redundancy and improve data integrity. It involves applying normal forms:
* **1NF:** Atomic values in every column (no comma-separated lists).
* **2NF:** In 1NF, and non-key columns depend on the whole primary key.
* **3NF:** In 2NF, and non-key columns depend only on the key (no transitive dependencies).
* **BCNF / 4NF / 5NF:** Stricter forms removing overlapping candidate-key, multi-valued, and join dependencies.

---

## 8. Difference Between Clustered and Non-Clustered Index

### Clustered Index
* **Only one** clustered index per table.
* **The clustered index is the table:** the actual data rows are stored at the leaf level in the order of the index key.
* **Fast for range queries** because data is physically sorted on disk.
* Created automatically when you add a `PRIMARY KEY` *(unless the table already has a clustered index)*.
* **No extra storage copy** because the leaf level holds the table itself.

### Non-Clustered Index
* A table can have **multiple** non-clustered indexes (up to 999 in SQL Server).
* Stored in a **separate structure** from the data rows, containing sorted index keys plus a pointer (Clustered Key or Heap RID) back to the row.
* Consumes additional disk and memory space, and can cause a **Key Lookup** if `SELECT` columns are not included via `INCLUDE (...)`.

```sql
-- Clustered Index on primary/sequential ID
CREATE CLUSTERED INDEX CX_Customers_CustomerID
ON dbo.Customers (CustomerID);

-- Non-Clustered Covering Index for fast City lookups
CREATE NONCLUSTERED INDEX IX_Customers_City
ON dbo.Customers (City)
INCLUDE (Name);
```
