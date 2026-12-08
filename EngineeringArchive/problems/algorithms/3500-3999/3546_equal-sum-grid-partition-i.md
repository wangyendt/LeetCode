---
id: "3546"
slug: "equal-sum-grid-partition-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration","matrix","prefix-sum"]
ac_rate: 54.27365970757256
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/equal-sum-grid-partition-i/"
leetcode_com_url: "https://leetcode.com/problems/equal-sum-grid-partition-i/"
---

# 3546. 等和矩阵分割 I / Equal Sum Grid Partition I

## 中文题目

给你一个由正整数组成的 `m x n` 矩阵 `grid`。你的任务是判断是否可以通过 **一条水平或一条垂直分割线** 将矩阵分割成两部分，使得：

- 分割后形成的每个部分都是 **非空** 的。
- 两个部分中所有元素的和 **相等** 。

如果存在这样的分割，返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：** grid = \[\[1,4\],\[2,3\]\]

**输出：** true

**解释：**

![](https://pic.leetcode.cn/1746839596-kWigaF-lc.jpeg)

在第 0 行和第 1 行之间进行水平分割，得到两个非空部分，每部分的元素之和为 5。因此，答案是 `true`。

**示例 2：**

**输入：** grid = \[\[1,3\],\[2,4\]\]

**输出：** false

**解释：**

无论是水平分割还是垂直分割，都无法使两个非空部分的元素之和相等。因此，答案是 `false`。

**提示：**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `2 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## English Statement

You are given an `m x n` matrix `grid` of positive integers. Your task is to determine if it is possible to make **either one horizontal or one vertical cut** on the grid such that:

- Each of the two resulting sections formed by the cut is **non-empty**.
- The sum of the elements in both sections is **equal**.

Return `true` if such a partition exists; otherwise return `false`.

**Example 1:**

**Input:** grid = \[\[1,4\],\[2,3\]\]

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/30/lc.png)![](https://assets.leetcode.com/uploads/2025/03/30/lc.jpeg)

A horizontal cut between row 0 and row 1 results in two non-empty sections, each with a sum of 5. Thus, the answer is `true`.

**Example 2:**

**Input:** grid = \[\[1,3\],\[2,4\]\]

**Output:** false

**Explanation:**

No horizontal or vertical cut results in two non-empty sections with equal sums. Thus, the answer is `false`.

**Constraints:**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `2 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## Hints

- There are two types of cuts: a `horizontal` cut or a `vertical` cut.
- For a `horizontal` cut at row `r` (0 <= r grid into rows 0...r vs. r+1...m-1 and compare their sums.
- For a `vertical` cut at column `c` (0 <= c < n - 1), split `grid` into columns 0...c vs. c+1...n-1 and compare their sums.
- Brute‑force all possible `r` and `c` cuts; if any yields equal section sums, return `true`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canPartitionGrid(vector<vector<int>>& grid) {
        
    }
};
```
