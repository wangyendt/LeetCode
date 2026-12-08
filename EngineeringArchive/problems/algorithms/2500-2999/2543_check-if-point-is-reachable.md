---
id: "2543"
slug: "check-if-point-is-reachable"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 50.35679532922478
likes: 34
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-point-is-reachable/"
leetcode_com_url: "https://leetcode.com/problems/check-if-point-is-reachable/"
---

# 2543. 判断一个点是否可以到达 / Check if Point Is Reachable

## 中文题目

给你一个无穷大的网格图。一开始你在 `(1, 1)` ，你需要通过有限步移动到达点 `(targetX, targetY)` 。

**每一步** ，你可以从点 `(x, y)` 移动到以下点之一：

- `(x, y - x)`
- `(x - y, y)`
- `(2 * x, y)`
- `(x, 2 * y)`

给你两个整数 `targetX` 和 `targetY` ，分别表示你最后需要到达点的 X 和 Y 坐标。如果你可以从 `(1, 1)` 出发到达这个点，请你返回`true` ，否则返回 `false` 。

**示例 1：**

```
输入：targetX = 6, targetY = 9
输出：false
解释：没法从 (1,1) 出发到达 (6,9) ，所以返回 false 。
```

**示例 2：**

```
输入：targetX = 4, targetY = 7
输出：true
解释：你可以按照以下路径到达：(1,1) -> (1,2) -> (1,4) -> (1,8) -> (1,7) -> (2,7) -> (4,7) 。
```

**提示：**

- `1 <= targetX, targetY <= 109`

## English Statement

There exists an infinitely large grid. You are currently at point `(1, 1)`, and you need to reach the point `(targetX, targetY)` using a finite number of steps.

In one **step**, you can move from point `(x, y)` to any one of the following points:

- `(x, y - x)`
- `(x - y, y)`
- `(2 * x, y)`
- `(x, 2 * y)`

Given two integers `targetX` and `targetY` representing the X-coordinate and Y-coordinate of your final position, return `true` *if you can reach the point from* `(1, 1)` *using some number of steps, and* `false` *otherwise*.

**Example 1:**

```
Input: targetX = 6, targetY = 9
Output: false
Explanation: It is impossible to reach (6,9) from (1,1) using any sequence of moves, so false is returned.
```

**Example 2:**

```
Input: targetX = 4, targetY = 7
Output: true
Explanation: You can follow the path (1,1) -> (1,2) -> (1,4) -> (1,8) -> (1,7) -> (2,7) -> (4,7).
```

**Constraints:**

- `1 <= targetX, targetY <= 109`

## Hints

- Let’s go in reverse order, from (targetX, targetY) to (1, 1). So, now we can move from (x, y) to (x+y, y), (x, y+x), (x/2, y) if x is even, and (x, y/2) if y is even.
- When is it optimal to use the third and fourth operations?
- Think how GCD of (x, y) is affected if we apply the first two operations.
- How can we check if we can reach (1, 1) using the GCD value calculate above?

## Similar Questions

- [到达终点](https://leetcode.cn/problems/reaching-points/) (Hard)
- [判断矩形的两个角落是否可达](https://leetcode.cn/problems/check-if-the-rectangle-corner-is-reachable/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def isReachable(self, targetX: int, targetY: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isReachable(int targetX, int targetY) {
        
    }
};
```
