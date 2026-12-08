---
id: "3021"
slug: "alice-and-bob-playing-flower-game"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 60.1773205644479
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/alice-and-bob-playing-flower-game/"
leetcode_com_url: "https://leetcode.com/problems/alice-and-bob-playing-flower-game/"
---

# 3021. Alice 和 Bob 玩鲜花游戏 / Alice and Bob Playing Flower Game

## 中文题目

Alice 和 Bob 在一片田野上玩一个回合制游戏，他们之间有两排花。Alice 和 Bob 之间第一排有 `x` 朵花，第二排有 `y` 朵花。

![](https://assets.leetcode.com/uploads/2025/08/27/3021.png)

游戏过程如下：

1. Alice 先行动。
2. 每一次行动中，当前玩家必须选择其中一排，然后在这边摘一朵鲜花。
3. 一次行动结束后，如果两排上都没有剩下鲜花，那么 **当前** 玩家抓住对手并赢得游戏的胜利。

给你两个整数 `n` 和 `m` ，你的任务是求出满足以下条件的所有 `(x, y)` 对：

- 按照上述规则，Alice 必须赢得游戏。
- 第一排的鲜花数目 `x` 必须在区间 `[1,n]` 之间。
- 第二排的鲜花数目 `y` 必须在区间 `[1,m]` 之间。

请你返回满足题目描述的数对 `(x, y)` 的数目。

**示例 1：**

```
输入：n = 3, m = 2
输出：3
解释：以下数对满足题目要求：(1,2) ，(3,2) ，(2,1) 。
```

**示例 2：**

```
输入：n = 1, m = 1
输出：0
解释：没有数对满足题目要求。
```

**提示：**

- `1 <= n, m <= 105`

## English Statement

Alice and Bob are playing a turn-based game on a field, with two lanes of flowers between them. There are `x` flowers in the first lane between Alice and Bob, and `y` flowers in the second lane between them.

![](https://assets.leetcode.com/uploads/2025/08/27/3021.png)

The game proceeds as follows:

1. Alice takes the first turn.
2. In each turn, a player must choose either one of the lane and pick one flower from that side.
3. At the end of the turn, if there are no flowers left at all in either lane, the **current** player captures their opponent and wins the game.

Given two integers, `n` and `m`, the task is to compute the number of possible pairs `(x, y)` that satisfy the conditions:

- Alice must win the game according to the described rules.
- The number of flowers `x` in the first lane must be in the range `[1,n]`.
- The number of flowers `y` in the second lane must be in the range `[1,m]`.

Return *the number of possible pairs* `(x, y)` *that satisfy the conditions mentioned in the statement*.

**Example 1:**

```
Input: n = 3, m = 2
Output: 3
Explanation: The following pairs satisfy conditions described in the statement: (1,2), (3,2), (2,1).
```

**Example 2:**

```
Input: n = 1, m = 1
Output: 0
Explanation: No pairs satisfy the conditions described in the statement.
```

**Constraints:**

- `1 <= n, m <= 105`

## Hints

- (x, y) is valid if and only if they have different parities.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def flowerGame(self, n: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long flowerGame(int n, int m) {
        
    }
};
```
