---
id: "1900"
slug: "the-earliest-and-latest-rounds-where-players-compete"
difficulty: "Hard"
category: "Algorithms"
tags: ["memoization","dynamic-programming"]
ac_rate: 61.08083899380458
likes: 55
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-earliest-and-latest-rounds-where-players-compete/"
leetcode_com_url: "https://leetcode.com/problems/the-earliest-and-latest-rounds-where-players-compete/"
---

# 1900. 最佳运动员的比拼回合 / The Earliest and Latest Rounds Where Players Compete

## 中文题目

`n` 名运动员参与一场锦标赛，所有运动员站成一排，并根据 **最开始的** 站位从 `1` 到 `n` 编号（运动员 `1` 是这一排中的第一个运动员，运动员 `2` 是第二个运动员，依此类推）。

锦标赛由多个回合组成（从回合 `1` 开始）。每一回合中，这一排从前往后数的第 `i` 名运动员需要与从后往前数的第 `i` 名运动员比拼，获胜者将会进入下一回合。如果当前回合中运动员数目为奇数，那么中间那位运动员将轮空晋级下一回合。

- 例如，当前回合中，运动员 `1, 2, 4, 6, 7` 站成一排

  - 运动员 `1` 需要和运动员 `7` 比拼
  - 运动员 `2` 需要和运动员 `6` 比拼
  - 运动员 `4` 轮空晋级下一回合

每回合结束后，获胜者将会基于最开始分配给他们的原始顺序（升序）重新排成一排。

编号为 `firstPlayer` 和 `secondPlayer` 的运动员是本场锦标赛中的最佳运动员。在他们开始比拼之前，完全可以战胜任何其他运动员。而任意两个其他运动员进行比拼时，其中任意一个都有获胜的可能，因此你可以 **裁定** 谁是这一回合的获胜者。

给你三个整数 `n`、`firstPlayer` 和 `secondPlayer` 。返回一个由两个值组成的整数数组，分别表示两位最佳运动员在本场锦标赛中比拼的 **最早** 回合数和 **最晚** 回合数。

**示例 1：**

```
输入：n = 11, firstPlayer = 2, secondPlayer = 4
输出：[3,4]
解释：
一种能够产生最早回合数的情景是：
回合 1：1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
回合 2：2, 3, 4, 5, 6, 11
回合 3：2, 3, 4
一种能够产生最晚回合数的情景是：
回合 1：1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
回合 2：1, 2, 3, 4, 5, 6
回合 3：1, 2, 4
回合 4：2, 4
```

**示例 2：**

```
输入：n = 5, firstPlayer = 1, secondPlayer = 5
输出：[1,1]
解释：两名最佳运动员 1 和 5 将会在回合 1 进行比拼。
不存在使他们在其他回合进行比拼的可能。
```

**提示：**

- `2 <= n <= 28`
- `1 <= firstPlayer < secondPlayer <= n`

## English Statement

There is a tournament where `n` players are participating. The players are standing in a single row and are numbered from `1` to `n` based on their **initial** standing position (player `1` is the first player in the row, player `2` is the second player in the row, etc.).

The tournament consists of multiple rounds (starting from round number `1`). In each round, the `ith` player from the front of the row competes against the `ith` player from the end of the row, and the winner advances to the next round. When the number of players is odd for the current round, the player in the middle automatically advances to the next round.

- For example, if the row consists of players `1, 2, 4, 6, 7`

  - Player `1` competes against player `7`.
  - Player `2` competes against player `6`.
  - Player `4` automatically advances to the next round.

After each round is over, the winners are lined back up in the row based on the **original ordering** assigned to them initially (ascending order).

The players numbered `firstPlayer` and `secondPlayer` are the best in the tournament. They can win against any other player before they compete against each other. If any two other players compete against each other, either of them might win, and thus you may **choose** the outcome of this round.

Given the integers `n`, `firstPlayer`, and `secondPlayer`, return *an integer array containing two values, the **earliest** possible round number and the **latest** possible round number in which these two players will compete against each other, respectively*.

**Example 1:**

```
Input: n = 11, firstPlayer = 2, secondPlayer = 4
Output: [3,4]
Explanation:
One possible scenario which leads to the earliest round number:
First round: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
Second round: 2, 3, 4, 5, 6, 11
Third round: 2, 3, 4
One possible scenario which leads to the latest round number:
First round: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
Second round: 1, 2, 3, 4, 5, 6
Third round: 1, 2, 4
Fourth round: 2, 4
```

**Example 2:**

```
Input: n = 5, firstPlayer = 1, secondPlayer = 5
Output: [1,1]
Explanation: The players numbered 1 and 5 compete in the first round.
There is no way to make them compete in any other round.
```

**Constraints:**

- `2 <= n <= 28`
- `1 <= firstPlayer < secondPlayer <= n`

## Hints

- Brute force using bitmasks and simulate the rounds.
- Calculate each state one time and save its solution.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def earliestAndLatest(self, n: int, firstPlayer: int, secondPlayer: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> earliestAndLatest(int n, int firstPlayer, int secondPlayer) {
        
    }
};
```
