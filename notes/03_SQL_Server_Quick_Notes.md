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

*(In ADO.NET, besides `SqlDataReader` for connected forward-only reads, `SqlDataAdapter.Fill(DataTable)` supports disconnected mode and `conn.BeginTransaction()` / `Commit()` / `Rollback()` handles explicit transactions.)*

```csharp
// Disconnected DataTable + explicit SqlTransaction in ADO.NET
await using var conn = new SqlConnection(connectionString);
await conn.OpenAsync(ct);

var dt = new DataTable();
using (var adapter = new SqlDataAdapter("SELECT CustomerID, Name FROM dbo.Customers;", conn))
{
    adapter.Fill(dt);
}

await using var tx = (SqlTransaction)await conn.BeginTransactionAsync(ct);
try
{
    await using var cmd = new SqlCommand("UPDATE dbo.Customers SET Name = @Name WHERE CustomerID = @Id;", conn, tx);
    cmd.Parameters.Add("@Name", SqlDbType.VarChar, 100).Value = "Updated";
    cmd.Parameters.Add("@Id", SqlDbType.Int).Value = 1;
    await cmd.ExecuteNonQueryAsync(ct);
    await tx.CommitAsync(ct);
}
catch
{
    await tx.RollbackAsync(ct);
    throw;
}
```

---

## 9. SQL Command Categories, `DELETE` vs. `TRUNCATE` vs. `DROP`, Constraints & `CHAR` vs. `VARCHAR`

* **What are the Main SQL Command Categories?**
  * **DDL (Data Definition Language):** Defines/modifies schema (`CREATE`, `ALTER`, `DROP`, `TRUNCATE`).
  * **DML (Data Manipulation Language):** Reads or modifies row data (`SELECT`, `INSERT`, `UPDATE`, `DELETE`, `MERGE`).
  * **DCL (Data Control Language):** Controls permissions (`GRANT`, `REVOKE`).
  * **TCL (Transaction Control Language):** Manages transaction boundaries (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).
* **What is `DELETE` vs. `TRUNCATE` vs. `DROP`?**
  * **`DELETE`:** A DML statement that removes specific rows matching a `WHERE` filter (logged row-by-row, fires triggers, can be rolled back).
  * **`TRUNCATE`:** A DDL statement that removes **all** rows at once via fast page deallocation (no `WHERE`, resets `IDENTITY`, blocked by active foreign-key references).
  * **`DROP`:** A DDL statement that permanently deletes the entire table definition, data, indexes, and constraints.
* **What are SQL Constraints?** Rules enforced on table columns to protect data integrity: `NOT NULL`, `UNIQUE`, `PRIMARY KEY` (unique + not null), `FOREIGN KEY` (referential integrity), `CHECK` (custom condition), and `DEFAULT` (auto-value).
* **What is `CHAR` vs. `VARCHAR`?** `CHAR(n)` is **fixed-length** and pads unused characters with trailing spaces (never use `CHAR` for variable text—it wastes space and slows searches if over-sized); `VARCHAR(n)` (or `NVARCHAR(n)` for Unicode; Oracle calls it `VARCHAR2`) is **variable-length** and stores only the actual characters.
* **Why Can Over-Normalization Slow Performance?** Splitting data across many normalized tables forces expensive multi-table `JOIN`s and extra index maintenance on writes—selective **denormalization** trades controlled redundancy for faster read-heavy reporting.

```sql
CREATE TABLE dbo.OrderItems
(
    OrderItemID INT IDENTITY(1,1) PRIMARY KEY,
    OrderID     INT NOT NULL CONSTRAINT FK_OrderItems_Orders FOREIGN KEY REFERENCES dbo.Orders(OrderID),
    SkuCode     VARCHAR(20) NOT NULL CONSTRAINT UQ_OrderItems_Sku UNIQUE,
    Qty         INT NOT NULL CONSTRAINT CK_OrderItems_Qty CHECK (Qty > 0),
    CreatedAt   DATETIME2 NOT NULL CONSTRAINT DF_OrderItems_CreatedAt DEFAULT SYSUTCDATETIME()
);

DELETE FROM dbo.OrderItems WHERE OrderID = 101; -- Logged, fires triggers, supports WHERE
TRUNCATE TABLE dbo.StagingRows;                 -- Fast page deallocation, resets IDENTITY
DROP TABLE dbo.StagingRows;                     -- Removes schema + data + constraints
```

---

## 10. Joins, Set Operators, Execution Order, `CASE` & `COALESCE`

* **What are SQL Joins?** Operations that combine rows from two or more tables using a related column: `INNER JOIN` (matching rows only), `LEFT JOIN` (all left + matching right), `RIGHT JOIN` (all right + matching left), `FULL OUTER JOIN` (all from both), and `CROSS JOIN` (Cartesian product).
* **What is `UNION` vs. `UNION ALL` (and `INTERSECT` / `EXCEPT`)?**
  * **`UNION`** combines result sets and removes duplicates (extra sort/hash cost).
  * **`UNION ALL`** combines result sets and keeps all duplicates (**faster**).
  * **`INTERSECT`** returns rows common to both queries; **`EXCEPT`** returns rows in the first query missing from the second (called `MINUS` in Oracle).
