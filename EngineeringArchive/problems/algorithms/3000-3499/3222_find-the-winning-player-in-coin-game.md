---
id: "3222"
slug: "find-the-winning-player-in-coin-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","game-theory","simulation"]
ac_rate: 66.61775318739475
likes: 30
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-winning-player-in-coin-game/"
leetcode_com_url: "https://leetcode.com/problems/find-the-winning-player-in-coin-game/"
---

# 3222. 求出硬币游戏的赢家 / Find the Winning Player in Coin Game

## 中文题目

给你两个 **正** 整数 `x` 和 `y` ，分别表示价值为 75 和 10 的硬币的数目。

Alice 和 Bob 正在玩一个游戏。每一轮中，Alice 先进行操作，Bob 后操作。每次操作中，玩家需要拿走价值 **总和** 为 115 的硬币。如果一名玩家无法执行此操作，那么这名玩家 **输掉** 游戏。

两名玩家都采取 **最优** 策略，请你返回游戏的赢家。

**示例 1：**

**输入：**x = 2, y = 7

**输出：**"Alice"

**解释：**

游戏一次操作后结束：

- Alice 拿走 1 枚价值为 75 的硬币和 4 枚价值为 10 的硬币。

**示例 2：**

**输入：**x = 4, y = 11

**输出：**"Bob"

**解释：**

游戏 2 次操作后结束：

- Alice 拿走 1 枚价值为 75 的硬币和 4 枚价值为 10 的硬币。
- Bob 拿走 1 枚价值为 75 的硬币和 4 枚价值为 10 的硬币。

**提示：**

- `1 <= x, y <= 100`

## English Statement

You are given two **positive** integers `x` and `y`, denoting the number of coins with values 75 and 10 *respectively*.

Alice and Bob are playing a game. Each turn, starting with **Alice**, the player must pick up coins with a **total** value 115. If the player is unable to do so, they **lose** the game.

Return the *name* of the player who wins the game if both players play **optimally**.

**Example 1:**

**Input:** x = 2, y = 7

**Output:** "Alice"

**Explanation:**

The game ends in a single turn:

- Alice picks 1 coin with a value of 75 and 4 coins with a value of 10.

**Example 2:**

**Input:** x = 4, y = 11

**Output:** "Bob"

**Explanation:**

The game ends in 2 turns:

- Alice picks 1 coin with a value of 75 and 4 coins with a value of 10.
- Bob picks 1 coin with a value of 75 and 4 coins with a value of 10.

**Constraints:**

- `1 <= x, y <= 100`

## Hints

- The only way to make 115 is to use one coin of value 75 and four coins of value 10. Each turn uses up these many coins.
- Hence the number of turns is `min(x, y / 4)`.
- Determine the winner from its parity.

## Similar Questions

- [我能赢吗](https://leetcode.cn/problems/can-i-win/) (Medium)
- [预测赢家](https://leetcode.cn/problems/predict-the-winner/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def winningPlayer(self, x: int, y: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string winningPlayer(int x, int y) {
        
    }
};
```
