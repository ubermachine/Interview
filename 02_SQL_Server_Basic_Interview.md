# 02. SQL Server & T-SQL Technical Screening & Round 1 Interview Guide — India Context

> **Target Audience:** Technical Screening Rounds, L1/L2 Technical Evaluations, and Fast Concept Revision across Indian IT Services, Tier-1 Global Capability Centers (GCCs), and Product Companies.
> **Standard:** Speakable Senior English v1 (SSE-1) Standard. Crisp one-line answers, 30–45 second spoken responses (direct answer → plain explanation → production consequence), formal terms with plain glosses, intuitive analogies, 5–15 line runnable code snippets, likely follow-ups, and comparison matrices.

---

# TABLE OF CONTENTS

- [The 60-Second Big Picture (Read This First)](#the-60-second-big-picture-read-this-first)
- [MODULE 1: THE TOP 15 INDIAN TECHNICAL SCREENING & ROUND 1 QUESTIONS (MANDATORY HITLIST)](#module-1-the-top-15-indian-technical-screening--round-1-questions-mandatory-hitlist)
  - [Q1: What is the difference between a clustered and a non-clustered index?](#q1-what-is-the-difference-between-a-clustered-and-a-non-clustered-index)
  - [Q2: How do you find the second highest or Nth highest salary in SQL?](#q2-how-do-you-find-the-second-highest-or-nth-highest-salary-in-sql)
  - [Q3: What is the difference between DELETE, TRUNCATE, and DROP?](#q3-what-is-the-difference-between-delete-truncate-and-drop)
  - [Q4: What is the difference between UNION and UNION ALL?](#q4-what-is-the-difference-between-union-and-union-all)
  - [Q5: What is the difference between a Primary Key and a Unique Key constraint?](#q5-what-is-the-difference-between-a-primary-key-and-a-unique-key-constraint)
  - [Q6: What is the difference between a Stored Procedure and a User-Defined Function?](#q6-what-is-the-difference-between-a-stored-procedure-and-a-user-defined-function)
  - [Q7: How do SQL Server joins work and how do they handle NULL values?](#q7-how-do-sql-server-joins-work-and-how-do-they-handle-null-values)
  - [Q8: How do you find and delete duplicate records in a table?](#q8-how-do-you-find-and-delete-duplicate-records-in-a-table)
  - [Q9: What are ACID properties and how do they ensure transactional integrity?](#q9-what-are-acid-properties-and-how-do-they-ensure-transactional-integrity)
  - [Q10: What are database normalization normal forms from 1NF through BCNF?](#q10-what-are-database-normalization-normal-forms-from-1nf-through-bcnf)
  - [Q11: What is the difference between Index Seek, Index Scan, Table Scan, and Key Lookup?](#q11-what-is-the-difference-between-index-seek-index-scan-table-scan-and-key-lookup)
  - [Q12: What makes a query SARGable and why do functions on indexed columns hurt performance?](#q12-what-makes-a-query-sargable-and-why-do-functions-on-indexed-columns-hurt-performance)
  - [Q13: What is the difference between AFTER and INSTEAD OF triggers?](#q13-what-is-the-difference-between-after-and-instead-of-triggers)
  - [Q14: What is the difference between the WHERE clause and the HAVING clause?](#q14-what-is-the-difference-between-the-where-clause-and-the-having-clause)
  - [Q15: How do you choose between a CTE, Temp Table, and Table Variable?](#q15-how-do-you-choose-between-a-cte-temp-table-and-table-variable)
- [MODULE 2: CORE STORAGE ENGINE & PERFORMANCE ARCHITECTURE (ROUND 1 MUST-KNOWS)](#module-2-core-storage-engine--performance-architecture-round-1-must-knows)
  - [Topic 1: 8KB Pages, Extents & How Data is Physically Stored](#topic-1-8kb-pages-extents--how-data-is-physically-stored)
  - [Topic 2: Heaps vs Clustered Tables (Forwarding Pointers & RID Lookups)](#topic-2-heaps-vs-clustered-tables-forwarding-pointers--rid-lookups)
  - [Topic 3: Covering Index with INCLUDE Columns (Eliminating Key Lookups)](#topic-3-covering-index-with-include-columns-eliminating-key-lookups)
  - [Topic 4: Implicit Datatype Conversion (VARCHAR vs NVARCHAR Collation Trap)](#topic-4-implicit-datatype-conversion-varchar-vs-nvarchar-collation-trap)
  - [Topic 5: Parameter Sniffing in Plain English & 4 Everyday Fixes](#topic-5-parameter-sniffing-in-plain-english--4-everyday-fixes)
  - [Topic 6: Concurrency & Lock Modes (Shared S vs Exclusive X vs Update U Locks)](#topic-6-concurrency--lock-modes-shared-s-vs-exclusive-x-vs-update-u-locks)
  - [Topic 7: Lock Escalation Mechanics (~5,000 Lock Threshold)](#topic-7-lock-escalation-mechanics-5000-lock-threshold)
  - [Topic 8: Deadlocks: What They Are, Detection (Error 1205), and Fixes](#topic-8-deadlocks-what-they-are-detection-error-1205-and-fixes)
  - [Topic 9: Read Committed Snapshot Isolation (RCSI) vs Snapshot Isolation](#topic-9-read-committed-snapshot-isolation-rcsi-vs-snapshot-isolation)
  - [Topic 10: TempDB Mechanics & Row Versioning Trade-Off](#topic-10-tempdb-mechanics--row-versioning-trade-off)
- [MODULE 3: 15 HIGH-FREQUENCY RAPID-FIRE SCREENING QUESTIONS](#module-3-15-high-frequency-rapid-fire-screening-questions)
  - [Q16: What is a page split and how does it impact SQL Server performance?](#q16-what-is-a-page-split-and-how-does-it-impact-sql-server-performance)
  - [Q17: What is the difference between PAGELATCH_* and PAGEIOLATCH_* wait types?](#q17-what-is-the-difference-between-pagelatch-and-pageiolatch-wait-types)
  - [Q18: Why is a random GUID dangerous as a clustered index key?](#q18-why-is-a-random-guid-dangerous-as-a-clustered-index-key)
  - [Q19: What is a memory grant and what causes TempDB spills?](#q19-what-is-a-memory-grant-and-what-causes-tempdb-spills)
  - [Q20: What does the CXPACKET wait type signify and how is it tuned?](#q20-what-does-the-cxpacket-wait-type-signify-and-how-is-it-tuned)
  - [Q21: What is the difference between OPTIMIZE FOR UNKNOWN and OPTION (RECOMPILE)?](#q21-what-is-the-difference-between-optimize-for-unknown-and-option-recompile)
  - [Q22: How does SQL Server maintain statistics and when do they become stale?](#q22-how-does-sql-server-maintain-statistics-and-when-do-they-become-stale)
  - [Q23: What is the difference between a Filtered Index and an Indexed View?](#q23-what-is-the-difference-between-a-filtered-index-and-an-indexed-view)
  - [Q24: What are the dangers of using NOLOCK or READ UNCOMMITTED in production?](#q24-what-are-the-dangers-of-using-nolock-or-read-uncommitted-in-production)
  - [Q25: What does SET NOCOUNT ON do and why should it be used?](#q25-what-does-set-nocount-on-do-and-why-should-it-be-used)
  - [Q26: What is the difference between DATETIME and DATETIME2?](#q26-what-is-the-difference-between-datetime-and-datetime2)
  - [Q27: What is the difference between ISNULL and COALESCE?](#q27-what-is-the-difference-between-isnull-and-coalesce)
  - [Q28: What is the difference between REORGANIZE and REBUILD for index maintenance?](#q28-what-is-the-difference-between-reorganize-and-rebuild-for-index-maintenance)
  - [Q29: What is an Adaptive Join in modern SQL Server?](#q29-what-is-an-adaptive-join-in-modern-sql-server)
  - [Q30: Why does OFFSET-FETCH become slow on deep pagination and how does Keyset Paging fix it?](#q30-why-does-offset-fetch-become-slow-on-deep-pagination-and-how-does-keyset-paging-fix-it)

---

# The 60-Second Big Picture (Read This First)

SQL Server interviews test three practical questions: **how your data sits on disk**, **why queries get slow**, and **how queries block each other**.

| Area | Questions | Simple Idea to Remember |
| :--- | :--- | :--- |
| **1. Core T-SQL & Constraints** | `Q2`–`Q10`, `Q13`–`Q15`, `Q26`–`Q27` | `DENSE_RANK` handles ties, `ROW_NUMBER` deletes dupes, `UNION ALL` avoids sorting, `TRUNCATE` frees whole pages, `WHERE` filters before `GROUP BY`, `#Temp` tables have stats. |
| **2. Indexes & Physical Pages** | `Q1`, `Q11`–`Q12`, `Topic 1`–`4`, `Q16`–`Q18`, `Q23`, `Q28`, `Q30` | Data lives in 8 KB pages. Clustered = the table order; `INCLUDE` fixes Key Lookups; keep `WHERE` columns bare (SARGable); use Keyset paging instead of deep `OFFSET`. |
| **3. Query Plans & Tuning** | `Topic 5`, `Q19`–`Q22`, `Q25`, `Q29` | Stale stats cause bad Memory Grants and TempDB spills; fix Parameter Sniffing with `OPTIMIZE FOR UNKNOWN` or `RECOMPILE`; add `SET NOCOUNT ON` to stored procs. |
| **4. Locks & Isolation** | `Topic 6`–`10`, `Q24` | Never use `NOLOCK` (reads dirty data); use **RCSI** so readers read `tempdb` snapshots without blocking writers. |

---

# MODULE 1: THE TOP 15 INDIAN TECHNICAL SCREENING & ROUND 1 QUESTIONS (MANDATORY HITLIST)

## Q1: What is the difference between a clustered and a non-clustered index?
*Commonly asked at: TCS, Infosys, Cognizant, Barclays*

**⚡ One-line answer**
**Clustered index** means the table's physical row order stored as a B-tree, one per table.

**🗣️ Spoken answer (30–45 seconds)**
Only one **clustered index** is allowed per table because the clustered index *is* the table—it stores the actual data rows in physical sorted order as a B-tree, making range queries fast. A **non-clustered index** is a separate sorted lookup structure holding keys and pointers back to rows, and a table can have many. If it misses a `SELECT` column, SQL does an extra key lookup; adding **covering index** `INCLUDE` columns stops lookups.

**🎯 Terms the interviewer listens for**
- ⭐ **Clustered index** — table's physical row order stored as a B-tree
- ⭐ **Non-clustered index** — separate B-tree pointer structure referencing underlying data rows
- ⭐ **Covering index** — index containing every column requested by the query
- **B-tree** — balanced tree structure organizing physical index levels
- **Row locator** — RID or clustering key pointing to base rows
- **Key lookup** — additional read jumping back to the base table

**🧠 Memory hook**
A clustered index is like a phone book sorted alphabetically. A non-clustered index is the index at the back of a textbook pointing to page numbers.

**💻 Code**
```sql
-- ✅ Clustered Index: IS the table's physical order (1 per table)
CREATE TABLE dbo.Orders (OrderId INT PRIMARY KEY CLUSTERED, CustomerId INT, OrderDate DATE, TotalAmount DECIMAL(18,2));

-- ❌ Non-Clustered without INCLUDE forces a Key Lookup per row
SELECT OrderDate, TotalAmount FROM dbo.Orders WHERE CustomerId = 42;

-- ✅ Covering Non-Clustered Index eliminates Key Lookups
CREATE NONCLUSTERED INDEX IX_Orders_Cust ON dbo.Orders(CustomerId) INCLUDE (OrderDate, TotalAmount);
```

**⚠️ Likely follow-up**
- **Q:** Can a table have a clustered index without a primary key?
- **A:** Yes. Primary keys default to clustered indexes, but you can explicitly define a primary key as non-clustered and assign the clustered index to another column such as a date or foreign key.

**📊 Quick comparison**
| Feature | Clustered Index | Non-Clustered Index |
| --- | --- | --- |
| Physical order | Defines table disk order | Separate pointer structure |
| Count limit | Strictly one per table | Up to 999 per table |
| Leaf level | Contains actual table rows | Contains keys plus row locator |
| Default on | Primary key constraint | Unique key constraint |
| Best workload | Range queries and sequential keys | Targeted point lookups |

**🔬 Under the hood (optional)**
Leaf pages in a clustered index are linked by a doubly-linked list. Non-clustered leaf pages store an 8-byte RID for heaps or the clustering key for clustered tables.

---

## Q2: How do you find the second highest or Nth highest salary in SQL?
*Commonly asked at: Amazon, Microsoft, TCS, Cognizant*

**⚡ One-line answer**
**DENSE_RANK** is a window function assigning sequential ranks without skipping numbers when duplicate values occur.

**🗣️ Spoken answer (30–45 seconds)**
For the 2nd highest salary, a subquery like `WHERE Salary < (SELECT MAX(Salary) FROM Employee)` or `ORDER BY ... OFFSET` works well. For any Nth highest salary, put **DENSE_RANK** inside a **CTE** (a clean temporary named result set). **DENSE_RANK** is a **window function** that ranks tied rows without gaps (`1, 2, 2, 3`), unlike `RANK`, which skips numbers (`1, 2, 2, 4`). Filtering `WHERE Rnk = N` always handles ties cleanly.

**🎯 Terms the interviewer listens for**
- ⭐ **DENSE_RANK** — window function assigning consecutive ranks without gap numbers
- ⭐ **CTE** — named temporary result set defined using the WITH clause
- ⭐ **Window function** — function calculating results across a set of related rows
- **PARTITION BY** — clause restarting rank calculations per distinct group
- **Rank gap** — skipped numbers occurring in RANK during duplicate ties
- **OFFSET-FETCH** — ANSI syntax skipping rows and fetching specific records

**🧠 Memory hook**
Olympic medals with ties: DENSE_RANK awards Silver after tied Golds. RANK skips Silver and awards Bronze directly.

**💻 Code**
```sql
-- ❌ RANK skips rank numbers when ties occur
SELECT Salary, RANK() OVER (ORDER BY Salary DESC) AS Rnk FROM dbo.Employees;

-- ✅ DENSE_RANK guarantees consecutive ranks without gaps
WITH RankedSalaries AS (
    SELECT Salary, DENSE_RANK() OVER (ORDER BY Salary DESC) AS Rnk
    FROM dbo.Employees
)
SELECT Salary FROM RankedSalaries WHERE Rnk = 2;
```

**⚠️ Likely follow-up**
- **Q:** How does OFFSET-FETCH compare for finding the Nth highest salary?
- **A:** OFFSET 1 ROWS FETCH NEXT 1 ROWS ONLY works if you select DISTINCT Salary, but DENSE_RANK is preferred because it can return full employee rows alongside the salary.

**📊 Quick comparison**
| Approach | Handles Ties | Scales to Nth | Complexity |
| --- | --- | --- | --- |
| Subquery with MAX | Yes for second only | Requires nested subqueries | Simple for N=2 |
| DENSE_RANK with CTE | Yes consecutive ranks | Yes change filter to N | Standard senior pattern |
| RANK with CTE | No skips ranks | Unreliable on ties | Prone to bugs |
| DISTINCT OFFSET-FETCH | Yes with DISTINCT | Yes modify OFFSET value | Modern clean syntax |

**🔬 Under the hood (optional)**
DENSE_RANK evaluates over the window specification using a Segment and Sequence Project operator in the execution plan, consuming minimal memory grant.

---

## Q3: What is the difference between DELETE, TRUNCATE, and DROP?
*Commonly asked at: Infosys, Wipro, Accenture, Wells Fargo*

**⚡ One-line answer**
**TRUNCATE** is a DDL command that deallocates entire pages with minimal logging and resets identity seeds.

**🗣️ Spoken answer (30–45 seconds)**
`DELETE` is a DML command that removes rows matching a `WHERE` condition, logs every row so it can roll back, and fires triggers. `TRUNCATE` is a DDL command that removes all rows while keeping the table structure, freeing 64 KB extents via **page extent deallocation** and **minimal logging** so it is much faster—and it resets the identity seed (still rolling back inside a transaction). `DROP` removes the entire table structure and data.

**🎯 Terms the interviewer listens for**
- ⭐ **TRUNCATE** — DDL command deallocating pages with minimal log overhead
- ⭐ **Page extent deallocation** — freeing whole 64 KB storage extents at once
- ⭐ **Minimal logging** — recording page pointer changes rather than full row data
- **Identity seed reset** — resetting auto-increment counters back to starting value
- **Row-by-row logging** — writing every individual deleted record to transaction log
- **DROP** — DDL command permanently deleting table schema and data

**🧠 Memory hook**
DELETE is erasing individual lines with an eraser. TRUNCATE is ripping out notebook pages. DROP is throwing the entire notebook into a shredder.

**💻 Code**
```sql
-- ❌ Slow for deleting all rows: logs every row & fires triggers
DELETE FROM dbo.StagingOrders WHERE CreatedAt < '2026-01-01';

-- ✅ Fast wipe: deallocates pages, resets identity, keeps table structure
TRUNCATE TABLE dbo.StagingOrders;

-- ⚠️ Removes the entire table structure and data permanently
DROP TABLE dbo.StagingOrders;
```

**⚠️ Likely follow-up**
- **Q:** Can TRUNCATE be rolled back inside a transaction?
- **A:** Yes. If executed inside an active BEGIN TRANSACTION block, TRUNCATE can be rolled back because page and extent deallocations are recorded in the transaction log.

**📊 Quick comparison**
| Feature | DELETE | TRUNCATE | DROP |
| --- | --- | --- | --- |
| Operation type | DML statement | DDL statement | DDL statement |
| Logging overhead | Full row-level logging | Minimal page deallocation | Minimal schema removal |
| WHERE clause | Supported for filtering | Not supported | Not applicable |
| Identity column | Retains current seed | Resets to initial seed | Object deleted |
| Rollback ability | Yes inside transaction | Yes inside transaction | Yes inside transaction |

**🔬 Under the hood (optional)**
TRUNCATE deallocates extents by updating Index Allocation Map (IAM) and Page Free Space (PFS) pages, recording only page deallocation entries in the transaction log.

---

## Q4: What is the difference between UNION and UNION ALL?
*Commonly asked at: Amazon, TCS, Cognizant, Barclays*

**⚡ One-line answer**
**UNION ALL** is a set operator that concatenates result sets directly without sorting or duplicate removal.

**🗣️ Spoken answer (30–45 seconds)**
Both are **set operators** that combine result sets from `SELECT` queries. **UNION ALL** includes all rows from each query—including duplicates—so it is much faster without extra sorting. `UNION` removes duplicate rows by running a **distinct sort**, which takes extra memory and can cause a slow **TempDB spill** to disk if workspace RAM runs out. Always use `UNION ALL` unless you explicitly need duplicates removed.

**🎯 Terms the interviewer listens for**
- ⭐ **UNION ALL** — set operator combining result sets without deduplication sorting
- ⭐ **Distinct sort** — execution operator ordering records to eliminate duplicate rows
- ⭐ **TempDB spill** — overflow of sort or hash work to disk
- **Set operator** — SQL command combining multiple queries into one stream
- **Memory grant** — workspace RAM allocated upfront for sort operations
- **Hash aggregate** — alternative physical operator grouping and deduplicating rows

**🧠 Memory hook**
UNION ALL is stapling two printed documents together. UNION is reading both documents word for word and crossing out duplicate paragraphs.

**💻 Code**
```sql
-- ❌ Inefficient distinct sort across streams
SELECT CustomerId, City FROM dbo.RetailCustomers
UNION
SELECT CustomerId, City FROM dbo.CorporateCustomers;

-- ✅ Direct concatenation with zero sorting
SELECT CustomerId, City FROM dbo.RetailCustomers
UNION ALL
SELECT CustomerId, City FROM dbo.CorporateCustomers;
```

**⚠️ Likely follow-up**
- **Q:** When does UNION spill rows into TempDB?
- **A:** When the query optimizer underestimates row counts and requests an inadequate memory grant, the distinct sort cannot complete in RAM and spills intermediate rows to TempDB.

**📊 Quick comparison**
| Feature | UNION | UNION ALL |
| --- | --- | --- |
| Duplicates | Removes duplicate rows | Preserves all rows |
| Sort operator | Requires distinct sort | Zero sort overhead |
| Memory grant | Requires workspace memory | No memory grant needed |
| Performance | Slower on large streams | Significantly faster |
| TempDB usage | Spills if memory tight | Zero TempDB usage |

**🔬 Under the hood (optional)**
UNION uses either a Sort (Distinct Sort) or Aggregate (Hash Aggregate) physical operator. UNION ALL uses a Concatenation operator that streams rows immediately.

---

## Q5: What is the difference between a Primary Key and a Unique Key constraint?
*Commonly asked at: Infosys, Wipro, Tech Mahindra, Morgan Stanley*

**⚡ One-line answer**
**Primary Key** is an entity integrity constraint that uniquely identifies rows and strictly rejects all NULLs.

**🗣️ Spoken answer (30–45 seconds)**
Both ensure unique values in a column. A **Primary Key** enforces **entity integrity**—uniquely identifying every row, blocking `NULL`s, and creating a **clustered index** by default (one per table). A Unique Key prevents duplicates, defaults to non-clustered so you can have many per table (like `Email` or `Phone`), and allows one `NULL` in SQL Server.

**🎯 Terms the interviewer listens for**
- ⭐ **Primary Key** — constraint uniquely identifying rows while rejecting all NULL values
- ⭐ **Entity integrity** — relational rule requiring unique identity for every record
- ⭐ **Clustered index** — table's physical row order stored as a B-tree
- **Unique key** — constraint enforcing uniqueness while permitting exactly one NULL
- **Nullability rule** — SQL Server standard allowing one NULL in unique constraint
- **Alternate key** — candidate key column enforced through a unique constraint

**🧠 Memory hook**
A primary key is like an employee badge number that everyone must have. A unique key is a passport number which is unique, but optional for some.

**💻 Code**
```sql
-- ✅ Primary Key (no NULLs, clustered) vs Unique Key (allows 1 NULL in SQL Server)
CREATE TABLE dbo.Users (
    UserId INT PRIMARY KEY,                 -- Clustered, NOT NULL
    Email VARCHAR(150) NOT NULL UNIQUE,     -- Non-clustered unique
    PassportNo VARCHAR(20) NULL             -- ❌ Standard UNIQUE allows only 1 NULL
);
-- ✅ Filtered Unique Index allows multiple NULLs while enforcing uniqueness
CREATE UNIQUE NONCLUSTERED INDEX UQ_Passport_NotNull ON dbo.Users(PassportNo) WHERE PassportNo IS NOT NULL;
```

**⚠️ Likely follow-up**
- **Q:** How can you allow multiple NULL values in a unique column?
- **A:** Create a unique non-clustered index with a WHERE clause specifying WHERE Column IS NOT NULL. This enforces uniqueness for actual values while allowing multiple NULL entries.

**📊 Quick comparison**
| Feature | Primary Key | Unique Key |
| --- | --- | --- |
| NULL values | Zero NULLs allowed | Strictly one NULL allowed |
| Count limit | Exactly one per table | Multiple per table |
| Default index | Clustered index | Non-clustered index |
| Foreign key | Targeted by foreign keys | Can be targeted too |
| Purpose | Core record identity | Enforces alternate uniqueness |

**🔬 Under the hood (optional)**
ANSI SQL standards allow multiple NULL values in unique constraints, but SQL Server implements the single-NULL interpretation. Filtered unique indexes provide standard behavior.

---

## Q6: What is the difference between a Stored Procedure and a User-Defined Function?
*Commonly asked at: TCS, Accenture, HCL, LTIMindtree*

**⚡ One-line answer**
**Stored procedure** is a precompiled procedural block that can modify data, manage transactions, and return multiple results.

**🗣️ Spoken answer (30–45 seconds)**
A **stored procedure** is a precompiled collection of SQL statements that can modify data, accept input/output parameters, control `BEGIN`/`COMMIT` transactions, and return multiple result sets—but cannot be used inside `SELECT`. A function returns a single value or table, works inside `SELECT`, and must be **side-effect-free**. Scalar functions often run slowly row-by-row (**RBAR**), so prefer an **inline Table-Valued Function (iTVF)** that folds into the query plan.

**🎯 Terms the interviewer listens for**
- ⭐ **Stored procedure** — precompiled procedural block modifying data and controlling transactions
- ⭐ **Side-effect-free** — relational rule preventing functions from modifying table state
- ⭐ **Inline Table-Valued Function (iTVF)** — set-based UDF the optimizer inlines into outer query
- **RBAR** — row by agonizing row iterative execution pattern
- **Scalar UDF inlining** — SQL Server engine feature embedding scalar functions
- **Deterministic function** — function always returning identical results for given inputs

**🧠 Memory hook**
A stored procedure is an automated factory that modifies materials and produces shipments. A function is a desktop calculator that computes a formula without altering stock.

**💻 Code**
```sql
-- ✅ Stored Procedure: modifies data & controls transactions (not usable in SELECT)
CREATE PROCEDURE dbo.usp_ApplyDiscount @OrderId INT AS
BEGIN
    UPDATE dbo.Orders SET TotalAmount *= 0.90 WHERE OrderId = @OrderId;
END;
-- ❌ Scalar UDF causes slow RBAR execution inside SELECT
-- SELECT dbo.GetDiscount_Slow(TotalAmount) FROM dbo.Orders;
-- ✅ Inline TVF expands into the main query plan for fast set-based execution
CREATE FUNCTION dbo.GetDiscount_Fast(@Amt DECIMAL(18,2))
RETURNS TABLE AS RETURN (SELECT (@Amt * 0.10) AS Discount);
```

**⚠️ Likely follow-up**
- **Q:** Can you call a stored procedure from inside a user-defined function?
- **A:** No. Stored procedures can perform side effects and modify data state, which violates the strict side-effect-free requirement enforced by the SQL Server engine on user functions.

**📊 Quick comparison**
| Feature | Stored Procedure | User-Defined Function |
| --- | --- | --- |
| Data modification | Can insert, update, delete | Strictly side-effect-free |
| Transactions | Can manage transactions | Transactions prohibited |
| Usage in SELECT | Cannot be queried directly | Can be joined directly |
| Return values | Status code or result sets | Single scalar or table |
| Determinism | Procedural execution | Can be non-deterministic |

**🔬 Under the hood (optional)**
Scalar UDFs historically forced row-by-row iteration (RBAR) and blocked parallelism. SQL Server 2019 introduced Scalar UDF Inlining to translate scalar functions into relational subqueries.

---

## Q7: How do SQL Server joins work and how do they handle NULL values?
*Commonly asked at: Microsoft, Amazon, TCS, Infosys*

**⚡ One-line answer**
**Three-valued logic** means SQL Server evaluates NULL comparisons to UNKNOWN, so NULL values never join with each other.

**🗣️ Spoken answer (30–45 seconds)**
`INNER JOIN` returns matching rows from both tables using a **relational equality predicate** (`a.Id = b.Id`). An **outer join** keeps unmatched rows with `NULL`s: `LEFT JOIN` keeps all left rows, `RIGHT JOIN` all right rows, `FULL JOIN` both, and `CROSS JOIN` gives every pair. Under **three-valued logic**, `NULL = NULL` is `UNKNOWN`, so `NULL`s never match unless you use `COALESCE` or `IS NULL`.

**🎯 Terms the interviewer listens for**
- ⭐ **Three-valued logic** — boolean evaluation where NULL comparisons yield UNKNOWN status
- ⭐ **Relational equality predicate** — join criteria matching column attributes between tables
- ⭐ **Outer join** — join preserving unmatched records by padding missing columns
- **INNER JOIN** — join returning strictly rows matching on both sides
- **Nested Loops** — physical join operator iterating outer rows against inner seeks
- **Hash Match** — physical join operator hashing build input in memory

**🧠 Memory hook**
Joining on NULL is like matching two envelopes with missing addresses. The post office cannot assume two blank envelopes belong to the same recipient.

**💻 Code**
```sql
-- ❌ INNER JOIN drops rows when join key is NULL (NULL = NULL is UNKNOWN)
SELECT a.AccId, b.Status FROM dbo.TableA a INNER JOIN dbo.TableB b ON a.Code = b.Code;

-- ✅ LEFT JOIN keeps all left rows (NULLs for unmatched right columns)
SELECT a.AccId, b.Status FROM dbo.TableA a LEFT JOIN dbo.TableB b ON a.Code = b.Code;

-- ✅ Explicit COALESCE when NULL keys must intentionally match
SELECT a.AccId, b.Status FROM dbo.TableA a INNER JOIN dbo.TableB b ON COALESCE(a.Code, '') = COALESCE(b.Code, '');
```

**⚠️ Likely follow-up**
- **Q:** What physical join operators does SQL Server execute?
- **A:** SQL Server chooses Nested Loops for small indexed lookups, Merge Join for pre-sorted inputs, and Hash Match for large unsorted datasets requiring memory grants.

**📊 Quick comparison**
| Join Type | Matched Rows | Unmatched Left | Unmatched Right |
| --- | --- | --- | --- |
| INNER JOIN | Returned | Excluded | Excluded |
| LEFT JOIN | Returned | Padded with NULL | Excluded |
| RIGHT JOIN | Returned | Excluded | Padded with NULL |
| FULL OUTER | Returned | Padded with NULL | Padded with NULL |
| CROSS JOIN | All combinations | All combinations | All combinations |

**🔬 Under the hood (optional)**
SQL Server join evaluation adheres to ANSI SQL-92 standards. When ANSI_NULLS is ON, NULL = NULL yields UNKNOWN, requiring IS NULL for presence checks.

---

## Q8: How do you find and delete duplicate records in a table?
*Commonly asked at: Cognizant, Wipro, Accenture, Capgemini*

**⚡ One-line answer**
**ROW_NUMBER** is a window function assigning sequential integers to rows partitioned by duplicate business keys.

**🗣️ Spoken answer (30–45 seconds)**
You can find duplicate values using `GROUP BY ColumnName HAVING COUNT(*) > 1`. To delete duplicates while keeping the lowest ID, wrap the **ROW_NUMBER** **window function** inside a CTE using **PARTITION BY** on the duplicate columns and `ORDER BY Id ASC`—giving `1` to the original row and `2, 3, ...` to duplicates. Then run `DELETE FROM CTE WHERE RowNum > 1` (chunking `TOP (5000)` on large tables).

**🎯 Terms the interviewer listens for**
- ⭐ **ROW_NUMBER** — window function assigning sequential incrementing numbers to rows
- ⭐ **PARTITION BY** — clause dividing rows into distinct groups for ranking
- ⭐ **Window function** — function calculating results across a set of rows
- **CTE deletion target** — deleting directly from a CTE to modify base table
- **Idempotent cleanup** — script safely rerunning without altering unique records
- **Log batching** — chunking modifications to avoid transaction log exhaustion

**🧠 Memory hook**
Finding duplicates with ROW_NUMBER is like giving queue tokens to people with the same name. You serve token 1 and send the others home.

**💻 Code**
```sql
-- ❌ Self-join deletion causing high logical reads
DELETE e1 FROM dbo.Employees e1
INNER JOIN dbo.Employees e2 ON e1.Email = e2.Email AND e1.Id > e2.Id;

-- ✅ Window partitioning with direct CTE deletion
WITH DupeCTE AS (
    SELECT Id, ROW_NUMBER() OVER (PARTITION BY Email ORDER BY Id) AS Rn
    FROM dbo.Employees
)
DELETE FROM DupeCTE WHERE Rn > 1;
```

**⚠️ Likely follow-up**
- **Q:** How do you prevent duplicate records from recurring?
- **A:** After cleaning duplicate records, create a unique constraint or unique non-clustered index on the business key columns to enforce uniqueness at the storage engine level.

**📊 Quick comparison**
| Method | Performance | Code Simplicity | Handles Multi-Columns |
| --- | --- | --- | --- |
| CTE with ROW_NUMBER | Fast single scan | Very high and readable | Yes via PARTITION BY |
| Self-Join DELETE | Slow quadratic reads | Moderate complexity | Requires complex joins |
| GROUP BY HAVING | Identification only | Needs extra delete query | Yes via grouping |
| Distinct Temp Table | High I/O overhead | Multi-step workflow | Yes but duplicates memory |

**🔬 Under the hood (optional)**
A CTE update or delete operates directly on the underlying base table. The optimizer builds a plan combining a Segment operator with a Top or Filter operator.

---

## Q9: What are ACID properties and how do they ensure transactional integrity?
*Commonly asked at: Amazon, Microsoft, Wells Fargo, Barclays*

**⚡ One-line answer**
**ACID** means atomicity, consistency, isolation, and durability, guaranteeing reliability for all database transactions.

**🗣️ Spoken answer (30–45 seconds)**
**ACID** ensures reliable database transactions. **Atomicity** means all or nothing: transferring money from Account A to B rolls back completely if either side fails. Consistency keeps the database in a valid state before and after. An **isolation level** ensures concurrent transactions don't interfere—like two users booking the last ticket. **Durability** uses **write-ahead logging** so committed changes survive crashes or power failures.

**🎯 Terms the interviewer listens for**
- ⭐ **ACID** — transactional guarantees of atomicity, consistency, isolation, and durability
- ⭐ **Atomicity** — all-or-nothing execution ensuring complete success or full rollback
- ⭐ **Write-ahead logging** — flushing transaction log records before data page commits
- **Isolation level** — rules controlling visibility of concurrent transaction changes
- **Durability** — guarantee that committed transactions survive server crashes
- **Consistency** — maintaining schema integrity constraints and valid database states

**🧠 Memory hook**
ACID is a bank transfer: either money moves completely, account rules hold, concurrent users see clean balances, and recorded receipts survive power failures.

**💻 Code**
```sql
-- ❌ Unprotected transfer risking partial state on error
UPDATE dbo.Accounts SET Balance = Balance - 100 WHERE AccId = 1;
UPDATE dbo.Accounts SET Balance = Balance + 100 WHERE AccId = 2;

-- ✅ Atomic transaction with rollback protection
BEGIN TRANSACTION;
BEGIN TRY
    UPDATE dbo.Accounts SET Balance = Balance - 100 WHERE AccId = 1;
    UPDATE dbo.Accounts SET Balance = Balance + 100 WHERE AccId = 2;
    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
END CATCH;
```

**⚠️ Likely follow-up**
- **Q:** How does write-ahead logging enforce durability?
- **A:** Before a transaction commits, SQL Server flushes its log records from memory cache to physical disk. Even if power fails immediately, recovery replays the log.

**📊 Quick comparison**
| ACID Property | Core Purpose | Engine Mechanism |
| --- | --- | --- |
| Atomicity | All operations or none | Transaction log rollback |
| Consistency | Rules and constraints held | Primary keys and checks |
| Isolation | Controls concurrency anomalies | Locks and row versioning |
| Durability | Committed data survives | Write-ahead transaction log |

**🔬 Under the hood (optional)**
SQL Server ensures durability by forcing synchronous flushes of the log buffer to storage on COMMIT. Data pages can remain dirty in memory until the checkpoint fires.

---

## Q10: What are database normalization normal forms from 1NF through BCNF?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**Normalization** is the systematic decomposition of database tables to eliminate redundancy and prevent update anomalies.

**🗣️ Spoken answer (30–45 seconds)**
**Normalization** organizes data to reduce redundancy and improve integrity. **1NF** makes data atomic and unique without repeating groups. **2NF** removes partial dependencies on composite primary keys. **3NF** removes transitive dependencies between non-key columns, and Boyce-Codd Normal Form (BCNF) strengthens 3NF for edge cases. Remember that heavy normalization can slow reads by adding extra `JOIN`s, so read-heavy reporting tables sometimes denormalize.

**🎯 Terms the interviewer listens for**
- ⭐ **Normalization** — decomposing tables to eliminate redundancy and update anomalies
- ⭐ **1NF** — rule requiring atomic column values and unique row identification
- ⭐ **2NF** — rule eliminating non-key attribute partial dependencies on composite keys
- **3NF** — rule eliminating transitive dependencies between non-key attributes
- **BCNF** — stricter normal form where every determinant is candidate key
- **Update anomaly** — data inconsistency arising from redundant unnormalized records

**🧠 Memory hook**
Normalization is organizing your wardrobe: socks in one drawer, shirts in another. Denormalization is keeping a full outfit together for quick morning dressing.

**💻 Code**
```sql
-- ❌ Transitive dependency: City depends on ZipCode, not CustomerId
CREATE TABLE dbo.Customers (
    CustomerId INT PRIMARY KEY,
    ZipCode VARCHAR(10), City VARCHAR(50)
);

-- ✅ Third Normal Form: Decomposed into normalized tables
CREATE TABLE dbo.ZipCodes ( ZipCode VARCHAR(10) PRIMARY KEY, City VARCHAR(50) );
CREATE TABLE dbo.Customers3NF (
    CustomerId INT PRIMARY KEY, ZipCode VARCHAR(10) REFERENCES dbo.ZipCodes
);
```

**⚠️ Likely follow-up**
- **Q:** When is intentional denormalization justified in production?
- **A:** In high-throughput read systems or reporting data warehouses, controlled denormalization reduces expensive multi-table joins, trading extra storage and write complexity for faster query latency.

**📊 Quick comparison**
| Normal Form | Core Requirement | Removes Anomaly |
| --- | --- | --- |
| 1NF | Atomic values and no arrays | Repeating groups |
| 2NF | Full dependency on composite key | Partial key dependency |
| 3NF | No non-key transitive relations | Transitive dependency |
| BCNF | Every determinant candidate key | Overlapping composite anomalies |
| Denormalized | Pre-joined flattened structures | Optimizes read throughput |

**🔬 Under the hood (optional)**
The classic normalization saying states that non-key columns must depend upon the key, the whole key, and nothing but the key, so help me Codd.

---

## Q11: What is the difference between Index Seek, Index Scan, Table Scan, and Key Lookup?
*Commonly asked at: Amazon, Microsoft, Barclays, Cognizant*

**⚡ One-line answer**
**Index seek** means navigating B-tree intermediate levels in logarithmic time to locate qualifying rows directly.

**🗣️ Spoken answer (30–45 seconds)**
An **index seek** jumps straight down the B-tree to the exact rows you want—super fast. An **index scan** reads every leaf page of an index from start to end. A table scan reads an entire unindexed table. A **key lookup** happens when a non-clustered index misses a `SELECT` column, forcing SQL to hop back to the clustered table per row. Adding `INCLUDE` columns removes key lookups.

**🎯 Terms the interviewer listens for**
- ⭐ **Index seek** — navigating B-tree levels directly to locate matching rows
- ⭐ **Index scan** — sequentially reading all leaf pages of an index
- ⭐ **Key lookup** — secondary read to base table for unindexed columns
- **Table scan** — reading every allocated data page in a heap
- **B-tree** — balanced tree structure organizing index navigation hierarchy
- **Covering index** — index containing all query columns to prevent lookups

**🧠 Memory hook**
An Index Seek flips straight to chapter five. An Index Scan reads the entire book index. A Key Lookup checks the index, then fetches another volume.

**💻 Code**
```sql
-- ❌ Non-covering index causes expensive Key Lookups
CREATE NONCLUSTERED INDEX IX_Orders_Date ON dbo.Orders(OrderDate);
SELECT OrderId, OrderDate, TotalAmount FROM dbo.Orders WHERE OrderDate = '2026-01-01';

-- ✅ Covering index satisfies query via pure Index Seek
CREATE NONCLUSTERED INDEX IX_Orders_Date_Covering ON dbo.Orders(OrderDate)
INCLUDE (OrderId, TotalAmount);
```

**⚠️ Likely follow-up**
- **Q:** Why does the optimizer choose an Index Scan over an Index Seek?
- **A:** When the query filter lacks selectivity or wraps indexed columns in functions, scanning the leaf level sequentially is cheaper than performing repeated random seeks and key lookups.

**📊 Quick comparison**
| Operator | Algorithm | I/O Pattern | Ideal Selectivity |
| --- | --- | --- | --- |
| Index Seek | B-Tree navigation | Minimal targeted pages | Highly selective rows |
| Index Scan | Sequential leaf read | Reads all index pages | Low selectivity ranges |
| Table Scan | Full heap scan | Reads all data pages | Unindexed large tables |
| Key Lookup | Random point lookups | High random I/O | Small row counts |

**🔬 Under the hood (optional)**
The tipping point where the optimizer switches from a Non-Clustered Seek plus Key Lookup to a full Clustered Index Scan typically occurs when rows exceed 1% to 5% of the table.

---

## Q12: What makes a query SARGable and why do functions on indexed columns hurt performance?
*Commonly asked at: Microsoft, Amazon, TCS, Infosys*

**⚡ One-line answer**
**SARGable** means a search predicate is formatted to allow direct B-tree index seeks.

**🗣️ Spoken answer (30–45 seconds)**
A filter is **SARGable** when SQL Server can use an index seek on it. Wrapping an indexed column in a function—like `YEAR(OrderDate) = 2026`—creates a **non-SARGable predicate**. Because the index stores full dates, not years, SQL must run a full **index scan** across every row. Rewriting it as `OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'` keeps the column bare and restores fast seeks.

**🎯 Terms the interviewer listens for**
- ⭐ **SARGable** — search argument able predicate enabling direct index seeks
- ⭐ **Non-SARGable predicate** — expression preventing optimizer from calculating B-tree seek bounds
- ⭐ **Index scan** — sequential read across all pages of an index
- **Half-open interval** — date boundary using greater-than and strictly less-than
- **Leading wildcard** — LIKE search starting with percent sign forcing scans
- **Index seek** — jumping directly to matching rows via B-tree

**🧠 Memory hook**
Finding 'Smith' in a telephone book is fast. Finding 'everyone whose name ends with ith' requires reading every single name from beginning to end.

**💻 Code**
```sql
-- ❌ Function on column forces full index scan
SELECT OrderId FROM dbo.Orders WHERE YEAR(OrderDate) = 2026;

-- ✅ Clean range boundary enables fast index seek
SELECT OrderId FROM dbo.Orders 
WHERE OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01';
```

**⚠️ Likely follow-up**
- **Q:** How do you make a leading wildcard search SARGable?
- **A:** Standard indexes cannot seek leading wildcards. You can store a reversed column with a persisted computed index, or implement SQL Server Full-Text Search.

**📊 Quick comparison**
| Predicate Form | Operator Used | SARGable | Performance |
| --- | --- | --- | --- |
| WHERE YEAR(Date) = 2026 | Full Index Scan | No | High CPU and I/O |
| WHERE Date >= '2026-01-01' | Index Seek | Yes | Sub-millisecond seek |
| WHERE Name LIKE '%son' | Full Index Scan | No | Scans entire index |
| WHERE Name LIKE 'John%' | Index Seek Range | Yes | Efficient prefix seek |
| WHERE ISNULL(Status,0)=1 | Full Index Scan | No | Forces row evaluation |

**🔬 Under the hood (optional)**
When a function wraps a column, the optimizer cannot produce seek keys for the start and stop conditions of the range scan, downgrading to a residual predicate evaluation.

---

## Q13: What is the difference between AFTER and INSTEAD OF triggers?
*Commonly asked at: Infosys, Wipro, HCL, Cognizant*

**⚡ One-line answer**
**AFTER trigger** means a trigger executing after statement operations and declarative constraints have successfully completed.

**🗣️ Spoken answer (30–45 seconds)**
A trigger is a special stored procedure that runs automatically on `INSERT`, `UPDATE`, or `DELETE`. An **AFTER trigger** executes after the statement and table constraints succeed (great for audit logging). An **INSTEAD OF trigger** runs in place of the statement (useful for updating multi-table views). Inside triggers, SQL Server provides two read-only "magic tables"—the **inserted and deleted tables**—which can hold multiple rows, so always use set-based operations.

**🎯 Terms the interviewer listens for**
- ⭐ **AFTER trigger** — trigger firing after DML statement and constraints succeed
- ⭐ **INSTEAD OF trigger** — trigger intercepting and replacing triggering statement entirely
- ⭐ **Inserted and deleted tables** — memory pseudo-tables holding batch row modification states
- **Set-based execution** — triggers executing once per statement across all affected rows
- **Updatable view** — multi-table view enabled for writes via INSTEAD OF trigger
- **Audit logging** — recording historical data changes for compliance and tracking

**🧠 Memory hook**
An AFTER trigger is a security guard checking your receipt as you exit. An INSTEAD OF trigger is a concierge who takes your ticket and parks your car for you.

**💻 Code**
```sql
-- ❌ Non set-based trigger fails when multiple rows are updated at once
CREATE TRIGGER dbo.trg_Bad ON dbo.Orders AFTER INSERT AS
BEGIN DECLARE @Id INT = (SELECT OrderId FROM inserted); END;

-- ✅ AFTER trigger: set-based audit logging using inserted magic table
CREATE TRIGGER dbo.trg_Audit ON dbo.Orders AFTER INSERT AS
INSERT INTO dbo.AuditLog (OrderId, Action) SELECT OrderId, 'INSERT' FROM inserted;

-- ✅ INSTEAD OF trigger: intercepts inserts on a multi-table view
CREATE TRIGGER dbo.trg_ViewInsert ON dbo.vw_OrderDetails INSTEAD OF INSERT AS
INSERT INTO dbo.Orders (CustomerId) SELECT CustomerId FROM inserted;
```

**⚠️ Likely follow-up**
- **Q:** What happens if an error occurs inside an AFTER trigger?
- **A:** If an error occurs or the trigger issues a ROLLBACK TRANSACTION, the entire transaction rolls back, including the initiating DML statement and all preceding modifications.

**📊 Quick comparison**
| Feature | AFTER Trigger | INSTEAD OF Trigger |
| --- | --- | --- |
| Execution timing | After statement and constraints | In place of statement |
| Constraint checking | Fires after constraints pass | Fires before constraints evaluate |
| Applicable objects | Tables only | Tables and views |
| Count limit | Multiple triggers allowed | Strictly one per action |
| Primary use case | Auditing and cascading rules | Enabling writes on views |

**🔬 Under the hood (optional)**
Inserted and deleted pseudo-tables are backed by the version store or transaction log and reflect the row state changes for the batch statement.

---

## Q14: What is the difference between the WHERE clause and the HAVING clause?
*Commonly asked at: TCS, Cognizant, Accenture, Capgemini*

**⚡ One-line answer**
**WHERE clause** means a pre-aggregation filter evaluating individual rows before grouping and aggregate calculations occur.

**🗣️ Spoken answer (30–45 seconds)**
In **logical query processing**, SQL executes clauses in order: `FROM → JOIN → ON → WHERE → GROUP BY → HAVING → SELECT → ORDER BY`. The **WHERE clause** filters individual rows *before* any grouping happens, so aggregates are not allowed there. The **HAVING clause** filters grouped data *after* `GROUP BY` (such as `HAVING COUNT(*) > 1`). Filter as early as possible in `WHERE` to shrink data before grouping.

**🎯 Terms the interviewer listens for**
- ⭐ **WHERE clause** — pre-aggregation filter evaluating rows before grouping occurs
- ⭐ **HAVING clause** — post-aggregation filter evaluating summarized groups after aggregation
- ⭐ **Logical query processing** — fixed sequential order in which clauses evaluate internally
- **Aggregate function** — function calculating summaries like SUM or AVG across rows
- **GROUP BY** — clause combining rows with identical values into summary groups
- **Memory grant** — workspace RAM allocated upfront for grouping and sorting

**🧠 Memory hook**
WHERE is filtering out spoiled apples before putting them into a basket. HAVING is checking if the whole basket weighs more than five kilograms.

**💻 Code**
```sql
-- ❌ Inefficient: Filtering row status inside HAVING after aggregation
SELECT DepartmentId, AVG(Salary) FROM dbo.Employees
GROUP BY DepartmentId HAVING Status = 'Active';

-- ✅ Efficient: Filters inactive rows before aggregation runs
SELECT DepartmentId, AVG(Salary) FROM dbo.Employees
WHERE Status = 'Active' GROUP BY DepartmentId;
```

**⚠️ Likely follow-up**
- **Q:** Can you use both WHERE and HAVING in the same query?
- **A:** Yes. WHERE filters individual base rows before aggregation, and HAVING filters the resulting aggregated groups, combining row-level and group-level filtering cleanly.

**📊 Quick comparison**
| Feature | WHERE Clause | HAVING Clause |
| --- | --- | --- |
| Evaluation phase | Before grouping and aggregation | After grouping and aggregation |
| Aggregate functions | Strictly disallowed | Fully supported |
| Operates on | Individual table rows | Summarized grouped records |
| Index usage | Can leverage index seeks | Evaluates against aggregates |
| Performance impact | Reduces input stream early | Filters grouped output |

**🔬 Under the hood (optional)**
Logical query execution processes clauses in order: FROM, ON, JOIN, WHERE, GROUP BY, WITH CUBE/ROLLUP, HAVING, SELECT, DISTINCT, ORDER BY, TOP/OFFSET.

---

## Q15: How do you choose between a CTE, Temp Table, and Table Variable?
*Commonly asked at: Amazon, Microsoft, Wells Fargo, Barclays*

**⚡ One-line answer**
**Temporary table** means a physical table created in TempDB with statistics, indexes, and parallel execution support.

**🗣️ Spoken answer (30–45 seconds)**
A **CTE** is a temporary named result set inside one query—great for readability and breaking down complex queries, with no stored data or stats. A **temporary table** (`#local` for your session, `##global` across sessions) lives in `tempdb` with real column statistics, indexes, and parallel plans. A **table variable** (`@t`) lacks column statistics, so prefer `#temp` tables for larger intermediate sets.

**🎯 Terms the interviewer listens for**
- ⭐ **Temporary table** — physical TempDB table with full column statistics and indexes
- ⭐ **Table variable** — lightweight TempDB table structure lacking column distribution statistics
- ⭐ **CTE** — named temporary result set defined inline without physical persistence
- **Cardinality estimation** — optimizer row prediction determining physical execution operators
- **TempDB** — system database providing workspace for temporary objects
- **Inline expansion** — optimizer re-evaluating CTE definitions for every query reference

**🧠 Memory hook**
A CTE is a bookmark in a book. A table variable is a sticky note on your monitor. A temporary table is a complete scratch notepad with an index.

**💻 Code**
```sql
-- ✅ CTE: clean inline named query for readability (single statement scope)
WITH BigOrders AS (SELECT OrderId, TotalAmount FROM dbo.Orders WHERE TotalAmount > 1000)
SELECT COUNT(*) FROM BigOrders;

-- ❌ Table variable: lacks column stats (guesses 1 row on big sets)
DECLARE @BigOrders TABLE (OrderId INT, Total DECIMAL(18,2));

-- ✅ Temp table: real TempDB table with column stats and indexes
CREATE TABLE #BigOrders (OrderId INT PRIMARY KEY, Total DECIMAL(18,2));
INSERT INTO #BigOrders SELECT OrderId, TotalAmount FROM dbo.Orders WHERE TotalAmount > 1000;
```

**⚠️ Likely follow-up**
- **Q:** Does a table variable stay purely in memory?
- **A:** No, this is a common myth. Table variables allocate pages in TempDB just like temporary tables, but they do not maintain distribution statistics or trigger recompilations.

**📊 Quick comparison**
| Feature | CTE | Table Variable | Temp Table |
| --- | --- | --- | --- |
| Storage location | None unpersisted query | TempDB and memory cache | TempDB physical pages |
| Statistics | Inherits from base tables | Zero column statistics | Full column statistics |
| Secondary indexes | Not supported | Only PRIMARY / UNIQUE | Fully supported |
| Scope lifetime | Single SQL statement | Current batch or procedure | Current session or proc |
| Ideal data size | Inline query readability | Under 100 rows | Thousands to millions |

**🔬 Under the hood (optional)**
SQL Server 2019 introduced Table Variable Deferred Compilation, compiling execution plans based on actual cardinality rather than the default 1-row guess.

---

# MODULE 2: CORE STORAGE ENGINE & PERFORMANCE ARCHITECTURE (ROUND 1 MUST-KNOWS)

### Topic 1: 8KB Pages, Extents & How Data is Physically Stored

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "SQL Server reads and writes data in fixed **8KB Pages** (8,192 bytes), not individual rows. Eight contiguous pages form a **64KB Extent**. Even if a row has only 10 bytes, SQL Server must load the entire 8KB page into memory. The actual data payload per page is capped at **8,060 bytes** because 96 bytes are reserved for the Page Header and remaining bytes store the Slot Array."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** The atomic unit of physical disk storage and I/O transfer in SQL Server. An 8KB (8,192 bytes) data page contains a 96-byte header, an 8,060-byte data payload area, and a 2-byte-per-row slot array pointing to row byte offsets. Extents are 64KB contiguous blocks of eight 8KB pages allocated uniformly or mixed.
  * **Rubric Keywords / Scoring Criteria:** 8KB Page (8,192 bytes), 96-Byte Page Header, 8,060-Byte Boundary, Slot Array (Row Offset Table), Extents (64KB, Uniform vs Mixed), Buffer Pool Cache Pages, Disk Sector Alignment.
* **🧠 Relatable Everyday Indian Analogy:**
  > Think of SQL Server like a ruled notebook where each sheet is exactly 8KB. You cannot tear off a postage-stamp-sized slip to write one number—you must pull out an entire 8KB sheet. An **Extent** is a packet of 8 sheets bundled together.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Inspect physical page allocation for a table using DMV
SELECT 
    allocated_page_file_id AS FileId,
    allocated_page_page_id AS PageId,
    page_type_desc AS PageType,
    page_level AS BTreeLevel
FROM sys.dm_db_database_page_allocations(
    DB_ID(), OBJECT_ID('dbo.Employees'), NULL, NULL, 'DETAILED'
)
WHERE is_allocated = 1;
```

---

### Topic 2: Heaps vs Clustered Tables (Forwarding Pointers & RID Lookups)

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "A **Heap** is a table without a Clustered Index, storing rows in arbitrary unordered physical pages tracked by Index Allocation Maps (IAM). When rows in a heap expand during updates and no longer fit on their original page, SQL Server leaves a **Forwarding Pointer** and moves the row to a new page, resulting in double I/O. A **Clustered Table** organizes data in a B-Tree structure ordered by the clustering key, eliminating forwarding pointers."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Relational storage organization models. A Heap stores unorganized tuples identified by an 8-byte RID (`File:Page:Slot`) without B-tree sequencing. Clustered tables physically order records into a B-tree whose leaf nodes are the physical pages.
  * **Rubric Keywords / Scoring Criteria:** Heap, Index Allocation Map (IAM), Row Identifier (RID), Forwarding Pointers, Forwarded Records DMV (`sys.dm_db_index_physical_stats`), Clustered B-Tree, RID Lookup vs Key Lookup.
* **🧠 Relatable Everyday Indian Analogy:**
  > A Heap is like a laundry basket where clothes are tossed in random order. To find your blue socks, you must rummage through the entire basket. A Clustered Table is an organized wardrobe where shirts, pants, and socks are neatly arranged in labeled drawers.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Detect Forwarded Records in Heap tables (Severe Performance Bottleneck!)
SELECT 
    OBJECT_NAME(object_id) AS TableName,
    forwarded_record_count,
    avg_fragmentation_in_percent
FROM sys.dm_db_index_physical_stats(DB_ID(), NULL, NULL, NULL, 'DETAILED')
WHERE forwarded_record_count > 0;

-- Senior Fix: Build a Clustered Index to eliminate Heap forwarding pointers!
CREATE CLUSTERED INDEX CIX_HeapFix ON dbo.MyTable(Id);
```

---

### Topic 3: Covering Index with INCLUDE Columns (Eliminating Key Lookups)

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "A **Covering Index** contains every column referenced by a query (filters, joins, grouping, and projection), allowing SQL Server to fulfill the entire query from the index leaf pages without navigating to the base table. By using the `INCLUDE` clause, non-key columns are stored **only at the leaf level**, avoiding index size bloat in root and intermediate B-Tree nodes."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** A non-clustered composite B-tree index architected such that every column referenced in the query exists within the index structure itself. Non-key columns are stored only at the leaf level via the `INCLUDE` clause, bypassing intermediate node expansion and 1,700-byte key size limits.
  * **Rubric Keywords / Scoring Criteria:** Covering Index, `INCLUDE` Clause vs Key Columns, Intermediate Node Size, 1,700-Byte Key Limit, Elimination of Key Lookup, Write Amplification.
* **🧠 Relatable Everyday Indian Analogy:**
  > An ATM receipt that prints both your transaction reference and remaining balance. You don't need to walk inside the bank branch and ask the manager for your balance because the receipt already covers everything you needed.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Eliminate Key Lookup by adding projection columns to INCLUDE
CREATE NONCLUSTERED INDEX IX_Orders_CustomerId_Covering
ON dbo.Orders (CustomerId)
INCLUDE (OrderDate, TotalAmount, Status);
```

---

### Topic 4: Implicit Datatype Conversion (VARCHAR vs NVARCHAR Collation Trap)

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "When comparing two different datatypes in a WHERE clause, SQL Server follows strict **Data Type Precedence**. Because `NVARCHAR` has higher precedence than `VARCHAR`, passing an `NVARCHAR` parameter (such as `N'rajesh'` or default strings in Entity Framework / Dapper) against a `VARCHAR` column forces SQL Server to run `CONVERT_IMPLICIT(NVARCHAR, Col)` on every single row of the table, destroying SARGability and converting an Index Seek into a full table scan."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Automatic data type coercion governed by Microsoft relational data type precedence rules. Lower precedence types (`VARCHAR`) are implicitly converted to higher precedence types (`NVARCHAR`), applying a non-deterministic conversion wrapper over the column attribute.
  * **Rubric Keywords / Scoring Criteria:** Data Type Precedence, `CONVERT_IMPLICIT`, Non-SARGable Coercion, Collation Mismatch, ORM Parameter Mapping (`AddWithValue` anti-pattern).
* **🧠 Relatable Everyday Indian Analogy:**
  > A passport scanner built for Indian Rupees being fed US Dollars. Instead of scanning instantly, the machine must convert every single bill through a currency converter exchange before reading it.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- ❌ Non-SARGable: Parameter is NVARCHAR (N''), column is VARCHAR!
-- Execution Plan shows: CONVERT_IMPLICIT(nvarchar(150), [Email], 0) = @NvarcharParam
SELECT EmployeeId FROM dbo.Employees WHERE Email = N'test@company.com';

-- ✅ SARGable: Correctly typed parameter (Enables Index Seek!)
SELECT EmployeeId FROM dbo.Employees WHERE Email = 'test@company.com';
```

---

### Topic 5: Parameter Sniffing in Plain English & 4 Everyday Fixes

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "Parameter Sniffing occurs when the Query Optimizer inspects the parameters passed during the **first execution** of a stored procedure, creates an execution plan optimized for those specific values, and stores it in the plan cache. If subsequent executions supply parameters with radically different data volumes (data skew), the cached plan suffers severe degradation. The 4 senior remedies are: `OPTIMIZE FOR (@var UNKNOWN)`, `OPTION (RECOMPILE)`, local variable decoupling, and Plan Guides."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Caching and re-execution of a query execution plan compiled against the initial parameter histogram cardinality. Parameter skew across invocations leads to suboptimal plan execution when selectivity diverges from initial compilation.
  * **Rubric Keywords / Scoring Criteria:** Query Compilation, Plan Cache, Parameter Skew, 4 Production Remedies: `OPTION (RECOMPILE)`, `OPTIMIZE FOR UNKNOWN`, Local Variable Decoupling, Plan Guides / Query Store.
* **🧠 Relatable Everyday Indian Analogy:**
  > Ordering transport: If the first passenger is 1 person, the system books a 2-wheeler scooter. If the next booking is a cricket team of 15 people with luggage, the app blindly sends the same scooter because it cached the first trip's plan!
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Production Fix 1: Optimize for Unknown (Stable average plan)
CREATE PROCEDURE dbo.usp_GetOrdersByTenant @TenantId INT
AS
BEGIN
    SELECT OrderId, TotalAmount FROM dbo.Orders
    WHERE TenantId = @TenantId
    OPTION (OPTIMIZE FOR (@TenantId UNKNOWN));
END;

-- Production Fix 2: Local Variable Decoupling (Breaks parameter sniffing)
CREATE PROCEDURE dbo.usp_GetOrdersByTenant_LocalVar @TenantId INT
AS
BEGIN
    DECLARE @LocalTenant INT = @TenantId;
    SELECT OrderId, TotalAmount FROM dbo.Orders
    WHERE TenantId = @LocalTenant;
END;
```

---

### Topic 6: Concurrency & Lock Modes (Shared S vs Exclusive X vs Update U Locks)

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "SQL Server uses locks to control concurrent data access. **Shared (S) Locks** are acquired for read operations and are compatible with other Shared locks. **Exclusive (X) Locks** are acquired for write operations (`INSERT`, `UPDATE`, `DELETE`) and are completely incompatible with all other locks. **Update (U) Locks** are hybrid intent-to-update locks placed during the initial read phase of an update statement to prevent classic conversion deadlocks."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Concurrency control primitives enforcing serializability and transaction isolation. Managed by the SQL Server Lock Manager via a compatibility matrix spanning granularities (Row, Page, Table) and modes (S, X, U, Intent IS/IX/SIX).
  * **Rubric Keywords / Scoring Criteria:** Lock Compatibility Matrix, Shared (S), Exclusive (X), Update (U) conversion lock, Intent Locks (IS, IX), Deadlock Prevention (`UPDLOCK`).
* **🧠 Relatable Everyday Indian Analogy:**
  > An office noticeboard: 50 people can read the board simultaneously (`Shared S`). But if the admin wants to erase and rewrite the board, everyone must step back (`Exclusive X`). An `Update U` lock is the admin standing in front of the board with a marker in hand, reading before writing so nobody else grabs the marker.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Senior Concurrency Pattern: Prevent read-modify-write deadlocks using UPDLOCK
BEGIN TRANSACTION;
    -- Aquires Update lock upfront, preventing concurrent sessions from racing to X lock
    SELECT Balance 
    FROM dbo.BankAccounts WITH (UPDLOCK, ROWLOCK)
    WHERE AccountId = @AccountId;

    UPDATE dbo.BankAccounts 
    SET Balance = Balance - @Amount 
    WHERE AccountId = @AccountId;
COMMIT TRANSACTION;
```

---

### Topic 7: Lock Escalation Mechanics (~5,000 Lock Threshold)

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "Lock Escalation is an automated memory-protection mechanism where SQL Server converts fine-grained row or page locks into a single coarse-grained **Table Lock** (`TABLOCKX` or `TABLOCK`). Escalation is triggered when a single transaction acquires exceeding **~5,000 locks** on a single table. It saves RAM (each lock consumes 96 bytes) but completely crushes concurrency by blocking all other sessions."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Algorithmic conversion of fine-grained locks (Row/Key/Page) to coarse-grained locks (Table) triggered by memory thresholds (~5,000 locks per reference). Managed via table properties (`LOCK_ESCALATION = AUTO / TABLE / DISABLE`).
  * **Rubric Keywords / Scoring Criteria:** 5,000 Lock Threshold, Memory Conservation (96 bytes per lock object), Lock Escalation Event (`sys.dm_tran_locks`), Batching via `TOP (4000)`.
* **🧠 Relatable Everyday Indian Analogy:**
  > A hotel manager holding keys to 50 individual rooms. When one group books 100 rooms, instead of carrying 100 heavy keys, the manager puts a chain across the entire hotel floor and locks the master gate!
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Senior Batching Pattern to avoid reaching 5,000 locks
DECLARE @RowsDeleted INT = 1;

WHILE @RowsDeleted > 0
BEGIN
    DELETE TOP (4000) -- Safely below 5,000 lock escalation threshold!
    FROM dbo.AuditLogs
    WHERE LogDate < DATEADD(year, -2, GETDATE());

    SET @RowsDeleted = @@ROWCOUNT;
    CHECKPOINT; -- Truncates inactive VLF space in simple recovery
END;
```

---

### Topic 8: Deadlocks: What They Are, Detection (Error 1205), and Fixes

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "A Deadlock occurs when two or more transactions have a cyclic dependency, each holding a lock that the other needs to proceed. Neither can advance, violating Coffman's circular wait condition. SQL Server's background **Lock Monitor thread** detects the cycle every 5 seconds, selects the transaction with the lowest rollback cost as the **deadlock victim**, rolls it back, and returns **Error 1205** to the client."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** A cyclic concurrency block where sessions form a closed cycle in the lock wait-for graph. Detected by the lock monitor thread; resolved by terminating the lowest `DEADLOCK_PRIORITY` or least expensive rollback transaction.
  * **Rubric Keywords / Scoring Criteria:** Circular Wait-For Graph, Lock Monitor Thread (polling 100ms–5000ms), Error 1205, Deadlock Victim, Extended Events `system_health`, Consistent Object Access Order.
* **🧠 Relatable Everyday Indian Analogy:**
  > Two cars driving from opposite ends into a narrow one-way Indian street: Car A blocks Car B from moving forward, and Car B blocks Car A. Neither can advance until traffic police forces one car to reverse out (`Rollback`).
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Deadlock Prevention Rule: ALWAYS access tables in identical alphabetical order!
-- Transaction 1 AND Transaction 2 MUST both follow: Accounts -> Transactions
BEGIN TRANSACTION;
    UPDATE dbo.Accounts SET Balance = Balance - 100 WHERE AccountId = 1;
    UPDATE dbo.Transactions SET Status = 'Completed' WHERE TxId = 500;
COMMIT TRANSACTION;
```

---

### Topic 9: Read Committed Snapshot Isolation (RCSI) vs Snapshot Isolation

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "Both RCSI and Snapshot Isolation eliminate reader-writer blocking by serving committed row versions from the **TempDB Version Store**. Under **RCSI**, readers see the last committed version at the **statement level** without holding Shared locks. Under **Snapshot Isolation**, readers see the committed snapshot as of the **start of the transaction**, providing repeatable reads but introducing update-conflict errors if concurrent writes touch the same row."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Multi-Version Concurrency Control (MVCC) implementations in SQL Server. RCSI evaluates statement-level consistency; Snapshot Isolation evaluates transaction-level consistency with optimistic first-committer-wins conflict detection.
  * **Rubric Keywords / Scoring Criteria:** MVCC, TempDB Version Store, 14-Byte Row Pointer Overhead, Statement-Level vs Transaction-Level Snapshot, Elimination of Shared (S) locks, Update Conflict Error 3960.
* **🧠 Relatable Everyday Indian Analogy:**
  > Photocopying a document: Instead of reading the master paper while the author is trying to edit it with a pen (blocking), the office boy gives you a photocopy of how it looked 1 minute ago. You read your copy peacefully while the author continues writing.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Enable RCSI cleanly in a maintenance window (use NO_WAIT instead of killing active sessions abruptly)
ALTER DATABASE HighVolumeDB 
SET READ_COMMITTED_SNAPSHOT ON 
WITH NO_WAIT;
```

---

### Topic 10: TempDB Mechanics & Row Versioning Trade-Off

* **⚡ Crisp, Direct Answer (30-Second Interview Pitch):**
  > "While RCSI eliminates shared locks and blocking, it introduces a trade-off: **TempDB Version Store overhead**. Every update or delete on a versioned table writes a 14-byte pointer to the data row and appends the before-image to the TempDB Version Store. If TempDB is under-provisioned on slow disks or lacks multiple equally sized data files, GAM/SGAM page latch contention will degrade the entire SQL Server instance."
* **🎯 Formal Definition & Rubric Keywords Interviewers Want to Hear:**
  * **Formal Definition:** Physical storage implications of row versioning. 14 bytes appended to row headers pointing to version chains in TempDB allocation pages. Garbage collection managed asynchronously by a background version cleaner thread.
  * **Rubric Keywords / Scoring Criteria:** TempDB Version Store, 14-Byte Row Expansion, Page Split amplification, Asynchronous Version Cleaner, Allocation Contention (PFS/GAM/SGAM), Multi-File TempDB Rule.
* **🧠 Relatable Everyday Indian Analogy:**
  > An office recycling bin: If 500 employees shred drafts into one small wastepaper basket in the corridor, the corridor overflows with paper scraps unless the cleaning crew empties the bin continuously.
* **💻 Clean, Runnable T-SQL Code Snippet:**
```sql
-- Monitor TempDB Version Store space consumption
SELECT 
    version_store_reserved_page_count * 8 / 1024 AS VersionStore_MB,
    current_transaction_count AS ActiveSnapshotTransactions
FROM sys.dm_tran_top_version_generators;
```

---

---

# MODULE 3: 15 HIGH-FREQUENCY RAPID-FIRE SCREENING QUESTIONS

## Q16: What is a page split and how does it impact SQL Server performance?
*Commonly asked at: Microsoft, Amazon, Barclays, TCS*

**⚡ One-line answer**
**Page split** means SQL Server allocating a new page and moving half the rows when a page fills.

**🗣️ Spoken answer (30–45 seconds)**
A **page split** happens when an 8 KB data page fills up and a new row tries to insert into the middle. SQL creates a fresh page and moves half the rows over, causing heavy log writes and half-empty pages (**internal fragmentation**). Setting an **index fill factor** like 80 leaves breathing room on pages so new inserts fit without splitting.

**🎯 Terms the interviewer listens for**
- ⭐ **Page split** — allocating new page and shifting rows when space fills
- ⭐ **Internal fragmentation** — scattered empty space inside pages increasing read I/O
- ⭐ **Index fill factor** — percentage of free space left on leaf pages during rebuilds
- **8 KB page** — fundamental physical storage unit in SQL Server
- **Transaction log bloat** — excessive log generation caused by moving page data
- **B-tree relink** — updating doubly-linked page pointers across index leaf chain

**🧠 Memory hook**
A page split is like an overstuffed binder ring breaking open. You must buy another binder and move half your sheets to make space.

**💻 Code**
```sql
-- ❌ Default 100% fill factor triggers immediate splits
CREATE NONCLUSTERED INDEX IX_Bad ON dbo.Transactions(RefCode);

-- ✅ Fill factor 80 leaves free headroom for updates
ALTER INDEX ALL ON dbo.Transactions 
REBUILD WITH (FILLFACTOR = 80);
```

**⚠️ Likely follow-up**
- **Q:** Does an append-only sequential identity key trigger page splits?
- **A:** No. When new rows append sequentially at the end of the table, SQL Server simply allocates new empty pages at the end, avoiding mid-page 50-50 splits.

**📊 Quick comparison**
| Aspect | Mid-Page Split | End-Page Allocation |
| --- | --- | --- |
| Row movement | Moves 50% of rows | Zero existing rows moved |
| Logging cost | High transaction logging | Minimal page allocation logging |
| Fragmentation | Causes internal fragmentation | Keeps pages contiguous |
| Trigger cause | Random key inserts | Sequential monotonic inserts |
| Remedy | Configure index fill factor | Default architecture choice |

**🔬 Under the hood (optional)**
A mid-page split generates log records for page allocation, row copying, and previous/next pointer adjustments across both the leaf and parent intermediate pages.

---

## Q17: What is the difference between PAGELATCH_* and PAGEIOLATCH_* wait types?
*Commonly asked at: Barclays, Wells Fargo, Morgan Stanley, Amazon*

**⚡ One-line answer**
**PAGELATCH** means thread synchronization waiting for in-memory buffer pages already residing in RAM.

**🗣️ Spoken answer (30–45 seconds)**
A **PAGELATCH** wait means threads are fighting over a page already sitting in RAM—usually TempDB contention or heavy concurrent inserts onto one page. A **PAGEIOLATCH** wait means a thread is stuck waiting for an 8 KB page to be read off disk into RAM. High PAGEIOLATCH points to slow storage, missing indexes, or a **buffer pool cache** short on memory. Fixing table scans usually clears PAGEIOLATCH waits fast.

**🎯 Terms the interviewer listens for**
- ⭐ **PAGELATCH** — thread synchronization wait for pages already resident in RAM
- ⭐ **PAGEIOLATCH** — wait type incurred while reading pages from physical storage
- ⭐ **Buffer pool cache** — database memory area caching data pages in RAM
- **Allocation map contention** — thread contention on PFS and GAM tracking pages
- **Disk I/O latency** — time delay transferring pages from physical storage hardware
- **Wait statistics** — server metrics diagnosing thread execution bottlenecks and delays

**🧠 Memory hook**
PAGELATCH is waiting for a coworker to finish reading a sheet on the desk. PAGEIOLATCH is waiting for someone to bring the file from the basement archive.

**💻 Code**
```sql
-- ❌ Ignoring latch wait types in DMV analysis
SELECT * FROM sys.dm_os_wait_stats;

-- ✅ Diagnostic query isolating storage vs memory latch waits
SELECT wait_type, waiting_tasks_count, wait_time_ms
FROM sys.dm_os_wait_stats
WHERE wait_type LIKE 'PAGE%LATCH%'
ORDER BY wait_time_ms DESC;
```

**⚠️ Likely follow-up**
- **Q:** How do you resolve severe TempDB PAGELATCH_UP waits?
- **A:** Add multiple equally-sized TempDB data files matching CPU cores up to 8, and enable trace flag 1118 or use modern SQL Server default uniform extents.

**📊 Quick comparison**
| Wait Type | Page Location | Primary Cause | Resolution |
| --- | --- | --- | --- |
| PAGELATCH_* | In Buffer Pool RAM | Memory concurrency contention | Optimize code or TempDB files |
| PAGEIOLATCH_* | On physical storage | Disk I/O latency | Add indexes or faster storage |

**🔬 Under the hood (optional)**
SQL Server acquires non-blocking latches to protect memory data structures during pointer updates. Once the page is in memory, I/O latches convert to standard memory latches.

---

## Q18: Why is a random GUID dangerous as a clustered index key?
*Commonly asked at: Microsoft, Amazon, Cognizant, Infosys*

**⚡ One-line answer**
**Random GUID** means an unordered 16-byte identifier that scatters insertions across random middle leaf pages.

**🗣️ Spoken answer (30–45 seconds)**
A **random GUID** from `NEWID()` is a 16-byte unordered ID, so new rows land randomly in middle index pages instead of at the end. That causes nonstop **mid-page splits**, heavy **internal fragmentation**, and slow transaction logs. Worse, every non-clustered index copies that huge 16-byte clustered key, bloating table size. Switching to sequential `BIGINT IDENTITY` or `NEWSEQUENTIALID()` stopped page splits and boosted insert speed fourfold.

**🎯 Terms the interviewer listens for**
- ⭐ **Random GUID** — unordered 16-byte identifier scattering table inserts randomly across pages
- ⭐ **Mid-page split** — page split allocating new pages and shifting existing records
- ⭐ **Internal fragmentation** — wasted space within pages causing expanded storage and I/O
- **NEWSEQUENTIALID** — function generating sequential GUIDs appending to table end
- **Row locator** — clustering key stored in every non-clustered index leaf
- **Clustered key width** — byte size of primary clustering column affecting secondary indexes

**🧠 Memory hook**
Inserting random GUIDs is like shelving books by ISBN digits instead of title: you constantly have to shift books between full shelves to make space.

**💻 Code**
```sql
-- ❌ Random GUID forces mid-page splits on inserts
CREATE TABLE dbo.BadTable (
    Id UNIQUEIDENTIFIER DEFAULT NEWID() PRIMARY KEY CLUSTERED
);

-- ✅ Sequential GUID appends rows to table tail
CREATE TABLE dbo.GoodTable (
    Id UNIQUEIDENTIFIER DEFAULT NEWSEQUENTIALID() PRIMARY KEY CLUSTERED
);
```

**⚠️ Likely follow-up**
- **Q:** Why does a wide clustered key hurt secondary non-clustered indexes?
- **A:** Because non-clustered indexes store the clustered key as their row locator in every single leaf record, a wide key inflates the size of all secondary indexes.

**📊 Quick comparison**
| Clustered Key | Insert Pattern | Page Splits | Index Size |
| --- | --- | --- | --- |
| NEWID() GUID | Random mid-page | Frequent 50-50 splits | High 16-byte bloat |
| NEWSEQUENTIALID() | Sequential append | Minimal page splits | High 16-byte bloat |
| BIGINT IDENTITY | Sequential append | Zero mid-page splits | Compact 8-byte key |
| INT IDENTITY | Sequential append | Zero mid-page splits | Compact 4-byte key |

**🔬 Under the hood (optional)**
Sequential GUIDs are generated based on the network card MAC address and timestamp. They prevent splits until the SQL Server service restarts and creates a new baseline.

---

## Q19: What is a memory grant and what causes TempDB spills?
*Commonly asked at: Amazon, Microsoft, Wells Fargo, Barclays*

**⚡ One-line answer**
**Memory grant** means workspace RAM allocated to a query for sorting or hash join operations.

**🗣️ Spoken answer (30–45 seconds)**
A **memory grant** is temporary RAM reserved upfront for sorting or hash joins. SQL picks the size using **cardinality estimation**—guessing how many rows will match based on statistics. If stale stats guess 100 rows when 1,000,000 rows arrive, the grant is too small. Excess rows spill onto disk, causing a slow **TempDB spill**. Updating statistics restored accurate grants and dropped query time from 40 seconds to 200 ms.

**🎯 Terms the interviewer listens for**
- ⭐ **Memory grant** — workspace RAM reserved for sort and hash operations
- ⭐ **Cardinality estimation** — predicted row count guiding optimizer plan choices and memory
- ⭐ **TempDB spill** — overflow of sort or hash data onto disk pages
- **Sort warning** — execution plan warning indicating intermediate data spilled to disk
- **Resource semaphore** — engine mechanism managing available workspace memory grants
- **Statistics update** — refreshing column distribution histograms to improve cardinality estimates

**🧠 Memory hook**
A memory grant is booking table seats at a wedding. If your guest estimate is too low, extra guests must stand outside in the rain.

**💻 Code**
```sql
-- ❌ Stale statistics produce tiny memory grant and spill
SELECT CustomerId, SUM(TotalAmount) FROM dbo.Orders
GROUP BY CustomerId ORDER BY SUM(TotalAmount) DESC;

-- ✅ Updating statistics fixes cardinality and memory grants
UPDATE STATISTICS dbo.Orders WITH FULLSCAN;
```

**⚠️ Likely follow-up**
- **Q:** What happens if a query requests a memory grant that is too large?
- **A:** An excessive memory grant wastes memory and forces concurrent queries to wait on the RESOURCE_SEMAPHORE wait type, degrading overall server concurrency and throughput.

**📊 Quick comparison**
| Scenario | Root Cause | Impact | Diagnostic Warning |
| --- | --- | --- | --- |
| Undersized Grant | Low row estimate | Spills to TempDB disk | Sort/Hash Warning |
| Oversized Grant | High row estimate | Starves other queries | RESOURCE_SEMAPHORE |
| Optimal Grant | Accurate statistics | Runs entirely in RAM | Zero warnings |

**🔬 Under the hood (optional)**
SQL Server 2019 Memory Grant Feedback dynamically corrects memory grant sizing across executions, adjusting memory requests up or down based on observed spills or waste.

---

## Q20: What does the CXPACKET wait type signify and how is it tuned?
*Commonly asked at: Barclays, Microsoft, Amazon, Cognizant*

**⚡ One-line answer**
**CXPACKET** means worker threads in a parallel execution plan are waiting to synchronize at exchange operators.

**🗣️ Spoken answer (30–45 seconds)**
**CXPACKET** simply means faster parallel worker threads finished early and are waiting for a slower sibling thread to finish. High waits usually mean uneven data or small OLTP queries parallelizing when they shouldn't. Instead of turning off parallelism completely, raise **Cost Threshold for Parallelism** from the default 5 up to 50, and cap **MAXDOP** (e.g. 4 or 8). That stops tiny queries from wasting CPU threads.

**🎯 Terms the interviewer listens for**
- ⭐ **CXPACKET** — wait type occurring when parallel worker threads synchronize
- ⭐ **Cost Threshold for Parallelism** — minimum cost required before optimizer considers parallel plans
- ⭐ **MAXDOP** — configuration setting limiting maximum processor cores per query
- **Exchange operator** — plan iterator distributing and synchronizing parallel data streams
- **CXCONSUMER** — normal consumer thread wait type separated in modern versions
- **Thread skew** — uneven row volume distribution across parallel worker threads

**🧠 Memory hook**
CXPACKET is like a rowing crew: if one rower lags behind, the other rowers must wait with oars raised at the finish line.

**💻 Code**
```sql
-- ❌ Default threshold of 5 parallelizes trivial short queries
EXEC sp_configure 'cost threshold for parallelism', 5;

-- ✅ Threshold 50 reserves parallelism for heavy queries
EXEC sp_configure 'show advanced options', 1; RECONFIGURE;
EXEC sp_configure 'cost threshold for parallelism', 50; RECONFIGURE;
```

**⚠️ Likely follow-up**
- **Q:** Should CXPACKET waits always be eliminated?
- **A:** No. CXPACKET is normal in parallel queries. However, if CXPACKET dominates server waits and queries suffer from thread skew, tune MAXDOP and cost threshold.

**📊 Quick comparison**
| Setting | Default Value | Recommended Value | Impact |
| --- | --- | --- | --- |
| Cost Threshold | 5 | 50 | Prevents trivial parallelism |
| MAXDOP | 0 (All cores) | Max 8 per NUMA node | Reduces CPU context switching |
| CXPACKET Wait | High on bad plans | Low on tuned plans | Reflects thread synchronization |

**🔬 Under the hood (optional)**
SQL Server 2016 SP2 separated normal coordinator waits into CXCONSUMER, leaving CXPACKET to track actual thread synchronization latency and work skew.

---

## Q21: What is the difference between OPTIMIZE FOR UNKNOWN and OPTION (RECOMPILE)?
*Commonly asked at: Microsoft, Amazon, Barclays, TCS*

**⚡ One-line answer**
**OPTION (RECOMPILE)** means the optimizer generates a fresh execution plan on every invocation using exact runtime parameters.

**🗣️ Spoken answer (30–45 seconds)**
**OPTION (RECOMPILE)** builds a brand-new execution plan on every run using the exact parameters passed—great for rare reports, yet expensive in CPU for busy APIs. **OPTIMIZE FOR UNKNOWN** builds one balanced plan from average column density instead of the first caller's skewed value. That single plan stays safely in the **plan cache** for fast reuse, fixing parameter sniffing on high-traffic OLTP stored procedures.

**🎯 Terms the interviewer listens for**
- ⭐ **OPTION (RECOMPILE)** — hint forcing fresh compilation using exact runtime parameters
- ⭐ **OPTIMIZE FOR UNKNOWN** — hint compiling plan based on average column density
- ⭐ **Plan cache** — in-memory repository storing compiled plans for repeated execution
- **Parameter sniffing** — optimizer caching plans based on initial execution parameters
- **Compilation CPU overhead** — processor cost incurred when generating new execution plans
- **Density vector** — statistical measure of column uniqueness used for averages

**🧠 Memory hook**
OPTION (RECOMPILE) is tailoring a bespoke suit for every single meeting. OPTIMIZE FOR UNKNOWN is buying a comfortable standard medium size off the rack.

**💻 Code**
```sql
-- ❌ High CPU compilation overhead on frequent calls
SELECT * FROM dbo.Orders WHERE Status = @Status OPTION (RECOMPILE);

-- ✅ Single stable plan compiled from average statistical density
SELECT * FROM dbo.Orders WHERE Status = @Status 
OPTION (OPTIMIZE FOR (@Status UNKNOWN));
```

**⚠️ Likely follow-up**
- **Q:** When is OPTION (RECOMPILE) strictly preferred over OPTIMIZE FOR UNKNOWN?
- **A:** For complex reporting queries or overnight batch procedures running infrequently with wildly varying parameter ranges, where finding the optimal plan outweighs compilation CPU cost.

**📊 Quick comparison**
| Feature | OPTION (RECOMPILE) | OPTIMIZE FOR UNKNOWN |
| --- | --- | --- |
| Compilation cost | Incurred every execution | One-time initial compilation |
| Plan caching | Never cached in memory | Cached for subsequent reuse |
| Parameter awareness | Inspects exact parameter | Uses average column density |
| Best workload | Infrequent heavy reports | High-throughput OLTP calls |

**🔬 Under the hood (optional)**
OPTION (RECOMPILE) allows the optimizer to replace parameters with literal constants during compilation, enabling dead-code branch elimination that static plans cannot perform.

---

## Q22: How does SQL Server maintain statistics and when do they become stale?
*Commonly asked at: Microsoft, Amazon, Infosys, Cognizant*

**⚡ One-line answer**
**Statistics** means metadata objects containing distribution histograms and density vectors that guide query optimization.

**🗣️ Spoken answer (30–45 seconds)**
**Statistics** are small summaries SQL Server keeps on row counts and value spread (a 200-step **histogram**). The optimizer uses them for **cardinality estimation**—guessing how many rows match so it picks Seek vs Scan or Nested Loop vs Hash Join. Auto-update runs after ~20% changes on small tables, or `SQRT(1000 * rows)` on huge tables; stale stats cause bad plans.

**🎯 Terms the interviewer listens for**
- ⭐ **Statistics** — metadata objects modeling column value distributions and densities
- ⭐ **Histogram** — distribution model storing frequencies across up to 200 intervals
- ⭐ **Cardinality estimation** — predicted row counts guiding execution operator selection
- **Dynamic update threshold** — row modification threshold triggering automatic background statistics updates
- **Density vector** — metric measuring column uniqueness for multi-column index grouping
- **Ascending key problem** — new identity values falling outside current histogram maximum range

**🧠 Memory hook**
Statistics are like a city traffic map. If the city adds ten thousand new cars, the old map leads navigation systems straight into traffic jams.

**💻 Code**
```sql
-- ❌ Outdated sample size leads to poor cardinality estimates
UPDATE STATISTICS dbo.Transactions;

-- ✅ Full scan builds accurate histogram across all rows
UPDATE STATISTICS dbo.Transactions WITH FULLSCAN;
```

**⚠️ Likely follow-up**
- **Q:** What is the ascending key problem in SQL Server statistics?
- **A:** When new rows append monotonically increasing keys like dates or identities, queries filtering for today find zero rows in the histogram, resulting in single-row plan estimates.

**📊 Quick comparison**
| Aspect | Auto-Update Statistics | Manual FULLSCAN Maintenance |
| --- | --- | --- |
| Execution trigger | Triggered when threshold crossed | Triggered by scheduled job |
| Sample rate | Default dynamic sampling | Evaluates all table rows |
| Overhead | Occurs during query compilation | Scheduled during maintenance window |
| Accuracy | Approximation on large tables | Exact histogram distribution |

**🔬 Under the hood (optional)**
Since SQL Server 2016, the threshold to trigger auto-update statistics is dynamic: roughly the square root of 500 times total table rows.

---

## Q23: What is the difference between a Filtered Index and an Indexed View?
*Commonly asked at: Amazon, Barclays, Wipro, Accenture*

**⚡ One-line answer**
**Filtered index** means a non-clustered index that indexes a row subset using a static WHERE clause.

**🗣️ Spoken answer (30–45 seconds)**
A standard view is a virtual table that stores only the SQL query and runs on every read. An **indexed view** (materialized view) stores precomputed joins or aggregates physically on disk with a unique clustered index (requiring **SCHEMABINDING**), making heavy reads fast at the cost of write overhead. A **filtered index** indexes only a `WHERE` slice of one table, saving space and writes.

**🎯 Terms the interviewer listens for**
- ⭐ **Filtered index** — non-clustered index storing row subset defined by WHERE filter
- ⭐ **Indexed view** — query result set physically materialized to disk as clustered B-tree
- ⭐ **SCHEMABINDING** — view attribute locking underlying table schema from breaking modifications
- **Partial indexing** — indexing only qualified rows meeting specific business conditions
- **Materialized view** — precomputed joins and aggregations persisted physically on disk
- **Write amplification** — extra I/O incurred maintaining index during base table writes

**🧠 Memory hook**
A filtered index is a VIP guest list containing only active members. An indexed view is a pre-calculated sales dashboard printed on paper every morning.

**💻 Code**
```sql
-- ✅ Filtered Index: small non-clustered index on active rows only
CREATE NONCLUSTERED INDEX IX_ActiveOrders ON dbo.Orders(OrderDate) WHERE Status = 'Pending';

-- ✅ Indexed View: physically materializes aggregates on disk (needs SCHEMABINDING)
CREATE VIEW dbo.vw_DailySales WITH SCHEMABINDING AS
SELECT OrderDate, COUNT_BIG(*) AS Cnt, SUM(TotalAmount) AS Total FROM dbo.Orders GROUP BY OrderDate;
GO
CREATE UNIQUE CLUSTERED INDEX CIX_DailySales ON dbo.vw_DailySales(OrderDate);
```

**⚠️ Likely follow-up**
- **Q:** Why must an indexed view be created with SCHEMABINDING?
- **A:** SCHEMABINDING binds the view to underlying table schemas, preventing column drops or type modifications that would invalidate the materialized clustered B-Tree on disk.

**📊 Quick comparison**
| Feature | Filtered Index | Indexed View |
| --- | --- | --- |
| Source tables | Strictly single table | Can join multiple tables |
| Aggregations | Does not pre-aggregate | Can persist SUM and COUNT_BIG |
| Clustered index | Non-clustered only | Requires unique clustered index |
| Storage overhead | Very small footprint | Higher storage footprint |
| Maintenance cost | Low write overhead | Higher write amplification |

**🔬 Under the hood (optional)**
In Standard Edition, queries must reference the indexed view directly with the NOEXPAND table hint to use the materialized index, whereas Enterprise matches queries automatically.

---

## Q24: What are the dangers of using NOLOCK or READ UNCOMMITTED in production?
*Commonly asked at: Wells Fargo, Barclays, JPMorgan Chase, Amazon*

**⚡ One-line answer**
**NOLOCK** means a query hint reading uncommitted data without shared locks, risking dirty reads and missed records.

**🗣️ Spoken answer (30–45 seconds)**
`WITH (NOLOCK)` runs queries under `READ UNCOMMITTED`, reading data without acquiring shared locks—meaning it reads uncommitted data. While it reduces lock contention on busy tables, it risks **dirty reads** (seeing data that later changes or rolls back) and skipped or duplicate rows during page splits. Instead of `NOLOCK`, turn on **Read Committed Snapshot Isolation (RCSI)** so readers read clean snapshots without blocking writers.

**🎯 Terms the interviewer listens for**
- ⭐ **NOLOCK** — table hint bypassing shared locks and reading uncommitted rows
- ⭐ **Dirty read** — reading modified data that is subsequently rolled back
- ⭐ **Read Committed Snapshot Isolation (RCSI)** — database option providing non-blocking reads using row versioning
- **Allocation scan error** — skipping or duplicating records during concurrent page splits
- **Shared read lock** — lock ensuring readers view only committed data pages
- **TempDB version store** — storage area maintaining previous row images for RCSI

**🧠 Memory hook**
Using NOLOCK in a bank is like counting cash while someone is actively putting money in and taking it out of the till.

**💻 Code**
```sql
-- ❌ Reading uncommitted rows risking phantom balances
SELECT Balance FROM dbo.Accounts WITH (NOLOCK) WHERE AccId = 100;

-- ✅ Enable RCSI database option for safe non-blocking reads
ALTER DATABASE BankingDB SET READ_COMMITTED_SNAPSHOT ON;
SELECT Balance FROM dbo.Accounts WHERE AccId = 100;
```

**⚠️ Likely follow-up**
- **Q:** How does RCSI provide non-blocking reads without the dangers of NOLOCK?
- **A:** RCSI stores previous row versions in the TempDB version store. Readers read consistent committed snapshot versions without taking shared locks and without seeing uncommitted dirty data.

**📊 Quick comparison**
| Isolation / Hint | Dirty Reads | Missing Rows | Blocks Writers |
| --- | --- | --- | --- |
| NOLOCK Hint | Possible | Possible during splits | Never blocks writers |
| READ COMMITTED | Prevented | Prevented | Blocks concurrent writers |
| RCSI Snapshot | Prevented | Prevented | Never blocks writers |

**🔬 Under the hood (optional)**
A NOLOCK query performs an allocation order scan using IAM pages. If a concurrent transaction moves a row to a higher-numbered page during a split, the reader visits that row twice.

---

## Q25: What does SET NOCOUNT ON do and why should it be used?
*Commonly asked at: TCS, Infosys, Cognizant, Wipro*

**⚡ One-line answer**
**SET NOCOUNT ON** means suppressing DONE_IN_PROC network tokens that transmit rows-affected counts back to client applications.

**🗣️ Spoken answer (30–45 seconds)**
**SET NOCOUNT ON** stops SQL Server from sending *"X rows affected"* messages back after every statement inside a stored procedure. Each extra message is a **DONE_IN_PROC token** that adds **network round-trip latency** in loops and can confuse C# data readers. Turning it on cuts network chatter while keeping `@@ROWCOUNT` working normally inside SQL. Putting it at the top of every proc fixed our intermittent ADO.NET bugs.

**🎯 Terms the interviewer listens for**
- ⭐ **SET NOCOUNT ON** — directive suppressing rows-affected status messages sent to clients
- ⭐ **DONE_IN_PROC token** — network protocol message transmitting statement completion row counts
- ⭐ **Network round-trip latency** — network transmission overhead caused by extra status packets
- **Client driver parser** — ORM or database provider reading response stream tokens
- **Batch execution** — executing multiple statements sequentially within one procedure call
- **@@ROWCOUNT** — system function returning count of rows affected by previous statement

**🧠 Memory hook**
Leaving NOCOUNT OFF is like a courier ringing your doorbell to say 'delivered 1 box' after each single parcel instead of delivering everything quietly.

**💻 Code**
```sql
-- ❌ Sends row-count tokens on every statement in loop
CREATE PROCEDURE dbo.ProcessOrders_Old AS
BEGIN UPDATE dbo.Orders SET Processed = 1 WHERE Processed = 0; END;

-- ✅ Suppresses status messages and optimizes network traffic
CREATE PROCEDURE dbo.ProcessOrders_Fast AS
BEGIN
    SET NOCOUNT ON;
    UPDATE dbo.Orders SET Processed = 1 WHERE Processed = 0;
END;
```

**⚠️ Likely follow-up**
- **Q:** Does SET NOCOUNT ON affect the value of @@ROWCOUNT?
- **A:** No. SET NOCOUNT ON only suppresses network communication to the client. The internal @@ROWCOUNT function continues to return the exact number of rows affected by the preceding statement.

**📊 Quick comparison**
| Setting | Network Packets | @@ROWCOUNT Value | Client Behavior |
| --- | --- | --- | --- |
| SET NOCOUNT OFF | Sends token per statement | Works normally | Receives rows affected |
| SET NOCOUNT ON | Suppresses tokens | Works normally | Clean result stream |

**🔬 Under the hood (optional)**
Under TDS (Tabular Data Stream), each statement execution appends a DONE_IN_PROC token to the response buffer, consuming network bytes and requiring client parsing.

---

## Q26: What is the difference between DATETIME and DATETIME2?
*Commonly asked at: Microsoft, Amazon, Accenture, LTIMindtree*

**⚡ One-line answer**
**DATETIME2** is an ANSI-compliant date type offering configurable precision down to 100 nanoseconds and smaller storage footprint.

**🗣️ Spoken answer (30–45 seconds)**
**DATETIME2** is the modern date type supporting dates from year 0001 to 9999 and configurable **nanosecond precision** (down to 100 ns) in just 6 to 8 bytes. Legacy `DATETIME` always takes 8 bytes, starts at year 1753, and suffers from **millisecond rounding**—snapping fractional seconds to `.000`, `.003`, or `.007`. Always pick `DATETIME2` for new tables; switching to `DATETIME2(3)` fixed financial audit timestamp mismatches while saving space.

**🎯 Terms the interviewer listens for**
- ⭐ **DATETIME2** — modern date type supporting high precision and expanded date ranges
- ⭐ **Nanosecond precision** — fractional second accuracy configurable down to 100 nanoseconds
- ⭐ **Millisecond rounding** — legacy DATETIME rounding fractional seconds to increments of 3.33ms
- **Storage footprint** — physical byte size scaling with precision in DATETIME2
- **ANSI SQL compliance** — conformance to international SQL standards for date types
- **DATETIME** — legacy 8-byte date type starting at year 1753

**🧠 Memory hook**
DATETIME is an old kitchen clock that ticks every few seconds. DATETIME2 is a digital stopwatch accurate down to nanoseconds.

**💻 Code**
```sql
-- ❌ DATETIME rounds 23:59:59.999 up into the next day
DECLARE @dt DATETIME = '2026-12-31 23:59:59.999';
SELECT @dt AS Result; -- Displays 2027-01-01 00:00:00.000!

-- ✅ DATETIME2 stores exact timestamp without unwanted rounding
DECLARE @dt2 DATETIME2(3) = '2026-12-31 23:59:59.999';
SELECT @dt2 AS Result; -- Correctly displays 2026-12-31 23:59:59.999
```

**⚠️ Likely follow-up**
- **Q:** Why does DATETIME start at year 1753?
- **A:** Year 1753 was when Britain and its colonies adopted the Gregorian calendar, skipping 11 days in September 1752. Sybase chose 1753 to avoid calendar arithmetic complexities.

**📊 Quick comparison**
| Feature | DATETIME | DATETIME2(3) | DATETIME2(7) |
| --- | --- | --- | --- |
| Storage size | 8 bytes fixed | 7 bytes | 8 bytes |
| Precision | 3.33 milliseconds | 1 millisecond | 100 nanoseconds |
| Date range | 1753 to 9999 | 0001 to 9999 | 0001 to 9999 |
| Rounding traps | Rounds .999 up | No rounding | No rounding |

**🔬 Under the hood (optional)**
DATETIME stores two 4-byte integers: days since January 1, 1900, and clock ticks past midnight (one tick equals 1/300th of a second), causing the 3.33ms rounding behavior.

---

## Q27: What is the difference between ISNULL and COALESCE?
*Commonly asked at: TCS, Cognizant, Wipro, Infosys*

**⚡ One-line answer**
**COALESCE** is an ANSI standard expression returning the first non-null argument evaluated under data type precedence.

**🗣️ Spoken answer (30–45 seconds)**
Both return the first non-`NULL` value to handle missing data cleanly, yet behave differently. **ISNULL** is SQL-Server-only, takes two arguments, and forces the result to the *first* argument's type—which can silently chop off a longer fallback string. **COALESCE** is ANSI standard, takes a list of expressions, follows **data type precedence** to pick the widest type, and compiles to a `CASE` statement.

**🎯 Terms the interviewer listens for**
- ⭐ **COALESCE** — ANSI expression returning first non-null value by type precedence
- ⭐ **ISNULL** — proprietary two-argument function returning datatype of first argument
- ⭐ **Data type precedence** — relational rule determining resulting datatype across multiple arguments
- **First argument type** — ISNULL rule anchoring output datatype to initial argument
- **CASE expression translation** — engine rewriting COALESCE into conditional CASE logic
- **Argument count limit** — ISNULL accepting exactly two inputs while COALESCE accepts multiple

**🧠 Memory hook**
ISNULL is a custom socket adapter for one specific cord. COALESCE is an international universal power strip that accepts any number of plugs.

**💻 Code**
```sql
-- ❌ ISNULL truncates string to length of first argument
SELECT ISNULL(CONVERT(VARCHAR(3), NULL), 'Pending') AS Truncated;
-- Returns 'Pen'!

-- ✅ COALESCE preserves full length using datatype precedence
SELECT COALESCE(CONVERT(VARCHAR(3), NULL), 'Pending') AS FullString;
-- Returns 'Pending'!
```

**⚠️ Likely follow-up**
- **Q:** How does SQL Server optimize COALESCE under the hood?
- **A:** SQL Server translates COALESCE into a CASE WHEN expression. If an argument is an expensive subquery, COALESCE can evaluate that subquery multiple times unless assigned to a variable.

**📊 Quick comparison**
| Feature | ISNULL | COALESCE |
| --- | --- | --- |
| Standard | Proprietary T-SQL | ANSI SQL standard |
| Arguments | Strictly two arguments | Two or more arguments |
| Return type | Type of first argument | Highest precedence datatype |
| Evaluation | Scalar function | Translates to CASE WHEN |
| Truncation risk | Truncates if type small | Zero truncation risk |

**🔬 Under the hood (optional)**
Because COALESCE translates to CASE WHEN a IS NOT NULL THEN a ELSE b END, complex scalar subqueries placed inside COALESCE can be evaluated multiple times by the optimizer.

---

## Q28: What is the difference between REORGANIZE and REBUILD for index maintenance?
*Commonly asked at: Amazon, Barclays, Cognizant, Infosys*

**⚡ One-line answer**
**REBUILD** means dropping and recreating an entire index from scratch with full statistics updates and fill factor reapplication.

**🗣️ Spoken answer (30–45 seconds)**
We choose index maintenance based on fragmentation percentage. Between 5% and 30%, run an **index reorganize**—it compacts leaf pages online without locking users out, though it skips updating statistics. Above 30%, run an **index rebuild**, dropping and recreating the B-tree, reapplying fill factor, and triggering an **automatic statistics update**. Use `WITH (ONLINE = ON)` in Enterprise edition so queries aren't blocked during rebuilds.

**🎯 Terms the interviewer listens for**
- ⭐ **Index rebuild** — dropping and recreating entire B-tree structure from scratch
- ⭐ **Index reorganize** — defragmenting and compacting leaf pages in-place online
- ⭐ **Automatic statistics update** — statistics refresh triggered automatically during an index rebuild
- **In-place compaction** — reordering and packing leaf pages without rebuilding B-tree
- **Online operation** — rebuilding indexes while permitting concurrent read and write operations
- **Index fill factor** — page headroom reapplied during rebuilds to avoid splits

**🧠 Memory hook**
REORGANIZE is straightening books on existing shelves. REBUILD is building a brand-new bookshelf, rearranging all books, and throwing away damaged shelves.

**💻 Code**
```sql
-- ❌ Offline rebuild locks the table and blocks users during peak hours
ALTER INDEX ALL ON dbo.Transactions REBUILD;

-- ✅ 5–30% fragmentation: online reorganize (no locks, update stats separately)
ALTER INDEX IX_Transactions_Date ON dbo.Transactions REORGANIZE;

-- ✅ >30% fragmentation: online rebuild recreates B-tree and updates stats
ALTER INDEX IX_Transactions_Date ON dbo.Transactions REBUILD WITH (ONLINE = ON);
```

**⚠️ Likely follow-up**
- **Q:** Does REORGANIZE require downtime or exclusive table locks?
- **A:** No. REORGANIZE is always an online operation that acquires short-term page latches rather than table locks, allowing uninterrupted concurrent transactions.

**📊 Quick comparison**
| Feature | REORGANIZE | REBUILD |
| --- | --- | --- |
| Fragmentation target | 5% to 30% | Greater than 30% |
| Statistics update | No stats update | Updates with full scan |
| Locking behavior | Always online low locks | Online requires Enterprise |
| Resource usage | Low CPU and log use | High CPU and log use |
| Fill factor | Does not reapply | Re-applies configured factor |

**🔬 Under the hood (optional)**
REBUILD can be performed with ONLINE = ON in Enterprise editions, building a shadow index structure before swapping pointers at the end with a brief schema modification lock.

---

## Q29: What is an Adaptive Join in modern SQL Server?
*Commonly asked at: Microsoft, Amazon, Barclays, Wells Fargo*

**⚡ One-line answer**
**Adaptive join** means an intelligent query processing operator dynamically selecting between Nested Loops and Hash Match at runtime.

**🗣️ Spoken answer (30–45 seconds)**
An **adaptive join** is an **Intelligent Query Processing** feature (SQL 2017+) that delays choosing between Nested Loops and Hash Match until the query is actually running. SQL sets an **adaptive threshold** row count. After reading the first table, if row counts stay below the threshold, it runs a fast Nested Loops join. If rows spike above it, SQL switches dynamically to Hash Match—reducing parameter sniffing pain.

**🎯 Terms the interviewer listens for**
- ⭐ **Adaptive join** — runtime operator dynamically choosing Nested Loops or Hash Match
- ⭐ **Intelligent Query Processing** — engine features adapting execution strategies dynamically at runtime
- ⭐ **Adaptive threshold** — cut-off row count determining which join operator executes
- **Nested Loops join** — physical join iterating outer rows against inner index seeks
- **Hash Match join** — physical join hashing build input to probe large datasets
- **Runtime join deferral** — postponing physical operator choice until actual rows are counted

**🧠 Memory hook**
An Adaptive Join is like a courier choosing transport: if there are two small packages, they take a motorbike; if twenty boxes arrive, they switch to a van.

**💻 Code**
```sql
-- ❌ Static query hint forcing sub-optimal join across sizes
SELECT o.OrderId, c.Name FROM dbo.Orders o
INNER MERGE JOIN dbo.Customers c ON o.CustomerId = c.CustomerId;

-- ✅ Allow modern optimizer to choose Adaptive Join dynamically
SELECT o.OrderId, c.Name FROM dbo.Orders o
INNER JOIN dbo.Customers c ON o.CustomerId = c.CustomerId
OPTION (USE HINT('QUERY_OPTIMIZER_COMPATIBILITY_LEVEL_140'));
```

**⚠️ Likely follow-up**
- **Q:** What database setting enables Adaptive Joins?
- **A:** The database compatibility level must be set to 140 (SQL Server 2017) or higher, with batch mode enabled or row-store adaptive joins enabled in SQL Server 2019.

**📊 Quick comparison**
| Execution Phase | Small Row Input | Large Row Input |
| --- | --- | --- |
| Selected operator | Nested Loops Join | Hash Match Join |
| Memory grant | Releases extra RAM | Uses allocated hash table |
| I/O pattern | Targeted index seeks | Scans and builds hash bucket |
| Adaptation trigger | Below adaptive threshold | Above adaptive threshold |

**🔬 Under the hood (optional)**
The execution plan reserves memory for the hash join up-front. If the nested loops join executes, unused workspace memory is released immediately.

---

## Q30: Why does OFFSET-FETCH become slow on deep pagination and how does Keyset Paging fix it?
*Commonly asked at: Amazon, Microsoft, Razorpay, Swiggy*

**⚡ One-line answer**
**Keyset paging** means filtering by the last-seen unique key to seek target pages directly in logarithmic time.

**🗣️ Spoken answer (30–45 seconds)**
`OFFSET 100000 FETCH NEXT 20` gets slower the deeper you go (**linear degradation**), because SQL still reads and throws away all 100,000 rows first. **Keyset paging** fixes this by filtering after the last-seen ID (`WHERE Id > @LastId ORDER BY Id`), giving a fast B-tree seek (**logarithmic search**) that drops page latency from seconds to milliseconds.

**🎯 Terms the interviewer listens for**
- ⭐ **Keyset paging** — seeking directly to target records using last-seen unique keys
- ⭐ **Linear degradation** — performance worsening proportionally as skipped row counts grow
- ⭐ **Logarithmic search** — O(log N) index seek navigating B-tree directly to target
- **OFFSET-FETCH** — ANSI paging syntax reading and discarding all preceding rows
- **Discarded row overhead** — CPU and I/O wasted processing skipped rows
- **Deterministic ordering** — unique sort criteria ensuring consistent pagination boundaries

**🧠 Memory hook**
OFFSET-FETCH is walking up ten thousand stairs to step on stair ten thousand and one. Keyset Paging is taking an elevator straight to floor one hundred.

**💻 Code**
```sql
-- ❌ OFFSET-FETCH reads and discards rows on deep pages
SELECT OrderId, TotalAmount FROM dbo.Orders
ORDER BY OrderId OFFSET 100000 ROWS FETCH NEXT 20 ROWS ONLY;

-- ✅ Keyset Paging seeks directly to the target page
SELECT TOP (20) OrderId, TotalAmount FROM dbo.Orders
WHERE OrderId > @LastSeenOrderId
ORDER BY OrderId;
```

**⚠️ Likely follow-up**
- **Q:** What is the main limitation of Keyset Paging compared to OFFSET-FETCH?
- **A:** Keyset Paging cannot jump directly to arbitrary page numbers like page 50 without having the last key from page 49. It is designed for next-previous navigation and infinite scrolling.

**📊 Quick comparison**
| Approach | Page 1 Speed | Page 5,000 Speed | Arbitrary Page Jump |
| --- | --- | --- | --- |
| OFFSET-FETCH | Sub-millisecond | Very slow linear scan | Supported naturally |
| Keyset Paging | Sub-millisecond | Sub-millisecond seek | Next/Previous only |

**🔬 Under the hood (optional)**
Keyset paging preserves index seek predicates on the B-Tree navigation root, maintaining steady buffer cache read counts regardless of pagination depth.

---
