---
id: "3238"
slug: "find-the-number-of-winning-players"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 70.52118485189351
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-winning-players/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-winning-players/"
---

# 3238. 求出胜利玩家的数目 / Find the Number of Winning Players

## 中文题目

给你一个整数 `n` ，表示在一个游戏中的玩家数目。同时给你一个二维整数数组 `pick` ，其中 `pick[i] = [xi, yi]` 表示玩家 `xi` 获得了一个颜色为 `yi` 的球。

如果玩家 `i` 获得的球中任何一种颜色球的数目 **严格大于** `i` 个，那么我们说玩家 `i` 是胜利玩家。换句话说：

- 如果玩家 0 获得了任何的球，那么玩家 0 是胜利玩家。
- 如果玩家 1 获得了至少 2 个相同颜色的球，那么玩家 1 是胜利玩家。
- ...
- 如果玩家 `i` 获得了至少 `i + 1` 个相同颜色的球，那么玩家 `i` 是胜利玩家。

请你返回游戏中 **胜利玩家** 的数目。

**注意**，可能有多个玩家是胜利玩家。

**示例 1：**

**输入：**n = 4, pick = \[\[0,0\],\[1,0\],\[1,0\],\[2,1\],\[2,1\],\[2,0\]\]

**输出：**2

**解释：**

玩家 0 和玩家 1 是胜利玩家，玩家 2 和玩家 3 不是胜利玩家。

**示例 2：**

**输入：**n = 5, pick = \[\[1,1\],\[1,2\],\[1,3\],\[1,4\]\]

**输出：**0

**解释：**

没有胜利玩家。

**示例 3：**

**输入：**n = 5, pick = \[\[1,1\],\[2,4\],\[2,4\],\[2,4\]\]

**输出：**1

**解释：**

玩家 2 是胜利玩家，因为玩家 2 获得了 3 个颜色为 4 的球。

**提示：**

- `2 <= n <= 10`
- `1 <= pick.length <= 100`
- `pick[i].length == 2`
- ` 0 <= xi <= n - 1  `
- `0 <= yi <= 10`

## English Statement

You are given an integer `n` representing the number of players in a game and a 2D array `pick` where `pick[i] = [xi, yi]` represents that the player `xi` picked a ball of color `yi`.

Player `i` **wins** the game if they pick **strictly more** than `i` balls of the **same** color. In other words,

- Player 0 wins if they pick any ball.
- Player 1 wins if they pick at least two balls of the *same* color.
- ...
- Player `i` wins if they pick at least `i + 1` balls of the *same* color.

Return the number of players who **win** the game.

**Note** that *multiple* players can win the game.

**Example 1:**

**Input:** n = 4, pick = \[\[0,0\],\[1,0\],\[1,0\],\[2,1\],\[2,1\],\[2,0\]\]

**Output:** 2

**Explanation:**

Player 0 and player 1 win the game, while players 2 and 3 do not win.

**Example 2:**

**Input:** n = 5, pick = \[\[1,1\],\[1,2\],\[1,3\],\[1,4\]\]

**Output:** 0

**Explanation:**

No player wins the game.

**Example 3:**

**Input:** n = 5, pick = \[\[1,1\],\[2,4\],\[2,4\],\[2,4\]\]

**Output:** 1

**Explanation:**

Player 2 wins the game by picking 3 balls with color 4.

**Constraints:**

- `2 <= n <= 10`
- `1 <= pick.length <= 100`
- `pick[i].length == 2`
- ` 0 <= xi <= n - 1  `
- `0 <= yi <= 10`

## Hints

- Keep track of the number of balls of each color for each user using hashing.
- Find the maximum color that occurred for each player.

## Similar Questions

- [我能赢吗](https://leetcode.cn/problems/can-i-win/) (Medium)
- [预测赢家](https://leetcode.cn/problems/predict-the-winner/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def winningPlayerCount(self, n: int, pick: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int winningPlayerCount(int n, vector<vector<int>>& pick) {
        
    }
};
```
