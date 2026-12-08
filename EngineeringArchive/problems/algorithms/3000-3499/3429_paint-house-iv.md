---
id: "3429"
slug: "paint-house-iv"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 57.79938135218736
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/paint-house-iv/"
leetcode_com_url: "https://leetcode.com/problems/paint-house-iv/"
---

# 3429. 粉刷房子 IV / Paint House IV

## 中文题目

给你一个 **偶数** 整数 `n`，表示沿直线排列的房屋数量，以及一个大小为 `n x 3` 的二维数组 `cost`，其中 `cost[i][j]` 表示将第 `i` 个房屋涂成颜色 `j + 1` 的成本。

如果房屋满足以下条件，则认为它们看起来 **漂亮**：

- 不存在 **两个** 涂成相同颜色的相邻房屋。
- 距离行两端 **等距** 的房屋不能涂成相同的颜色。例如，如果 `n = 6`，则位置 `(0, 5)`、`(1, 4)` 和 `(2, 3)` 的房屋被认为是等距的。

返回使房屋看起来 **漂亮** 的 **最低** 涂色成本。

**示例 1：**

**输入：** n = 4, cost = \[\[3,5,7\],\[6,2,9\],\[4,8,1\],\[7,3,5\]\]

**输出：** 9

**解释：**

最佳涂色顺序为 `[1, 2, 3, 2]`，对应的成本为 `[3, 2, 1, 3]`。满足以下条件：

- 不存在涂成相同颜色的相邻房屋。
- 位置 0 和 3 的房屋（等距于两端）涂成不同的颜色 `(1 != 2)`。
- 位置 1 和 2 的房屋（等距于两端）涂成不同的颜色 `(2 != 3)`。

使房屋看起来漂亮的最低涂色成本为 `3 + 2 + 1 + 3 = 9`。

**示例 2：**

**输入：** n = 6, cost = \[\[2,4,6\],\[5,3,8\],\[7,1,9\],\[4,6,2\],\[3,5,7\],\[8,2,4\]\]

**输出：** 18

**解释：**

最佳涂色顺序为 `[1, 3, 2, 3, 1, 2]`，对应的成本为 `[2, 8, 1, 2, 3, 2]`。满足以下条件：

- 不存在涂成相同颜色的相邻房屋。
- 位置 0 和 5 的房屋（等距于两端）涂成不同的颜色 `(1 != 2)`。
- 位置 1 和 4 的房屋（等距于两端）涂成不同的颜色 `(3 != 1)`。
- 位置 2 和 3 的房屋（等距于两端）涂成不同的颜色 `(2 != 3)`。

使房屋看起来漂亮的最低涂色成本为 `2 + 8 + 1 + 2 + 3 + 2 = 18`。

**提示：**

- `2 <= n <= 105`
- `n` 是偶数。
- `cost.length == n`
- `cost[i].length == 3`
- `0 <= cost[i][j] <= 105`

## English Statement

You are given an **even** integer `n` representing the number of houses arranged in a straight line, and a 2D array `cost` of size `n x 3`, where `cost[i][j]` represents the cost of painting house `i` with color `j + 1`.

The houses will look **beautiful** if they satisfy the following conditions:

- No **two** adjacent houses are painted the same color.
- Houses **equidistant** from the ends of the row are **not** painted the same color. For example, if `n = 6`, houses at positions `(0, 5)`, `(1, 4)`, and `(2, 3)` are considered equidistant.

Return the **minimum** cost to paint the houses such that they look **beautiful**.

**Example 1:**

**Input:** n = 4, cost = \[\[3,5,7\],\[6,2,9\],\[4,8,1\],\[7,3,5\]\]

**Output:** 9

**Explanation:**

The optimal painting sequence is `[1, 2, 3, 2]` with corresponding costs `[3, 2, 1, 3]`. This satisfies the following conditions:

- No adjacent houses have the same color.
- Houses at positions 0 and 3 (equidistant from the ends) are not painted the same color `(1 != 2)`.
- Houses at positions 1 and 2 (equidistant from the ends) are not painted the same color `(2 != 3)`.

The minimum cost to paint the houses so that they look beautiful is `3 + 2 + 1 + 3 = 9`.

**Example 2:**

**Input:** n = 6, cost = \[\[2,4,6\],\[5,3,8\],\[7,1,9\],\[4,6,2\],\[3,5,7\],\[8,2,4\]\]

**Output:** 18

**Explanation:**

The optimal painting sequence is `[1, 3, 2, 3, 1, 2]` with corresponding costs `[2, 8, 1, 2, 3, 2]`. This satisfies the following conditions:

- No adjacent houses have the same color.
- Houses at positions 0 and 5 (equidistant from the ends) are not painted the same color `(1 != 2)`.
- Houses at positions 1 and 4 (equidistant from the ends) are not painted the same color `(3 != 1)`.
- Houses at positions 2 and 3 (equidistant from the ends) are not painted the same color `(2 != 3)`.

The minimum cost to paint the houses so that they look beautiful is `2 + 8 + 1 + 2 + 3 + 2 = 18`.

**Constraints:**

- `2 <= n <= 105`
- `n` is even.
- `cost.length == n`
- `cost[i].length == 3`
- `0 <= cost[i][j] <= 105`

## Hints

- Use dynamic programming to calculate the minimum cost while ensuring that the adjacency and equidistant constraints are satisfied.
- Try all 9 combinations of colors for equidistant pairs to get the minimum cost.

## Similar Questions

- [粉刷房子 III](https://leetcode.cn/problems/paint-house-iii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int, cost: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(int n, vector<vector<int>>& cost) {
        
    }
};
```
