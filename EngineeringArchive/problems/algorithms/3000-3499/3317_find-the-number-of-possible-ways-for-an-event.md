---
id: "3317"
slug: "find-the-number-of-possible-ways-for-an-event"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 54.591663842765165
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-possible-ways-for-an-event/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-possible-ways-for-an-event/"
---

# 3317. 安排活动的方案数 / Find the Number of Possible Ways for an Event

## 中文题目

给你三个整数 `n` ，`x` 和 `y` 。

一个活动总共有 `n` 位表演者。每一位表演者会 **被安排** 到 `x` 个节目之一，有可能有节目 **没有** 任何表演者。

所有节目都安排完毕后，评委会给每一个 **有表演者的** 节目打分，分数是一个 `[1, y]` 之间的整数。

请你返回 **总** 的活动方案数。

答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**注意** ，如果两个活动满足以下条件 **之一** ，那么它们被视为 **不同** 的活动：

- **存在** 一个表演者在不同的节目中表演。
- **存在** 一个节目的分数不同。

**示例 1：**

**输入：**n = 1, x = 2, y = 3

**输出：**6

**解释：**

- 表演者可以在节目 1 或者节目 2 中表演。
- 评委可以给这唯一一个有表演者的节目打分 1 ，2 或者 3 。

**示例 2：**

**输入：**n = 5, x = 2, y = 1

**输出：**32

**解释：**

- 每一位表演者被安排到节目 1 或者 2 。
- 所有的节目分数都为 1 。

**示例 3：**

**输入：**n = 3, x = 3, y = 4

**输出：**684

**提示：**

- `1 <= n, x, y <= 1000`

## English Statement

You are given three integers `n`, `x`, and `y`.

An event is being held for `n` performers. When a performer arrives, they are **assigned** to one of the `x` stages. All performers assigned to the **same** stage will perform together as a band, though some stages *might* remain **empty**.

After all performances are completed, the jury will **award** each band a score in the range `[1, y]`.

Return the **total** number of possible ways the event can take place.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Note** that two events are considered to have been held **differently** if **either** of the following conditions is satisfied:

- **Any** performer is *assigned* a different stage.
- **Any** band is *awarded* a different score.

**Example 1:**

**Input:** n = 1, x = 2, y = 3

**Output:** 6

**Explanation:**

- There are 2 ways to assign a stage to the performer.
- The jury can award a score of either 1, 2, or 3 to the only band.

**Example 2:**

**Input:** n = 5, x = 2, y = 1

**Output:** 32

**Explanation:**

- Each performer will be assigned either stage 1 or stage 2.
- All bands will be awarded a score of 1.

**Example 3:**

**Input:** n = 3, x = 3, y = 4

**Output:** 684

**Constraints:**

- `1 <= n, x, y <= 1000`

## Hints

- Fix the number of stages.
- Assign the Performers to the stages.
- Use inclusion-exclusion to ensure that no stage has 0 performers.

## Similar Questions

- [单面值组合的第 K 小金额](https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfWays(self, n: int, x: int, y: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfWays(int n, int x, int y) {
        
    }
};
```
