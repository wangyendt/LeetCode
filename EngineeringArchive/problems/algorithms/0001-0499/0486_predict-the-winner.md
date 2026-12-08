---
id: "486"
slug: "predict-the-winner"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","minimax-algorithm","array","math","dynamic-programming","game-theory","zero-sum-game"]
ac_rate: 60.529577196243864
likes: 803
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/predict-the-winner/"
leetcode_com_url: "https://leetcode.com/problems/predict-the-winner/"
---

# 486. 预测赢家 / Predict the Winner

## 中文题目

给你一个整数数组 `nums`。

玩家 1 和玩家 2 基于这个数组设计了一个游戏。

玩家 1 和玩家 2 轮流进行自己的回合，玩家 1 先手。开始时，两个玩家的初始分值都是 `0` 。

每一回合，玩家从数组的 **任意一端** 取一个数字（即，`nums[0]` 或 `nums[nums.length - 1]`），取到的数字将会从数组中 **移除**（数组长度减 `1` ）。玩家选中的数字将会加到他的得分上。当数组中没有剩余数字可取时，游戏结束。

如果玩家 1 能成为赢家，返回 `true` 。

**注意**，如果两个玩家得分相等，同样认为玩家 1 是游戏的赢家。你可以假设每个玩家的玩法都会使他的分数最大化。

**示例 1：**

**输入：**nums = \[1,5,2\]

**输出：**false

**解释：**

- 玩家 1 必须先取 1 或 2，两种选择都会导致相同的结果。
- 如果玩家 1 取 1，数组变为 `[5, 2]`。玩家 2 取 5，剩下 2 给玩家 1。
- 如果玩家 1 取 2，数组变为 `[1, 5]`。玩家 2 取 5，剩下 1 给玩家 1。
- 无论哪种情况，玩家 1 最终得到 `1 + 2 = 3`，玩家 2 得到 `5`。玩家 1 永远无法获胜，所以返回 `false`。

**示例 2：**

**输入：**nums = \[1,5,233,7\]

**输出：**true

**解释：**

- 玩家 1 先取 1，剩下 `[5,233,7]`。然后玩家 2 必须在 5 和 7 之间选择，无论玩家 2 选择哪个数字，玩家 1 在下一次回合都可以取 233。
- 玩家 1 的得分（234）高于玩家 2（12），所以返回 `true`。

**提示：**

- `1 <= nums.length <= 20`
- `0 <= nums[i] <= 107`

## English Statement

You are given an integer array `nums`.

Two players are playing a game with this array: Player 1 and Player 2.

Player 1 and Player 2 take turns, with Player 1 starting first. Both players start the game with a score of 0.

At each turn, the current player takes the number at **either end** of the array (i.e., `nums[0]` or `nums[nums.length - 1]`), **removing** it from the array and adding it to their own score. The game ends when there are no more elements in the array.

Return `true` if Player 1's final score is **greater than or equal** to Player 2's final score, and `false` otherwise.

**Note** that a tie counts as a win for Player 1. You may assume that both players play optimally.

**Example 1:**

**Input:** nums = \[1,5,2\]

**Output:** false

**Explanation:**

- Player 1 must open by taking either 1 or 2, and both choices lead to the same result.
- If Player 1 takes 1, the array becomes `[5,2]`. Player 2 takes 5, leaving 2 for Player 1.
- If Player 1 takes 2, the array becomes `[1,5]`. Player 2 takes 5, leaving 1 for Player 1.
- Either way, Player 1 finishes with `1 + 2 = 3` and Player 2 finishes with `5`. Player 1 can never win, so return `false`.

**Example 2:**

**Input:** nums = \[1,5,233,7\]

**Output:** true

**Explanation:**

- Player 1 first takes 1, leaving `[5,233,7]`. Player 2 must then choose between 5 and 7, and no matter which number Player 2 chooses, Player 1 can take 233 on the next turn.
- Player 1 finishes with a higher score (234) than Player 2 (12), so return `true`.

**Constraints:**

- `1 <= nums.length <= 20`
- `0 <= nums[i] <= 107`

## Hints

_No hints available._

## Similar Questions

- [我能赢吗](https://leetcode.cn/problems/can-i-win/) (Medium)
- [求出硬币游戏的赢家](https://leetcode.cn/problems/find-the-winning-player-in-coin-game/) (Easy)
- [求出胜利玩家的数目](https://leetcode.cn/problems/find-the-number-of-winning-players/) (Easy)
- [统计能获胜的出招序列数](https://leetcode.cn/problems/count-the-number-of-winning-sequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def predictTheWinner(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool predictTheWinner(vector<int>& nums) {
        
    }
};
```
