---
id: "2718"
slug: "sum-of-matrix-after-queries"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 37.46715712033631
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-matrix-after-queries/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-matrix-after-queries/"
---

# 2718. 查询后矩阵的和 / Sum of Matrix After Queries

## 中文题目

给你一个整数 `n` 和一个下标从 **0** 开始的 **二维数组** `queries` ，其中 `queries[i] = [typei, indexi, vali]` 。

一开始，给你一个下标从 **0** 开始的 `n x n` 矩阵，所有元素均为 `0` 。每一个查询，你需要执行以下操作之一：

- 如果 `typei == 0` ，将第 `indexi` 行的元素全部修改为 `vali` ，覆盖任何之前的值。
- 如果 `typei == 1` ，将第 `indexi` 列的元素全部修改为 `vali` ，覆盖任何之前的值。

请你执行完所有查询以后，返回矩阵中所有整数的和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/05/11/exm1.png)

```
输入：n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]
输出：23
解释：上图展示了每个查询以后矩阵的值。所有操作执行完以后，矩阵元素之和为 23 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/05/11/exm2.png)

```
输入：n = 3, queries = [[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]
输出：17
解释：上图展示了每一个查询操作之后的矩阵。所有操作执行完以后，矩阵元素之和为 17 。
```

**提示：**

- `1 <= n <= 104`
- `1 <= queries.length <= 5 * 104`
- `queries[i].length == 3`
- `0 <= typei <= 1`
- `0 <= indexi < n`
- `0 <= vali <= 105`

## English Statement

You are given an integer `n` and a **0-indexed** **2D array** `queries` where `queries[i] = [typei, indexi, vali]`.

Initially, there is a **0-indexed** `n x n` matrix filled with `0`'s. For each query, you must apply one of the following changes:

- if `typei == 0`, set the values in the row with `indexi` to `vali`, overwriting any previous values.
- if `typei == 1`, set the values in the column with `indexi` to `vali`, overwriting any previous values.

Return *the sum of integers in the matrix after all queries are applied*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/05/11/exm1.png)

```
Input: n = 3, queries = [[0,0,1],[1,2,2],[0,2,3],[1,0,4]]
Output: 23
Explanation: The image above describes the matrix after each query. The sum of the matrix after all queries are applied is 23. 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/05/11/exm2.png)

```
Input: n = 3, queries = [[0,0,4],[0,1,2],[1,0,1],[0,2,3],[1,2,1]]
Output: 17
Explanation: The image above describes the matrix after each query. The sum of the matrix after all queries are applied is 17.
```

**Constraints:**

- `1 <= n <= 104`
- `1 <= queries.length <= 5 * 104`
- `queries[i].length == 3`
- `0 <= typei <= 1`
- `0 <= indexi < n`
- `0 <= vali <= 105`

## Hints

- Process queries in reversed order, as the latest queries represent the most recent changes in the matrix.
- Once you encounter an operation on some row/column, no further operations will affect the values in this row/column. Keep track of seen rows and columns with a set.
- When operating on an unseen row/column, the number of affected cells is the number of columns/rows you haven’t previously seen.

## Similar Questions

- [二维区域和检索 - 矩阵可修改](https://leetcode.cn/problems/range-sum-query-2d-mutable/) (Medium)
- [区间加法 II](https://leetcode.cn/problems/range-addition-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def matrixSumQueries(self, n: int, queries: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long matrixSumQueries(int n, vector<vector<int>>& queries) {
        
    }
};
```
