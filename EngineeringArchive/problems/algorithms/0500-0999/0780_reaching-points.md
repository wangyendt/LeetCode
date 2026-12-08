---
id: "780"
slug: "reaching-points"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","greatest-common-divisor","euclidean-algorithm"]
ac_rate: 38.20909945674885
likes: 315
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reaching-points/"
leetcode_com_url: "https://leetcode.com/problems/reaching-points/"
---

# 780. 到达终点 / Reaching Points

## 中文题目

给定四个整数 `sx` , `sy` ，`tx` 和 `ty`，如果通过一系列的**转换**可以从起点 `(sx, sy)` 到达终点 `(tx, ty)`，则返回 `true`，否则返回 `false`。

从点 `(x, y)` 可以**转换**到 `(x, x+y)` 或者 `(x+y, y)`。

**示例 1:**

```
输入: sx = 1, sy = 1, tx = 3, ty = 5
输出: true
解释:
可以通过以下一系列转换从起点转换到终点：
(1, 1) -> (1, 2)
(1, 2) -> (3, 2)
(3, 2) -> (3, 5)
```

**示例 2:**

```
输入: sx = 1, sy = 1, tx = 2, ty = 2 
输出: false
```

**示例 3:**

```
输入: sx = 1, sy = 1, tx = 1, ty = 1 
输出: true
```

**提示:**

- `1 <= sx, sy, tx, ty <= 109`

## English Statement

Given four integers `sx`, `sy`, `tx`, and `ty`, return `true` *if it is possible to convert the point* `(sx, sy)` *to the point* `(tx, ty)` *through some operations**, or* `false` *otherwise*.

The allowed operation on some point `(x, y)` is to convert it to either `(x, x + y)` or `(x + y, y)`.

**Example 1:**

```
Input: sx = 1, sy = 1, tx = 3, ty = 5
Output: true
Explanation:
One series of moves that transforms the starting point to the target is:
(1, 1) -> (1, 2)
(1, 2) -> (3, 2)
(3, 2) -> (3, 5)
```

**Example 2:**

```
Input: sx = 1, sy = 1, tx = 2, ty = 2
Output: false
```

**Example 3:**

```
Input: sx = 1, sy = 1, tx = 1, ty = 1
Output: true
```

**Constraints:**

- `1 <= sx, sy, tx, ty <= 109`

## Hints

_No hints available._

## Similar Questions

- [恰好移动 k 步到达某一位置的方法数目](https://leetcode.cn/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/) (Medium)
- [判断一个点是否可以到达](https://leetcode.cn/problems/check-if-point-is-reachable/) (Hard)
- [判断能否在给定时间到达单元格](https://leetcode.cn/problems/determine-if-a-cell-is-reachable-at-a-given-time/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def reachingPoints(self, sx: int, sy: int, tx: int, ty: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool reachingPoints(int sx, int sy, int tx, int ty) {
        
    }
};
```
