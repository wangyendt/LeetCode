---
id: "2849"
slug: "determine-if-a-cell-is-reachable-at-a-given-time"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 27.06174740968916
likes: 23
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/determine-if-a-cell-is-reachable-at-a-given-time/"
leetcode_com_url: "https://leetcode.com/problems/determine-if-a-cell-is-reachable-at-a-given-time/"
---

# 2849. 判断能否在给定时间到达单元格 / Determine if a Cell Is Reachable at a Given Time

## 中文题目

给你四个整数 `sx`、`sy`、`fx`、`fy` 以及一个 **非负整数** `t` 。

在一个无限的二维网格中，你从单元格 `(sx, sy)` 开始出发。每一秒，你 **必须** 移动到任一与之前所处单元格相邻的单元格中。

如果你能在 **恰好** `t` **秒** 后到达单元格 `(fx, fy)` ，返回 `true` ；否则，返回 `false` 。

单元格的 **相邻单元格** 是指该单元格周围与其至少共享一个角的 8 个单元格。你可以多次访问同一个单元格。

**示例 1：**

![](https://assets.leetcode.com/uploads/2023/08/05/example2.svg)

```
输入：sx = 2, sy = 4, fx = 7, fy = 7, t = 6
输出：true
解释：从单元格 (2, 4) 开始出发，穿过上图标注的单元格，可以在恰好 6 秒后到达单元格 (7, 7) 。 
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2023/08/05/example1.svg)

```
输入：sx = 3, sy = 1, fx = 7, fy = 3, t = 3
输出：false
解释：从单元格 (3, 1) 开始出发，穿过上图标注的单元格，至少需要 4 秒后到达单元格 (7, 3) 。 因此，无法在 3 秒后到达单元格 (7, 3) 。
```

**提示：**

- `1 <= sx, sy, fx, fy <= 109`
- `0 <= t <= 109`

## English Statement

You are given four integers `sx`, `sy`, `fx`, `fy`, and a **non-negative** integer `t`.

In an infinite 2D grid, you start at the cell `(sx, sy)`. Each second, you **must** move to any of its adjacent cells.

Return `true` *if you can reach cell* `(fx, fy)` *after **exactly*** `t` ***seconds***, *or* `false` *otherwise*.

A cell's **adjacent cells** are the 8 cells around it that share at least one corner with it. You can visit the same cell several times.

**Example 1:**

![](https://assets.leetcode.com/uploads/2023/08/05/example2.svg)

```
Input: sx = 2, sy = 4, fx = 7, fy = 7, t = 6
Output: true
Explanation: Starting at cell (2, 4), we can reach cell (7, 7) in exactly 6 seconds by going through the cells depicted in the picture above. 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2023/08/05/example1.svg)

```
Input: sx = 3, sy = 1, fx = 7, fy = 3, t = 3
Output: false
Explanation: Starting at cell (3, 1), it takes at least 4 seconds to reach cell (7, 3) by going through the cells depicted in the picture above. Hence, we cannot reach cell (7, 3) at the third second.
```

**Constraints:**

- `1 <= sx, sy, fx, fy <= 109`
- `0 <= t <= 109`

## Hints

- Minimum time to reach the cell should be less than or equal to given time.
- The answer is true if `t` is greater or equal than the Chebyshev distance from `(sx, sy)` to `(fx, fy)`. However, there is one more edge case to be considered.
- The answer is false If `sx == fx` and `sy == fy`

## Similar Questions

- [到达终点](https://leetcode.cn/problems/reaching-points/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isReachableAtTime(self, sx: int, sy: int, fx: int, fy: int, t: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isReachableAtTime(int sx, int sy, int fx, int fy, int t) {
        
    }
};
```
