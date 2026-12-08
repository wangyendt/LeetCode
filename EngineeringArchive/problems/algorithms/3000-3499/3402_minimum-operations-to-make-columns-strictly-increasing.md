---
id: "3402"
slug: "minimum-operations-to-make-columns-strictly-increasing"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","matrix"]
ac_rate: 73.88195111538052
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-columns-strictly-increasing/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-columns-strictly-increasing/"
---

# 3402. 使每一列严格递增的最少操作次数 / Minimum Operations to Make Columns Strictly Increasing

## 中文题目

给你一个由 **非负** 整数组成的 `m x n` 矩阵 `grid`。

在一次操作中，你可以将任意元素 `grid[i][j]` 的值增加 1。

返回使 `grid` 的所有列 **严格递增** 所需的 **最少** 操作次数。

**示例 1：**

**输入:** grid = \[\[3,2\],\[1,3\],\[3,4\],\[0,1\]\]

**输出:** 15

**解释:**

- 为了让第 `0` 列严格递增，可以对 `grid[1][0]` 执行 3 次操作，对 `grid[2][0]` 执行 2 次操作，对 `grid[3][0]` 执行 6 次操作。
- 为了让第 `1` 列严格递增，可以对 `grid[3][1]` 执行 4 次操作。

![](https://assets.leetcode.com/uploads/2024/11/10/firstexample.png)

**示例 2：**

**输入:** grid = \[\[3,2,1\],\[2,1,0\],\[1,2,3\]\]

**输出:** 12

**解释:**

- 为了让第 `0` 列严格递增，可以对 `grid[1][0]` 执行 2 次操作，对 `grid[2][0]` 执行 4 次操作。
- 为了让第 `1` 列严格递增，可以对 `grid[1][1]` 执行 2 次操作，对 `grid[2][1]` 执行 2 次操作。
- 为了让第 `2` 列严格递增，可以对 `grid[1][2]` 执行 2 次操作。

![](https://assets.leetcode.com/uploads/2024/11/10/secondexample.png)

**提示:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `0 <= grid[i][j] < 2500`

## English Statement

You are given a `m x n` matrix `grid` consisting of **non-negative** integers.

In one operation, you can increment the value of any `grid[i][j]` by 1.

Return the **minimum** number of operations needed to make all columns of `grid` **strictly increasing**.

**Example 1:**

**Input:** grid = \[\[3,2\],\[1,3\],\[3,4\],\[0,1\]\]

**Output:** 15

**Explanation:**

- To make the `0th` column strictly increasing, we can apply 3 operations on `grid[1][0]`, 2 operations on `grid[2][0]`, and 6 operations on `grid[3][0]`.
- To make the `1st` column strictly increasing, we can apply 4 operations on `grid[3][1]`.

![](https://assets.leetcode.com/uploads/2024/11/10/firstexample.png)

**Example 2:**

**Input:** grid = \[\[3,2,1\],\[2,1,0\],\[1,2,3\]\]

**Output:** 12

**Explanation:**

- To make the `0th` column strictly increasing, we can apply 2 operations on `grid[1][0]`, and 4 operations on `grid[2][0]`.
- To make the `1st` column strictly increasing, we can apply 2 operations on `grid[1][1]`, and 2 operations on `grid[2][1]`.
- To make the `2nd` column strictly increasing, we can apply 2 operations on `grid[1][2]`.

![](https://assets.leetcode.com/uploads/2024/11/10/secondexample.png)

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `0 <= grid[i][j] < 2500`

```

 
```

## Hints

- `grid[i + 1][j]` must be at least equal to `grid[i][j] + 1.`
- Iterate on `i` in increasing order, and set `grid[i + 1][j] = max(grid[i][j]+1, grid[i + 1][j]).`

## Similar Questions

- [最少操作使数组递增](https://leetcode.cn/problems/minimum-operations-to-make-the-array-increasing/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperations(vector<vector<int>>& grid) {
        
    }
};
```
