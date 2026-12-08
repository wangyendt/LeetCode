---
id: "1025"
slug: "divisor-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["brainteaser","math","dynamic-programming","game-theory","impartial-game"]
ac_rate: 71.09721168204852
likes: 455
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/divisor-game/"
leetcode_com_url: "https://leetcode.com/problems/divisor-game/"
---

# 1025. 除数博弈 / Divisor Game

## 中文题目

爱丽丝和鲍勃一起玩游戏，他们轮流行动。爱丽丝先手开局。

最初，黑板上有一个数字 `n` 。在每个玩家的回合，玩家需要执行以下操作：

- 选出任一整数 `x`，满足 `0 < x < n` 且 `n % x == 0` 。
- 用 `n - x` 替换黑板上的数字 `n` 。

如果玩家无法执行这些操作，就会输掉游戏。

*只有在爱丽丝在游戏中取得胜利时才返回 `true` 。假设两个玩家都以最佳状态参与游戏。*

**示例 1：**

```
输入：n = 2
输出：true
解释：爱丽丝选择 1，鲍勃无法进行操作。
```

**示例 2：**

```
输入：n = 3
输出：false
解释：爱丽丝选择 1，鲍勃也选择 1，然后爱丽丝无法进行操作。
```

**提示：**

- `1 <= n <= 1000`

## English Statement

Alice and Bob take turns playing a game, with Alice starting first.

Initially, there is a number `n` on the chalkboard. On each player's turn, that player makes a move consisting of:

- Choosing any integer `x` with `0 < x < n` and `n % x == 0`.
- Replacing the number `n` on the chalkboard with `n - x`.

Also, if a player cannot make a move, they lose the game.

Return `true` *if and only if Alice wins the game, assuming both players play optimally*.

**Example 1:**

```
Input: n = 2
Output: true
Explanation: Alice chooses 1, and Bob has no more moves.
```

**Example 2:**

```
Input: n = 3
Output: false
Explanation: Alice chooses 1, Bob chooses 1, and Alice has no more moves.
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

- If the current number is even, we can always subtract a 1 to make it odd. If the current number is odd, we must subtract an odd number to make it even.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def divisorGame(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool divisorGame(int n) {
        
    }
};
```
