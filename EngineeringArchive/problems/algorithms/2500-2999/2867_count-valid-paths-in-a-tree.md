---
id: "2867"
slug: "count-valid-paths-in-a-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","math","dynamic-programming","number-theory","primality-test","sieve-theory","prime-number-sieve"]
ac_rate: 49.996672877295715
likes: 84
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-paths-in-a-tree/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-paths-in-a-tree/"
---

# 2867. 统计树中的合法路径数目 / Count Valid Paths in a Tree

## 中文题目

给你一棵 `n` 个节点的无向树，节点编号为 `1` 到 `n` 。给你一个整数 `n` 和一个长度为 `n - 1` 的二维整数数组 `edges` ，其中 `edges[i] = [ui, vi]` 表示节点 `ui` 和 `vi` 在树中有一条边。

请你返回树中的 **合法路径数目** 。

如果在节点 `a` 到节点 `b` 之间 **恰好有一个** 节点的编号是质数，那么我们称路径 `(a, b)` 是 **合法的** 。

**注意：**

- 路径 `(a, b)` 指的是一条从节点 `a` 开始到节点 `b` 结束的一个节点序列，序列中的节点 **互不相同** ，且相邻节点之间在树上有一条边。
- 路径 `(a, b)` 和路径 `(b, a)` 视为 **同一条** 路径，且只计入答案 **一次** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/08/27/example1.png)

```
输入：n = 5, edges = [[1,2],[1,3],[2,4],[2,5]]
输出：4
解释：恰好有一个质数编号的节点路径有：
- (1, 2) 因为路径 1 到 2 只包含一个质数 2 。
- (1, 3) 因为路径 1 到 3 只包含一个质数 3 。
- (1, 4) 因为路径 1 到 4 只包含一个质数 2 。
- (2, 4) 因为路径 2 到 4 只包含一个质数 2 。
只有 4 条合法路径。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/08/27/example2.png)

```
输入：n = 6, edges = [[1,2],[1,3],[2,4],[3,5],[3,6]]
输出：6
解释：恰好有一个质数编号的节点路径有：
- (1, 2) 因为路径 1 到 2 只包含一个质数 2 。
- (1, 3) 因为路径 1 到 3 只包含一个质数 3 。
- (1, 4) 因为路径 1 到 4 只包含一个质数 2 。
- (1, 6) 因为路径 1 到 6 只包含一个质数 3 。
- (2, 4) 因为路径 2 到 4 只包含一个质数 2 。
- (3, 6) 因为路径 3 到 6 只包含一个质数 3 。
只有 6 条合法路径。
```

**提示：**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `1 <= ui, vi <= n`
- 输入保证 `edges` 形成一棵合法的树。

## English Statement

There is an undirected tree with `n` nodes labeled from `1` to `n`. You are given the integer `n` and a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates that there is an edge between nodes `ui` and `vi` in the tree.

Return *the **number of valid paths** in the tree*.

A path `(a, b)` is **valid** if there exists **exactly one** prime number among the node labels in the path from `a` to `b`.

**Note** that:

- The path `(a, b)` is a sequence of **distinct** nodes starting with node `a` and ending with node `b` such that every two adjacent nodes in the sequence share an edge in the tree.
- Path `(a, b)` and path `(b, a)` are considered the **same** and counted only **once**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/08/27/example1.png)

```
Input: n = 5, edges = [[1,2],[1,3],[2,4],[2,5]]
Output: 4
Explanation: The pairs with exactly one prime number on the path between them are: 
- (1, 2) since the path from 1 to 2 contains prime number 2. 
- (1, 3) since the path from 1 to 3 contains prime number 3.
- (1, 4) since the path from 1 to 4 contains prime number 2.
- (2, 4) since the path from 2 to 4 contains prime number 2.
It can be shown that there are only 4 valid paths.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/08/27/example2.png)

```
Input: n = 6, edges = [[1,2],[1,3],[2,4],[3,5],[3,6]]
Output: 6
Explanation: The pairs with exactly one prime number on the path between them are: 
- (1, 2) since the path from 1 to 2 contains prime number 2.
- (1, 3) since the path from 1 to 3 contains prime number 3.
- (1, 4) since the path from 1 to 4 contains prime number 2.
- (1, 6) since the path from 1 to 6 contains prime number 3.
- (2, 4) since the path from 2 to 4 contains prime number 2.
- (3, 6) since the path from 3 to 6 contains prime number 3.
It can be shown that there are only 6 valid paths.
```

**Constraints:**

- `1 <= n <= 105`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `1 <= ui, vi <= n`
- The input is generated such that `edges` represent a valid tree.

## Hints

- Use the sieve of Eratosthenes to find all prime numbers in the range `[1, n]`.\*\*\*\*
- Root the tree at any node.
- Let ` dp[i][0] = the number of vertical paths starting from i containing no prime nodes  `, and ` dp[i][1] = the number of vertical paths starting from i containing one prime node  `.
- If `i` is not prime, `dp[i][0] = sum(dp[child][0]) + 1`, and `dp[i][1] = sum(dp[child][1])` for each `child` of `i` in the rooted tree.
- If `i` is prime, `dp[i][0] = 0`, and `dp[i][1] = sum(dp[child][0]) + 1` for each `child` of `i` in the rooted tree.
- For each node `i`, and using the computed `dp` matrix, count the number of unordered pairs `(a,b)` such that `lca(a,b) = i`, and there exists exactly one prime number on the path from `a` to `b`.

## Similar Questions

- [树中可以形成回文的路径数](https://leetcode.cn/problems/count-paths-that-can-form-a-palindrome-in-a-tree/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPaths(self, n: int, edges: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countPaths(int n, vector<vector<int>>& edges) {
        
    }
};
```
