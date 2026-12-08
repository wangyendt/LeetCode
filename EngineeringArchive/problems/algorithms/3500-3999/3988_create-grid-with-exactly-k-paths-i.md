---
id: "3988"
slug: "create-grid-with-exactly-k-paths-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","combinatorics","matrix"]
ac_rate: 43.11050477489768
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/create-grid-with-exactly-k-paths-i/"
leetcode_com_url: "https://leetcode.com/problems/create-grid-with-exactly-k-paths-i/"
---

# 3988. 创建一个恰好有 K 条路径的网格图 I / Create Grid With Exactly K Paths I

## 中文题目

给你三个整数 `m`、`n` 和 `k`。

构造一个大小为 `m x n` 的网格，该网格仅由字符 `'.'` 和 `'#'` 组成，其中：

- `'.'` 表示空单元格。
- `'#'` 表示障碍物单元格。

一条 **有效路径** 是满足以下条件的空单元格序列：

- 从左上角的单元格 `(0, 0)` 开始。
- 在右下角的单元格 `(m - 1, n - 1)` 结束。
- 只能：

  - 向右移动，从 `(i, j)` 移动到 `(i, j + 1)`，或者
  - 向下移动，从 `(i, j)` 移动到 `(i + 1, j)`。

返回 **任意** 一个网格，使得从左上角单元格到右下角单元格 **恰好** 有 `k` 条 **有效路径**。如果不存在这样的网格，则返回一个空数组。

**示例 1：**

**输入：** m = 2, n = 3, k = 2

**输出：** \["...","#.."\]

**解释：**

![](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113554am.png)

从 `(0, 0)` 到 `(1, 2)` 恰好有 `k = 2` 条有效路径：

- `(0, 0) → (0, 1) → (0, 2) → (1, 2)`
- `(0, 0) → (0, 1) → (1, 1) → (1, 2)`

**示例 2：**

**输入：** m = 3, n = 3, k = 4

**输出：** \["..#","...","#.."\]

**解释：**

![](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113452am.png)

从 `(0, 0)` 到 `(2, 2)` 恰好有 `k = 4` 条有效路径：

- `(0, 0) → (0, 1) → (1, 1) → (1, 2) → (2, 2)`
- `(0, 0) → (0, 1) → (1, 1) → (2, 1) → (2, 2)`
- `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`
- `(0, 0) → (1, 0) → (1, 1) → (2, 1) → (2, 2)`

**示例 3：**

**输入：** m = 1, n = 4, k = 2

**输出：** \[\]

**解释：**​

对于 `1 x 4` 的网格，不存在恰好有 `k = 2` 条有效路径的网格，因此答案是一个空数组。

**提示：**

- `1 <= m, n <= 10`
- `1 <= k <= 4`

## English Statement

You are given three integers `m`, `n`, and `k`.

Construct **any** `m x n` grid consisting only of the characters `'.'` and `'#'`, where:

- `'.'` represents a free cell.
- `'#'` represents an obstacle cell.

A **valid path** is a sequence of free cells that:

- Starts at the top-left cell `(0, 0)`.
- Ends at the bottom-right cell `(m - 1, n - 1)`.
- Moves only:

  - Right, from `(i, j)` to `(i, j + 1)`, or
  - Down, from `(i, j)` to `(i + 1, j)`.

Return any grid such that there are **exactly** `k` **valid paths** from the top-left cell to the bottom-right cell. If no such grid exists, return an empty array.

**Example 1:**

**Input:** m = 2, n = 3, k = 2

**Output:** \["...","#.."\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113554am.png)

There are exactly `k = 2` valid paths from `(0, 0)` to `(1, 2)`:

- `(0, 0) → (0, 1) → (0, 2) → (1, 2)`
- `(0, 0) → (0, 1) → (1, 1) → (1, 2)`

**Example 2:**

**Input:** m = 3, n = 3, k = 4

**Output:** \["..#","...","#.."\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2026/05/26/screenshot-2026-05-27-at-113452am.png)

There are exactly `k = 4` valid paths from `(0, 0)` to `(2, 2)`:

- `(0, 0) → (0, 1) → (1, 1) → (1, 2) → (2, 2)`
- `(0, 0) → (0, 1) → (1, 1) → (2, 1) → (2, 2)`
- `(0, 0) → (1, 0) → (1, 1) → (1, 2) → (2, 2)`
- `(0, 0) → (1, 0) → (1, 1) → (2, 1) → (2, 2)`

**Example 3:**

**Input:** m = 1, n = 4, k = 2

**Output:** \[\]

**Explanation:**​

No grid exists with exactly `k = 2` valid paths for a `1 x 4` grid, so the answer is an empty array.

**Constraints:**

- `1 <= m, n <= 10`
- `1 <= k <= 4`

## Hints

- If `m == 1` or `n == 1`, the only possible positive number of valid paths is `1`.
- For `m, n > 1`, construct a small grid pattern with exactly `k` paths for each `k` from `1` to `4`.
- For `k = 2`, use a `2 x 2` open block. It has exactly two paths: right then down, or down then right.
- For `k = 3`, use a `2 x 3` open block, or a `3 x 2` open block. An empty `2 x 3` grid has exactly three paths.
- For `k = 4`, use either a fully open `2 x 4` block, a fully open `4 x 2` block, or a `3 x 3` block with the top-right and bottom-left cells blocked.
- After building the small block, connect its bottom-right cell to `(m - 1, n - 1)` using a single corridor, and fill all other cells with obstacles. If the required block cannot fit in either orientation, return an empty array.

## Similar Questions

- [构造恰好一条路径的网格](https://leetcode.cn/problems/create-grid-with-exactly-one-path/) (Easy)
- [创建一个恰好有 K 条路径的网格图 II](https://leetcode.cn/problems/create-grid-with-exactly-k-paths-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def createGrid(self, m: int, n: int, k: int) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> createGrid(int m, int n, int k) {
        
    }
};
```
