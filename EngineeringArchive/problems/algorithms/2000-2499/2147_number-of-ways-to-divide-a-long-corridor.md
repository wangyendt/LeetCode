---
id: "2147"
slug: "number-of-ways-to-divide-a-long-corridor"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","dynamic-programming"]
ac_rate: 52.141376523908235
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-divide-a-long-corridor/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-divide-a-long-corridor/"
---

# 2147. 分隔长廊的方案数 / Number of Ways to Divide a Long Corridor

## 中文题目

在一个图书馆的走廊里，有一些座位和装饰植物排成一列。给你一个下标从 **0** 开始，长度为 `n` 的字符串 `corridor` ，它包含字母 `'S'` 和 `'P'` ，其中每个 `'S'` 表示一个座位，每个 `'P'` 表示一株植物。

在下标 `0` 的左边和下标 `n - 1` 的右边 **已经** 分别各放了一个屏风。你还需要额外放置一些屏风。每一个位置 `i - 1` 和 `i` 之间（`1 <= i <= n - 1`），至多能放一个屏风。

请你将走廊用屏风划分为若干段，且每一段内都 **恰好有两个座位** ，而每一段内植物的数目没有要求。可能有多种划分方案，如果两个方案中有任何一个屏风的位置不同，那么它们被视为 **不同** 方案。

请你返回划分走廊的方案数。由于答案可能很大，请你返回它对 `109 + 7` **取余** 的结果。如果没有任何方案，请返回 `0` 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/12/04/1.png)

```
输入：corridor = "SSPPSPS"
输出：3
解释：总共有 3 种不同分隔走廊的方案。
上图中黑色的竖线表示已经放置好的屏风。
上图每种方案中，每一段都恰好有 两个 座位。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/12/04/2.png)

```
输入：corridor = "PPSPSP"
输出：1
解释：只有 1 种分隔走廊的方案，就是不放置任何屏风。
放置任何的屏风都会导致有一段无法恰好有 2 个座位。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/12/12/3.png)

```
输入：corridor = "S"
输出：0
解释：没有任何方案，因为总是有一段无法恰好有 2 个座位。
```

**提示：**

- `n == corridor.length`
- `1 <= n <= 105`
- `corridor[i]` 要么是 `'S'` ，要么是 `'P'` 。

## English Statement

Along a long library corridor, there is a line of seats and decorative plants. You are given a **0-indexed** string `corridor` of length `n` consisting of letters `'S'` and `'P'` where each `'S'` represents a seat and each `'P'` represents a plant.

One room divider has **already** been installed to the left of index `0`, and **another** to the right of index `n - 1`. Additional room dividers can be installed. For each position between indices `i - 1` and `i` (`1 <= i <= n - 1`), at most one divider can be installed.

Divide the corridor into non-overlapping sections, where each section has **exactly two seats** with any number of plants. There may be multiple ways to perform the division. Two ways are **different** if there is a position with a room divider installed in the first way but not in the second way.

Return *the number of ways to divide the corridor*. Since the answer may be very large, return it **modulo** `109 + 7`. If there is no way, return `0`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/12/04/1.png)

```
Input: corridor = "SSPPSPS"
Output: 3
Explanation: There are 3 different ways to divide the corridor.
The black bars in the above image indicate the two room dividers already installed.
Note that in each of the ways, each section has exactly two seats.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/12/04/2.png)

```
Input: corridor = "PPSPSP"
Output: 1
Explanation: There is only 1 way to divide the corridor, by not installing any additional dividers.
Installing any would create some section that does not have exactly two seats.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/12/12/3.png)

```
Input: corridor = "S"
Output: 0
Explanation: There is no way to divide the corridor because there will always be a section that does not have exactly two seats.
```

**Constraints:**

- `n == corridor.length`
- `1 <= n <= 105`
- `corridor[i]` is either `'S'` or `'P'`.

## Hints

- Divide the corridor into segments. Each segment has two seats, starts precisely with one seat, and ends precisely with the other seat.
- How many dividers can you install between two adjacent segments? You must install precisely one. Otherwise, you would have created a section with not exactly two seats.
- If there are k plants between two adjacent segments, there are k + 1 positions (ways) you could install the divider you must install.
- The problem now becomes: Find the product of all possible positions between every two adjacent segments.

## Similar Questions

- [解码方法 II](https://leetcode.cn/problems/decode-ways-ii/) (Hard)
- [切棍子的最小成本](https://leetcode.cn/problems/minimum-cost-to-cut-a-stick/) (Hard)
- [将数组分成三个子数组的方案数](https://leetcode.cn/problems/ways-to-split-array-into-three-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfWays(self, corridor: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfWays(string corridor) {
        
    }
};
```
