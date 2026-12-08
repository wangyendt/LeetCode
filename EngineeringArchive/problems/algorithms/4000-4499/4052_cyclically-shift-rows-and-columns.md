---
id: "4052"
slug: "cyclically-shift-rows-and-columns"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix","simulation"]
ac_rate: 77.69619091326297
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/cyclically-shift-rows-and-columns/"
leetcode_com_url: "https://leetcode.com/problems/cyclically-shift-rows-and-columns/"
---

# 4052. 行列循环移位 / Cyclically Shift Rows and Columns

## 中文题目

给你一个整数 `n`、一个大小为 `n x n` 的二维整数数组 `grid`，以及两个长度均为 `n` 的整数数组 `rowShift` 和 `colShift`，其中：

- `rowShift[i]` 表示将 `grid` 的第 `i` 行向左 **循环移位** 的位数。
- `colShift[j]` 表示将 `grid` 的第 `j` 列向上 **循环移位** 的位数。

首先按照 `rowShift` 对每一行进行循环移位，然后按照 `colShift` 对每一列进行循环移位。

返回完成所有移位操作后的网格。

将第 `i` 行向左 **循环移位** `k` 位时，只移动该行。原本位于第 `j` 列的元素会移动到第 `(j - k + n) % n` 列，其余各行保持不变。

将第 `j` 列向上 **循环移位** `k` 位时，只移动该列。原本位于第 `i` 行的元素会移动到第 `(i - k + n) % n` 行，其余各列保持不变。

**示例 1：**

**输入：** n = 2, `grid` = \[\[1,2\],\[3,4\]\], rowShift = \[1,0\], colShift = \[0,1\]

**输出：** \[\[2,4\],\[3,1\]\]

**解释：**

`grid` 的变化过程如下：

![](https://assets.leetcode.com/uploads/2026/08/18/4743-1.png)

**示例 2：**

**输入：** n = 3, `grid` = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\], rowShift = \[1,2,0\], colShift = \[2,2,1\]

**输出：** \[\[7,8,5\],\[2,3,9\],\[6,4,1\]\]

**解释：**

`grid` 的变化过程如下：

![](https://assets.leetcode.com/uploads/2026/08/18/4743-2.png)

**提示：**

- `1 <= n == grid.length == grid[i].length <= 10`
- `1 <= grid[i][j] <= 100`
- `rowShift.length == colShift.length == n`
- `0 <= rowShift[i], colShift[i] < n`

## English Statement

You are given an integer `n`, a 2D integer array `grid` of size `n x n`, and two integer arrays `rowShift` and `colShift`, each of length `n`, where:

- `rowShift[i]` represents the number of positions to **cyclically shift** the `ith` row of `grid` to the **left**.
- `colShift[j]` represents the number of positions to **cyclically shift** the `jth` column of `grid` **upward**.

First, cyclically shift each row according to `rowShift`, then cyclically shift each column of the resulting grid according to `colShift`.

Return the resulting grid after performing all the shifts.

A **cyclic left shift** of a row by `k` positions moves the element at column `j` to column `(j - k + n) % n`. All other rows remain unchanged.

A **cyclic upward shift** of a column by `k` positions moves the element at row `i` to row `(i - k + n) % n`. All other columns remain unchanged.

**Example 1:**

**Input:** n = 2, `grid` = \[\[1,2\],\[3,4\]\], rowShift = \[1,0\], colShift = \[0,1\]

**Output:** \[\[2,4\],\[3,1\]\]

**Explanation:**

The `grid` changes as follows:

![](https://assets.leetcode.com/uploads/2026/08/18/4743-1.png)

**Example 2:**

**Input:** n = 3, `grid` = \[\[1,2,3\],\[4,5,6\],\[7,8,9\]\], rowShift = \[1,2,0\], colShift = \[2,2,1\]

**Output:** \[\[7,8,5\],\[2,3,9\],\[6,4,1\]\]

**Explanation:**

The `grid` changes as follows:

![](https://assets.leetcode.com/uploads/2026/08/18/4743-2.png)

**Constraints:**

- `1 <= n == grid.length == grid[i].length <= 10`
- `1 <= grid[i][j] <= 100`
- `rowShift.length == colShift.length == n`
- `0 <= rowShift[i], colShift[i] < n`

## Hints

- **1a (Simulation).** Apply all row shifts into a temporary grid, then apply all column shifts from that grid into the answer.
- **2a (Direct Mapping).** An element originally at `(i, j)` first moves to column `c = (j - rowShift[i] + n) % n`, then moves to row `(i - colShift[c] + n) % n`. Place it directly at this final position in a new grid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def cyclicShift(self, n: int, grid: list[list[int]], rowShift: list[int], colShift: list[int]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> cyclicShift(int n, vector<vector<int>>& grid, vector<int>& rowShift, vector<int>& colShift) {
        
    }
};
```
