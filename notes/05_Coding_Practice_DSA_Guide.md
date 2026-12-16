# 05. Coding Practice & DSA Patterns (C#)

> **Source Gist:** [`Coding Practice`](https://gist.github.com/ubermachine/b8899fe890f6cffe8b29ba9d053ca6c2)  
> **Scope:** High-frequency live coding interview problems across Arrays/Strings, Searching/Sorting, Linked Lists, Stacks/Queues, Recursion/Backtracking, Dynamic Programming, and Graphs—with clean C# reference implementations.

---

## 🎯 Pattern Cheat Table (Quick Revision)

| Category | Core Problems to Practice | Primary Pattern | Target Complexity |
| :--- | :--- | :--- | :--- |
| **1. Arrays & Strings** | Reverse in-place, Remove duplicates (sorted), Max Subarray (Kadane), Move zeros, Anagrams, Longest palindromic substring | Two Pointers / Sliding Window / Frequency Array | $O(N)$ time, $O(1)$–$O(N)$ space |
| **2. Searching & Sorting** | Binary search, QuickSort/MergeSort, Kth largest/smallest, Search rotated sorted array | Divide & Conquer / `PriorityQueue<T, int>` | $O(\log N)$ search / $O(N \log N)$ sort |
| **3. Linked Lists** | Reverse list, Detect cycle, Middle node, Merge two sorted lists | Iterative 3-pointer / Floyd Slow-Fast pointers | $O(N)$ time, $O(1)$ space |
| **4. Stacks & Queues** | Stack using Queues (and vice versa), Postfix evaluation, Balanced parentheses | LIFO Stack / Two Queues | $O(N)$ time |
| **5. Recursion & Backtracking** | String permutations, N-Queens, Subsets (Power Set), Tower of Hanoi | Choose -> Explore -> Unchoose (DFS tree) | Exponential ($O(2^N)$ / $O(N!)$) |
| **6. Dynamic Programming** | Nth Fibonacci (memoized), 0/1 Knapsack, Longest Common Subsequence, Edit Distance | Top-Down Memoization / Bottom-Up Tabulation | $O(N)$ to $O(N \cdot M)$ |
| **7. Graphs** | BFS & DFS traversal, Cycle detection, Dijkstra shortest path, Bipartite check | Adjacency List + Queue/Stack/`PriorityQueue` | $O(V + E)$ / $O((V + E)\log V)$ |

---

## 1. Array & String Manipulation

**Practice Checklist:** Reverse in-place • Remove duplicates from sorted array • Kadane's Maximum Subarray Sum • Move zeros to end • Valid Anagram • Longest Palindromic Substring.

### Kadane's Algorithm & Valid Anagram (C#)
```csharp
// 1. Maximum Subarray Sum (Kadane's Algorithm) — O(N) time, O(1) space
public static int MaxSubArray(int[] nums)
{
    int currentSum = nums[0], bestSum = nums[0];
    for (int i = 1; i < nums.Length; i++)
    {
        currentSum = Math.Max(nums[i], currentSum + nums[i]);
        bestSum = Math.Max(bestSum, currentSum);
    }
    return bestSum;
}

// 2. Valid Anagram (ASCII lowercase) — O(N) time, O(1) space
public static bool IsAnagram(string s, string t)
{
    if (s.Length != t.Length) return false;
    Span<int> counts = stackalloc int[26];
    for (int i = 0; i < s.Length; i++)
    {
        counts[s[i] - 'a']++;
        counts[t[i] - 'a']--;
    }
    foreach (int c in counts)
        if (c != 0) return false;
    return true;
}
```

### Move Zeros & Remove Sorted Duplicates In-Place
```csharp
// Move all zeros to end while keeping relative order — O(N) time, O(1) space
public static void MoveZeroes(int[] nums)
{
    int write = 0;
    for (int read = 0; read < nums.Length; read++)
    {
        if (nums[read] != 0)
            (nums[write++], nums[read]) = (nums[read], nums[write]);
    }
}
```

---

## 2. Searching & Sorting

**Practice Checklist:** Standard Binary Search • QuickSort / MergeSort • Kth Largest Element (`PriorityQueue`) • Search in Rotated Sorted Array.

```csharp
// Search in Rotated Sorted Array (no duplicates) — O(log N) time, O(1) space
public static int SearchRotated(int[] nums, int target)
{
    int left = 0, right = nums.Length - 1;
    while (left <= right)
    {
        int mid = left + (right - left) / 2;
        if (nums[mid] == target) return mid;

        // Left half is sorted
        if (nums[left] <= nums[mid])
        {
            if (target >= nums[left] && target < nums[mid]) right = mid - 1;
            else left = mid + 1;
        }
        else // Right half is sorted
        {
            if (target > nums[mid] && target <= nums[right]) left = mid + 1;
            else right = mid - 1;
        }
    }
    return -1;
}
```

---

## 3. Linked Lists

**Practice Checklist:** Reverse a Linked List • Detect Cycle (Floyd's Tortoise & Hare) • Find Middle Node • Merge Two Sorted Linked Lists.

```csharp
public sealed class ListNode(int val, ListNode? next = null)
{
    public int Val = val;
    public ListNode? Next = next;
}

// Reverse Linked List iteratively — O(N) time, O(1) space
public static ListNode? ReverseList(ListNode? head)
{
    ListNode? prev = null, curr = head;
    while (curr is not null)
    {
        var nextTemp = curr.Next;
        curr.Next = prev;
        prev = curr;
        curr = nextTemp;
    }
    return prev;
}

// Floyd's Cycle Detection — O(N) time, O(1) space
public static bool HasCycle(ListNode? head)
{
    var slow = head;
    var fast = head;
    while (fast?.Next is not null)
    {
        slow = slow!.Next;
        fast = fast.Next.Next;
        if (ReferenceEquals(slow, fast)) return true;
    }
    return false;
}
```

---

## 4. Stacks & Queues

**Practice Checklist:** Stack using Queues / Queue using Stacks • Evaluate Postfix (RPN) Expression • Balanced Parentheses.

```csharp
// Check Balanced Brackets — O(N) time, O(N) space
public static bool IsValidBrackets(string s)
{
    var stack = new Stack<char>();
    foreach (char ch in s)
    {
        switch (ch)
        {
            case '(': stack.Push(')'); break;
            case '{': stack.Push('}'); break;
            case '[': stack.Push(']'); break;
            default:
                if (stack.Count == 0 || stack.Pop() != ch) return false;
                break;
        }
    }
    return stack.Count == 0;
}
```

---

## 5. Recursion & Backtracking

**Practice Checklist:** Permutations of a String/Array • N-Queens • Subsets (Power Set) • Tower of Hanoi.

```csharp
// Generate All Subsets (Backtracking template: Choose -> Explore -> Unchoose)
public static IList<IList<int>> Subsets(int[] nums)
{
    var result = new List<IList<int>>();
    var current = new List<int>();

    void Backtrack(int index)
    {
        result.Add([.. current]);
        for (int i = index; i < nums.Length; i++)
        {
            current.Add(nums[i]);
            Backtrack(i + 1);
            current.RemoveAt(current.Count - 1);
        }
    }

    Backtrack(0);
    return result;
}
```

---

## 6. Dynamic Programming (DP)

**Practice Checklist:** Nth Fibonacci (Memoized / Iterative) • 0/1 Knapsack • Longest Common Subsequence (LCS) • Edit Distance (Levenshtein).

```csharp
// Top-Down Memoized Fibonacci — O(N) time, O(N) space (eliminates exponential O(2^N) recomputation)
public static long FibMemo(int n, Dictionary<int, long>? memo = null)
{
    if (n <= 1) return n;
    memo ??= new Dictionary<int, long>();
    if (memo.TryGetValue(n, out long cached)) return cached;

    return memo[n] = FibMemo(n - 1, memo) + FibMemo(n - 2, memo);
}
```

---

## 7. Graphs

**Practice Checklist:** Depth-First Search (DFS) & Breadth-First Search (BFS) • Cycle Detection (Directed vs. Undirected) • Dijkstra Shortest Path (`PriorityQueue`) • Bipartite Graph Check (2-Coloring BFS).

```csharp
// BFS Traversal on an Adjacency List — O(V + E) time
public static List<int> BfsTraversal(int start, Dictionary<int, List<int>> graph)
{
    var order = new List<int>();
    var visited = new HashSet<int> { start };
    var queue = new Queue<int>();
    queue.Enqueue(start);

    while (queue.Count > 0)
    {
        int node = queue.Dequeue();
        order.Add(node);

        if (!graph.TryGetValue(node, out var neighbors)) continue;
        foreach (int next in neighbors)
        {
            if (visited.Add(next))
                queue.Enqueue(next);
        }
    }
    return order;
}
```
