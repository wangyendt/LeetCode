---
id: "2550"
slug: "count-collisions-of-monkeys-on-a-polygon"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","math"]
ac_rate: 31.86381002322271
likes: 30
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-collisions-of-monkeys-on-a-polygon/"
leetcode_com_url: "https://leetcode.com/problems/count-collisions-of-monkeys-on-a-polygon/"
---

# 2550. 猴子碰撞的方法数 / Count Collisions of Monkeys on a Polygon

## 中文题目

现在有一个正凸多边形，其上共有 `n` 个顶点。顶点按顺时针方向从 `0` 到 `n - 1` 依次编号。每个顶点上 **正好有一只猴子** 。下图中是一个 6 个顶点的凸多边形。

![](https://assets.leetcode.com/uploads/2023/01/22/hexagon.jpg)

每个猴子同时移动到相邻的顶点。顶点 `i` 的相邻顶点可以是：

- 顺时针方向的顶点 `(i + 1) % n` ，或
- 逆时针方向的顶点 `(i - 1 + n) % n` 。

如果移动后至少有两只猴子停留在同一个顶点上或者相交在一条边上，则会发生 **碰撞** 。

返回猴子至少发生 **一次碰撞** 的移动方法数。由于答案可能非常大，请返回对 `109+7` 取余后的结果。

**注意**，每只猴子只能移动一次。

**示例 1：**

```
输入：n = 3
输出：6
解释：共计 8 种移动方式。
下面列出两种会发生碰撞的方式：
- 猴子 1 顺时针移动；猴子 2 逆时针移动；猴子 3 顺时针移动。猴子 1 和猴子 2 碰撞。
- 猴子 1 逆时针移动；猴子 2 逆时针移动；猴子 3 顺时针移动。猴子 1 和猴子 3 碰撞。
可以证明，有 6 种让猴子碰撞的方法。
```

**示例 2：**

```
输入：n = 4
输出：14
解释：可以证明，有 14 种让猴子碰撞的方法。
```

**提示：**

- `3 <= n <= 109`

## English Statement

There is a regular convex polygon with `n` vertices. The vertices are labeled from `0` to `n - 1` in a clockwise direction, and each vertex has **exactly one monkey**. The following figure shows a convex polygon of `6` vertices.

![](https://assets.leetcode.com/uploads/2023/01/22/hexagon.jpg)

Simultaneously, each monkey moves to a neighboring vertex. A **collision** happens if at least two monkeys reside on the same vertex after the movement or intersect on an edge.

Return the number of ways the monkeys can move so that at least **one collision** happens. Since the answer may be very large, return it modulo `109 + 7`.

**Example 1:**

**Input:** n = 3

**Output:** 6

**Explanation:**

There are 8 total possible movements.  
 Two ways such that they collide at some point are:

- Monkey 1 moves in a clockwise direction; monkey 2 moves in an anticlockwise direction; monkey 3 moves in a clockwise direction. Monkeys 1 and 2 collide.
- Monkey 1 moves in an anticlockwise direction; monkey 2 moves in an anticlockwise direction; monkey 3 moves in a clockwise direction. Monkeys 1 and 3 collide.

**Example 2:**

**Input:** n = 4

**Output:** 14

**Constraints:**

- `3 <= n <= 109`

## Hints

- Try counting the number of ways in which the monkeys will not collide.

## Similar Questions

- [Pow(x, n)](https://leetcode.cn/problems/powx-n/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def monkeyMove(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int monkeyMove(int n) {
        
    }
};
```
