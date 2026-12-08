---
id: "1931"
slug: "painting-a-grid-with-three-different-colors"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming","graph-coloring"]
ac_rate: 74.62721753993046
likes: 86
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/painting-a-grid-with-three-different-colors/"
leetcode_com_url: "https://leetcode.com/problems/painting-a-grid-with-three-different-colors/"
---

# 1931. 用三种不同颜色为网格涂色 / Painting a Grid With Three Different Colors

## 中文题目

给你两个整数 `m` 和 `n` 。构造一个 `m x n` 的网格，其中每个单元格最开始是白色。请你用 **红、绿、蓝** 三种颜色为每个单元格涂色。所有单元格都需要被涂色。

涂色方案需要满足：**不存在相邻两个单元格颜色相同的情况** 。返回网格涂色的方法数。因为答案可能非常大， 返回 **对** `109 + 7` **取余** 的结果。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/06/22/colorthegrid.png)

```
输入：m = 1, n = 1
输出：3
解释：如上图所示，存在三种可能的涂色方案。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/06/22/copy-of-colorthegrid.png)

```
输入：m = 1, n = 2
输出：6
解释：如上图所示，存在六种可能的涂色方案。
```

**示例 3：**

```
输入：m = 5, n = 5
输出：580986
```

**提示：**

- `1 <= m <= 5`
- `1 <= n <= 1000`

## English Statement

You are given two integers `m` and `n`. Consider an `m x n` grid where each cell is initially white. You can paint each cell **red**, **green**, or **blue**. All cells **must** be painted.

Return *the number of ways to color the grid with **no two adjacent cells having the same color***. Since the answer can be very large, return it **modulo** `109 + 7`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/06/22/colorthegrid.png)

```
Input: m = 1, n = 1
Output: 3
Explanation: The three possible colorings are shown in the image above.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/06/22/copy-of-colorthegrid.png)

```
Input: m = 1, n = 2
Output: 6
Explanation: The six possible colorings are shown in the image above.
```

**Example 3:**

```
Input: m = 5, n = 5
Output: 580986
```

**Constraints:**

- `1 <= m <= 5`
- `1 <= n <= 1000`

## Hints

- Represent each colored column by a bitmask based on each cell color.
- Use bitmasks DP with state (currentCell, prevColumn).

## Similar Questions

- [给 N x 3 网格图涂色的方案数](https://leetcode.cn/problems/number-of-ways-to-paint-n-3-grid/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int colorTheGrid(int m, int n) {
        
    }
};
```