* **What is `WHERE` vs. `HAVING` & Logical Query Execution Order?** **`WHERE`** filters individual rows *before* grouping; **`HAVING`** filters aggregated groups *after* `GROUP BY`. SQL Server logically evaluates a query in this order: `FROM → JOIN → ON → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → TOP / OFFSET-FETCH`.
* **What are `CASE` and `COALESCE`?** **`CASE`** (`WHEN ... THEN ... ELSE ... END`) is SQL's conditional if-then-else expression; **`COALESCE(a, b, 'fallback')`** returns the first non-`NULL` value from a list.
* **What is a Scalar Function vs. a Stored Procedure?** A **Function** (`LEN`, `ROUND`, user-defined scalar/TVF) returns a value/table and can be used inside `SELECT`/`WHERE` without modifying table state; a **Stored Procedure** is a precompiled batch that can run DML, control transactions, and return multiple result sets or output parameters.

```sql
-- Joins + CASE + COALESCE + GROUP BY / HAVING
SELECT
    d.DeptName,
    COUNT(e.EmpID) AS ActiveCount,
    COALESCE(MAX(e.Bonus), 0) AS MaxBonus,
    CASE
        WHEN AVG(e.Salary) >= 100000 THEN 'High'
        WHEN AVG(e.Salary) >= 50000  THEN 'Medium'
        ELSE 'Low'
    END AS PayBand
FROM dbo.Departments AS d
LEFT JOIN dbo.Employees AS e
    ON e.DeptID = d.DeptID AND e.IsActive = 1
GROUP BY d.DeptName
HAVING COUNT(e.EmpID) >= 2;

-- UNION (deduplicates) vs. UNION ALL (faster, keeps duplicates)
SELECT Name FROM dbo.Customers
UNION ALL
SELECT Name FROM dbo.Employees;
```

---

## 11. Triggers & Magic Tables (`INSERTED` & `DELETED`)

A **trigger** is a special stored procedure that runs automatically on table/view DML (`AFTER INSERT/UPDATE/DELETE` or `INSTEAD OF`) or DDL events (`CREATE`/`ALTER`/`DROP`).
* SQL Server exposes two read-only in-memory **magic tables** inside DML triggers:
  * **`INSERTED`:** holds newly inserted rows (`INSERT`) or new values (`UPDATE`).
  * **`DELETED`:** holds deleted rows (`DELETE`) or old values (`UPDATE`).
* **Rule:** `INSERTED` and `DELETED` can contain **multiple rows**—always write set-based SQL, never single-row variable assignments (`SELECT @id = Id FROM INSERTED`).

```sql
CREATE OR ALTER TRIGGER dbo.trg_Employees_Audit
ON dbo.Employees
AFTER INSERT, UPDATE
AS
BEGIN
    SET NOCOUNT ON;
    INSERT INTO dbo.EmployeeAudit (EmployeeID, NewSalary, ChangedAt)
    SELECT i.EmployeeID, i.Salary, SYSUTCDATETIME()
    FROM INSERTED AS i;
END;
```

---

## 12. Views, Indexed Views, Temp Tables (`#` vs. `##`), `UPDATE JOIN` & `PIVOT`

* **What is a Standard View vs. an Indexed (Materialized) View?** A **standard view** is a virtual table saved as a `SELECT` definition—it stores no data and re-runs the query on every access. A **materialized view** (called an **Indexed View** in SQL Server, created `WITH SCHEMABINDING` + a unique clustered index) physically stores the precomputed result on disk for fast reads at the cost of write maintenance.
* **What are Local (`#`) vs. Global (`##`) Temp Tables?** Temporary tables stored in `tempdb` for intermediate results: **`#LocalTemp`** exists only for the current session and auto-drops when it ends; **`##GlobalTemp`** is visible across all sessions until every referencing session closes.
* **What is `PIVOT`?** A relational operator that rotates unique row values from one column into multiple output columns for reporting/summaries.

```sql
-- Local vs. Global Temp Tables
CREATE TABLE #LocalTemp (ID INT, Name VARCHAR(50));
CREATE TABLE ##GlobalTemp (ID INT, Status VARCHAR(20));

-- Indexed (Materialized) View in SQL Server
CREATE OR ALTER VIEW dbo.v_DailySales
WITH SCHEMABINDING
AS
SELECT SaleDate, COUNT_BIG(*) AS OrderCount, SUM(ISNULL(Amount, 0)) AS TotalAmount
FROM dbo.Sales
GROUP BY SaleDate;
GO
CREATE UNIQUE CLUSTERED INDEX CX_v_DailySales ON dbo.v_DailySales (SaleDate);

-- Real-world set-based UPDATE with JOIN + WITH (NOLOCK)
UPDATE crds
SET crds.DisputeId = crc.rec_id
FROM dbo.Cyclo_Recon_Dispute_Status AS crds
INNER JOIN dbo.Cyclo_Recon_C_Dispute AS crc WITH (NOLOCK)
    ON crds.Recon_Dispute_Key = crc.Recon_Dispute_Key
WHERE crds.DisputeId IS NULL
  AND crds.Status_Code = 'R3';

-- PIVOT: transpose yearly counts into columns
SELECT *
FROM (
    SELECT Rec_ID, YEAR(last_modified) AS Years
    FROM dbo.Cyclo_Recon_Dispute_Status
    WHERE DisputeId IS NULL
) AS SourceTable
PIVOT (
    COUNT(Rec_ID) FOR Years IN ([2021], [2022], [2023], [2024], [2025])
) AS PT;
```

