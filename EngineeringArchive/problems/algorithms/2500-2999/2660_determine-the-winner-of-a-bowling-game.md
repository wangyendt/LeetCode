---
id: "2660"
slug: "determine-the-winner-of-a-bowling-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 46.53914296867962
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/determine-the-winner-of-a-bowling-game/"
leetcode_com_url: "https://leetcode.com/problems/determine-the-winner-of-a-bowling-game/"
---

# 2660. 保龄球游戏的获胜者 / Determine the Winner of a Bowling Game

## 中文题目

给你两个下标从 **0** 开始的整数数组 `player1` 和 `player2` ，分别表示玩家 1 和玩家 2 击中的瓶数。

保龄球比赛由 `n` 轮组成，每轮的瓶数恰好为 `10` 。

假设玩家在第 `i` 轮中击中 `xi` 个瓶子。玩家第 `i` 轮的价值为：

- 如果玩家在该轮的前两轮的任何一轮中击中了 `10` 个瓶子，则为 `2xi` 。
- 否则，为 `xi` 。

玩家的得分是其 `n` 轮价值的总和。

返回

- 如果玩家 1 的得分高于玩家 2 的得分，则为 `1` ；
- 如果玩家 2 的得分高于玩家 1 的得分，则为 `2` ；
- 如果平局，则为 `0` 。

**示例 1：**

**输入：**player1 = \[5,10,3,2\], player2 = \[6,5,7,3\]

**输出：**1

**解释：**

玩家 1 的分数为 5 + 10 + 2\*3 + 2\*2 = 25。

玩家 2 的分数为 6 + 5 + 7 + 3 = 21。

**示例 2：**

**输入：**player1 = \[3,5,7,6\], player2 = \[8,10,10,2\]

**输出：**2

**解释：**

玩家 1 的分数为 3 + 5 + 7 + 6 = 21。

玩家 2 的分数为 8 + 10 + 2\*10 + 2\*2 = 42。

**示例 3：**

**输入：**player1 = \[2,3\], player2 = \[4,1\]

**输出：**0

**解释：**

玩家 1 的分数为 2 + 3 = 5。

玩家 2 的分数为 4 + 1 = 5。

**示例 4：**

**输入：**player1 = \[1,1,1,10,10,10,10\], player2 = \[10,10,10,10,1,1,1\]

**输出：**2

**解释：**

玩家 1 的分数为 1 + 1 + 1 + 10 + 2\*10 + 2\*10 + 2\*10 = 73。

玩家 2 的分数为 is 10 + 2\*10 + 2\*10 + 2\*10 + 2\*1 + 2\*1 + 1 = 75。

**提示：**

- `n == player1.length == player2.length`
- `1 <= n <= 1000`
- `0 <= player1[i], player2[i] <= 10`

## English Statement

You are given two **0-indexed** integer arrays `player1` and `player2`, representing the number of pins that player 1 and player 2 hit in a bowling game, respectively.

The bowling game consists of `n` turns, and the number of pins in each turn is exactly 10.

Assume a player hits `xi` pins in the i<sup>th</sup> turn. The value of the i<sup>th</sup> turn for the player is:

- `2xi` if the player hits 10 pins **in either (i - 1)<sup>th</sup> or (i - 2)<sup>th</sup> turn**.
- Otherwise, it is `xi`.

The **score** of the player is the sum of the values of their `n` turns.

Return

- 1 if the score of player 1 is more than the score of player 2,
- 2 if the score of player 2 is more than the score of player 1, and
- 0 in case of a draw.

**Example 1:**

**Input:** player1 = \[5,10,3,2\], player2 = \[6,5,7,3\]

**Output:** 1

**Explanation:**

The score of player 1 is 5 + 10 + 2\*3 + 2\*2 = 25.

The score of player 2 is 6 + 5 + 7 + 3 = 21.

**Example 2:**

**Input:** player1 = \[3,5,7,6\], player2 = \[8,10,10,2\]

**Output:** 2

**Explanation:**

The score of player 1 is 3 + 5 + 7 + 6 = 21.

The score of player 2 is 8 + 10 + 2\*10 + 2\*2 = 42.

**Example 3:**

**Input:** player1 = \[2,3\], player2 = \[4,1\]

**Output:** 0

**Explanation:**

The score of player1 is 2 + 3 = 5.

The score of player2 is 4 + 1 = 5.

**Example 4:**

**Input:** player1 = \[1,1,1,10,10,10,10\], player2 = \[10,10,10,10,1,1,1\]

**Output:** 2

**Explanation:**

The score of player1 is 1 + 1 + 1 + 10 + 2\*10 + 2\*10 + 2\*10 = 73.

The score of player2 is 10 + 2\*10 + 2\*10 + 2\*10 + 2\*1 + 2\*1 + 1 = 75.

**Constraints:**

- `n == player1.length == player2.length`
- `1 <= n <= 1000`
- `0 <= player1[i], player2[i] <= 10`

## Hints

- Think about simulating the process to calculate the answer.
- Iterate over each element and check the previous two elements. See if one of them is 10 and can affect the score.

## Similar Questions

- [前五科的均分](https://leetcode.cn/problems/high-five/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isWinner(self, player1: List[int], player2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int isWinner(vector<int>& player1, vector<int>& player2) {
        
    }
};
```
