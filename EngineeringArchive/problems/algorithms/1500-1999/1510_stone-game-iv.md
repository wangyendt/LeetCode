---
id: "1510"
slug: "stone-game-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["minimax-algorithm","math","dynamic-programming","game-theory","nim-game","sprague-grundy-theorem","zero-sum-game"]
ac_rate: 67.21931044318465
likes: 94
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/stone-game-iv/"
leetcode_com_url: "https://leetcode.com/problems/stone-game-iv/"
---

# 1510. 石子游戏 IV / Stone Game IV

## 中文题目

Alice 和 Bob 两个人轮流玩一个游戏，Alice 先手。

一开始，有 `n` 个石子堆在一起。每个人轮流操作，正在操作的玩家可以从石子堆里拿走 **任意** 非零 **平方数** 个石子。

如果石子堆里没有石子了，则无法操作的玩家输掉游戏。

给你正整数 `n` ，且已知两个人都采取最优策略。如果 Alice 会赢得比赛，那么返回 `True` ，否则返回 `False` 。

**示例 1：**

```
输入：n = 1
输出：true
解释：Alice 拿走 1 个石子并赢得胜利，因为 Bob 无法进行任何操作。
```

**示例 2：**

```
输入：n = 2
输出：false
解释：Alice 只能拿走 1 个石子，然后 Bob 拿走最后一个石子并赢得胜利（2 -> 1 -> 0）。
```

**示例 3：**

```
输入：n = 4
输出：true
解释：n 已经是一个平方数，Alice 可以一次全拿掉 4 个石子并赢得胜利（4 -> 0）。
```

**示例 4：**

```
输入：n = 7
输出：false
解释：当 Bob 采取最优策略时，Alice 无法赢得比赛。
如果 Alice 一开始拿走 4 个石子， Bob 会拿走 1 个石子，然后 Alice 只能拿走 1 个石子，Bob 拿走最后一个石子并赢得胜利（7 -> 3 -> 2 -> 1 -> 0）。
如果 Alice 一开始拿走 1 个石子， Bob 会拿走 4 个石子，然后 Alice 只能拿走 1 个石子，Bob 拿走最后一个石子并赢得胜利（7 -> 6 -> 2 -> 1 -> 0）。
```

**示例 5：**

```
输入：n = 17
输出：false
解释：如果 Bob 采取最优策略，Alice 无法赢得胜利。
```

**提示：**

- `1 <= n <= 10^5`

## English Statement

Alice and Bob take turns playing a game, with Alice starting first.

Initially, there are `n` stones in a pile. On each player's turn, that player makes a *move* consisting of removing **any** non-zero **square number** of stones in the pile.

Also, if a player cannot make a move, he/she loses the game.

Given a positive integer `n`, return `true` if and only if Alice wins the game otherwise return `false`, assuming both players play optimally.

**Example 1:**

```
Input: n = 1
Output: true
Explanation: Alice can remove 1 stone winning the game because Bob doesn't have any moves.
```

**Example 2:**

```
Input: n = 2
Output: false
Explanation: Alice can only remove 1 stone, after that Bob removes the last one winning the game (2 -> 1 -> 0).
```

**Example 3:**

```
Input: n = 4
Output: true
Explanation: n is already a perfect square, Alice can win with one move, removing 4 stones (4 -> 0).
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- Use dynamic programming to keep track of winning and losing states. Given some number of stones, Alice can win if she can force Bob onto a losing state.

## Similar Questions

- [石子游戏 V](https://leetcode.cn/problems/stone-game-v/) (Hard)
- [石子游戏 VI](https://leetcode.cn/problems/stone-game-vi/) (Medium)
- [石子游戏 VII](https://leetcode.cn/problems/stone-game-vii/) (Medium)
- [石子游戏 VIII](https://leetcode.cn/problems/stone-game-viii/) (Hard)
- [石子游戏 IX](https://leetcode.cn/problems/stone-game-ix/) (Medium)
- [移除石头游戏](https://leetcode.cn/problems/stone-removal-game/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def winnerSquareGame(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool winnerSquareGame(int n) {
        
    }
};
```
