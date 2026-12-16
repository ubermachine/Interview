# 05. Coding Practice & DSA Patterns (C#)

> **Source Gist:** [`Coding Practice`](https://gist.github.com/ubermachine/b8899fe890f6cffe8b29ba9d053ca6c2)

---

## Commonly Asked Coding Questions

## 1. Array and String Manipulation
* Reverse an array or string in-place.
* Remove duplicates from a sorted array.
* Find the maximum subarray sum (Kadane's Algorithm).
* Move all zeros to the end of the array.
* Check if two strings are anagrams.
* Find the longest palindromic substring.

```csharp
// Kadane's Algorithm (Maximum Subarray Sum) — O(N) time, O(1) space
public static int MaxSubArray(int[] nums)
{
    int current = nums[0], best = nums[0];
    for (int i = 1; i < nums.Length; i++)
    {
        current = Math.Max(nums[i], current + nums[i]);
        best = Math.Max(best, current);
    }
    return best;
}

// Check if two strings are anagrams — O(N) time, O(1) space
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

---

## 2. Searching and Sorting
* Implement binary search.
* Sort an array using quicksort or mergesort.
* Find the kth largest/smallest element in an array.
* Search in a rotated sorted array.

```csharp
// Standard Binary Search — O(log N)
public static int BinarySearch(int[] nums, int target)
{
    int left = 0, right = nums.Length - 1;
    while (left <= right)
    {
        int mid = left + (right - left) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    return -1;
}
```

---

## 3. Linked Lists
* Reverse a linked list.
* Detect a cycle in a linked list.
* Find the middle element of a linked list.
* Merge two sorted linked lists.

```csharp
public class ListNode(int val, ListNode? next = null)
{
    public int Val = val;
    public ListNode? Next = next;
}

// Reverse a linked list in-place — O(N) time, O(1) space
public static ListNode? ReverseList(ListNode? head)
{
    ListNode? prev = null, curr = head;
    while (curr != null)
    {
        var next = curr.Next;
        curr.Next = prev;
        prev = curr;
        curr = next;
    }
    return prev;
}

// Detect cycle using Slow & Fast pointers
public static bool HasCycle(ListNode? head)
{
    var slow = head;
    var fast = head;
    while (fast?.Next != null)
    {
        slow = slow!.Next;
        fast = fast.Next.Next;
        if (slow == fast) return true;
    }
    return false;
}
```

---

## 4. Stacks and Queues
* Implement a stack using queues and vice versa.
* Evaluate a postfix expression.
* Check for balanced parentheses in an expression.

```csharp
// Balanced parentheses — O(N) time, O(N) space
public static bool IsBalanced(string s)
{
    var stack = new Stack<char>();
    foreach (char ch in s)
    {
        if (ch is '(' or '{' or '[') stack.Push(ch);
        else
        {
            if (stack.Count == 0) return false;
            char top = stack.Pop();
            if ((ch == ')' && top != '(') || (ch == '}' && top != '{') || (ch == ']' && top != '['))
                return false;
        }
    }
    return stack.Count == 0;
}
```

---

## 5. Recursion and Backtracking
* Generate all permutations of a string.
* Solve the N-Queens problem.
* Find subsets of a set.
* Implement the Tower of Hanoi.

```csharp
// Find all subsets of a set
public static IList<IList<int>> Subsets(int[] nums)
{
    var result = new List<IList<int>>();
    var current = new List<int>();

    void Dfs(int index)
    {
        result.Add([.. current]);
        for (int i = index; i < nums.Length; i++)
        {
            current.Add(nums[i]);
            Dfs(i + 1);
            current.RemoveAt(current.Count - 1);
        }
    }

    Dfs(0);
    return result;
}
```

---

## 8. Quick C# String & Array Prompts (From Interview Comments)

* **Reverse a string without `Array.Reverse`:** Two-pointer swap on `char[]` in `O(N)` time, `O(N)` space.
* **Two-Sum (numbers in array summing to target):** Single-pass `Dictionary<int, int>` complement lookup in `O(N)` time.
* **Count character occurrences in a string:** Frequency map using `Dictionary<char, int>` in `O(N)` time.

```csharp
// 1. Reverse a string
public static string ReverseString(string s)
{
    char[] chars = s.ToCharArray();
    for (int l = 0, r = chars.Length - 1; l < r; l++, r--)
        (chars[l], chars[r]) = (chars[r], chars[l]);
    return new string(chars);
}

// 2. Two-Sum: indices of two numbers summing to target
public static (int i, int j)? TwoSum(int[] nums, int target)
{
    var seen = new Dictionary<int, int>();
    for (int i = 0; i < nums.Length; i++)
    {
        int need = target - nums[i];
        if (seen.TryGetValue(need, out int prev)) return (prev, i);
        seen[nums[i]] = i;
    }
    return null;
}

// 3. Count occurrences of each character
public static Dictionary<char, int> CountChars(string s)
{
    var counts = new Dictionary<char, int>();
    foreach (char ch in s)
        counts[ch] = counts.GetValueOrDefault(ch) + 1;
    return counts;
}
```

---

## 6. Dynamic Programming
* Compute the nth Fibonacci number using memoization.
* Solve the 0/1 Knapsack problem.
* Find the longest common subsequence.
* Calculate the minimum number of edits (edit distance) to convert one string to another.

```csharp
// Nth Fibonacci using Memoization — O(N) time, O(N) space
public static long Fib(int n, Dictionary<int, long>? memo = null)
{
    if (n <= 1) return n;
    memo ??= new Dictionary<int, long>();
    if (memo.TryGetValue(n, out long value)) return value;
    return memo[n] = Fib(n - 1, memo) + Fib(n - 2, memo);
}
```

---

## 7. Graphs
* Implement depth-first search (DFS) and breadth-first search (BFS).
* Detect cycles in a graph.
* Find the shortest path using Dijkstra's algorithm.
* Check if a graph is bipartite.

```csharp
// Breadth-First Search (BFS) — O(V + E) time
public static List<int> Bfs(int start, Dictionary<int, List<int>> graph)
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
            if (visited.Add(next)) queue.Enqueue(next);
        }
    }
    return order;
}
```