---

## 13. ACID, Error Handling, Deadlocks, Livelocks & `WITH (NOLOCK)`

* **What is a Transaction & ACID?** A **transaction** is a unit of SQL work that either all succeeds (`COMMIT`) or all fails (`ROLLBACK`), guaranteed by **ACID**: **Atomicity** (all or nothing), **Consistency** (valid state before/after), **Isolation** (concurrent transactions don't corrupt each other), and **Durability** (committed data survives crashes).
* **How Do You Handle Errors in SQL Server?** Wrap transactional DML in `BEGIN TRY ... BEGIN CATCH`, check `@@TRANCOUNT > 0` to `ROLLBACK`, and log `ERROR_NUMBER()` / `ERROR_MESSAGE()`.
* **What is a Deadlock vs. a Livelock?**
  * **Deadlock:** Two sessions block each other waiting for locks the other holds; SQL Server terminates one victim transaction (error `1205`). Prevent with short transactions and consistent table lock ordering.
  * **Livelock:** Sessions are **not** blocked—they keep running and reacting to each other's changes without making forward progress.
* **What is `WITH (NOLOCK)`?** A table hint (`READ UNCOMMITTED`) that reads data without acquiring shared locks—reducing read blocking on busy tables, but risking **dirty reads** (uncommitted/rolled-back data), missing rows, or duplicate reads.
* **What are SQL Server Backups & SQL Server Agent?** **Full**, **Differential**, **Transaction Log**, and **File/Filegroup** backups protect recovery; **SQL Server Agent** schedules and monitors automated jobs and maintenance tasks.

```sql
BEGIN TRY
    BEGIN TRANSACTION;
        UPDATE dbo.Accounts SET Balance -= 500 WHERE AccountID = 1;
        UPDATE dbo.Accounts SET Balance += 500 WHERE AccountID = 2;
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    SELECT ERROR_NUMBER() AS ErrorNo, ERROR_MESSAGE() AS ErrorMsg;
END CATCH;
```

---

## 14. Window Functions, Sharding vs. Partitioning & Common SQL Queries

* **What is `ROW_NUMBER()` vs. `RANK()` vs. `DENSE_RANK()`?** Window ranking functions over an `OVER (PARTITION BY ... ORDER BY ...)` window: **`ROW_NUMBER()`** assigns a unique number to every row (`1, 2, 3, 4`); **`RANK()`** gives tied rows the same number and leaves gaps (`1, 2, 2, 4`); **`DENSE_RANK()`** gives tied rows the same number with no gaps (`1, 2, 2, 3`).
* **What is Partitioning vs. Sharding?** **Partitioning** splits one large table into smaller physical partitions inside the **same** database to speed up scans and archiving; **Sharding** horizontally distributes subsets of data across **multiple** separate database servers/instances for scale.

```sql
-- 1. Second-highest salary per department
SELECT emp_name, salary, dept_name
FROM (
    SELECT e.emp_name, e.salary, d.dept_name,
           DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
    FROM dbo.emp AS e
    JOIN dbo.dept AS d ON e.dept_id = d.dept_id
) AS ranked
WHERE rnk = 2;

-- 2. Top 5 employees earning above company average
SELECT TOP (5) employee_id, employee_name, salary
FROM dbo.employees
WHERE salary > (SELECT AVG(salary) FROM dbo.employees)
ORDER BY salary DESC;

-- 3. Swap Gender ('M' <-> 'F') in one single-pass UPDATE
UPDATE dbo.employees
SET gender = CASE gender WHEN 'M' THEN 'F' WHEN 'F' THEN 'M' ELSE gender END;

-- 4. Find & remove duplicate rows keeping the lowest ID
WITH DupCTE AS (
    SELECT EmployeeID,
           ROW_NUMBER() OVER (PARTITION BY Email ORDER BY EmployeeID) AS rn
    FROM dbo.employees
)
DELETE FROM DupCTE WHERE rn > 1;

-- 5. Find employees earning more than their manager (Self-Join)
SELECT e.EmployeeID, e.Salary
FROM dbo.Employee AS e
JOIN dbo.Employee AS m ON e.ManagerID = m.EmployeeID
WHERE e.Salary > m.Salary;
```
