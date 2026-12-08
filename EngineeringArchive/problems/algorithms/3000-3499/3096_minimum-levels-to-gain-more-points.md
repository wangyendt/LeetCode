---
id: "3096"
slug: "minimum-levels-to-gain-more-points"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 54.14238662275146
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-levels-to-gain-more-points/"
leetcode_com_url: "https://leetcode.com/problems/minimum-levels-to-gain-more-points/"
---

# 3096. 得到更多分数的最少关卡数目 / Minimum Levels to Gain More Points

## 中文题目

给你一个长度为 `n` 的二进制数组 `possible` 。

Alice 和 Bob 正在玩一个有 `n` 个关卡的游戏，游戏中有一些关卡是 **困难** 模式，其他的关卡是 **简单** 模式。如果 `possible[i] == 0` ，那么第 `i` 个关卡是 **困难** 模式，两个玩家 **都不可能** 通过。一个玩家通过一个简单模式的关卡可以获得 `1` 分，遇到困难模式的关卡将失去 `1` 分。

游戏的一开始，Alice 将从第 `0` 级开始 **按顺序** 完成一些关卡，然后 Bob 会完成剩下的所有关卡。

假设两名玩家都采取最优策略，目的是 **最大化** 自己的得分，Alice 想知道自己 **最少** 需要完成多少个关卡，才能获得比 Bob 更多的分数。

请你返回 Alice 获得比 Bob 更多的分数所需要完成的 **最少** 关卡数目，如果 **无法** 达成，那么返回 `-1` 。

**注意**，每个玩家都至少需要完成 `1` 个关卡。

**示例 1：**

**输入：**possible = \[1,0,1,0\]

**输出：**1

**解释：**

我们来看一下 Alice 可以完成的关卡数目：

- 如果 Alice 只完成关卡 0 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 分，Bob 获得 -1 + 1 - 1 = -1 分。
- 如果 Alice 完成到关卡 1 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 - 1 = 0 分，Bob 获得 1 - 1 = 0 分。
- 如果 Alice 完成到关卡 2 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 - 1 + 1 = 1 分，Bob 获得 -1 分。

Alice 需要完成至少一个关卡获得更多的分数。

**示例 2：**

**输入：**possible = \[1,1,1,1,1\]

**输出：**3

**解释：**

我们来看一下 Alice 可以完成的关卡数目：

- 如果 Alice 只完成关卡 0 ，Bob 完成剩下的所有关卡，那么 Alice 获得 1 分，Bob 获得 4 分。
- 如果 Alice 完成到关卡 1 ，Bob 完成剩下的所有关卡，那么 Alice 获得 2 分，Bob 获得 3 分。
- 如果 Alice 完成到关卡 2 ，Bob 完成剩下的所有关卡，那么 Alice 获得 3 分，Bob 获得 2 分。
- 如果 Alice 完成到关卡 3 ，Bob 完成剩下的所有关卡，那么 Alice 获得 4 分，Bob 获得 1 分。

Alice 需要完成至少三个关卡获得更多的分数。

**示例 3：**

**输入：**possible = \[0,0\]

**输出：**-1

**解释：**

两名玩家只能各完成 1 个关卡，Alice 完成关卡 0 得到 -1 分，Bob 完成关卡 1 得到 -1 分。两名玩家得分相同，所以 Alice 无法得到更多分数。

**提示：**

- `2 <= n == possible.length <= 105`
- `possible[i]` 要么是 `0` 要么是 `1` 。

## English Statement

You are given a binary array `possible` of length `n`.

Alice and Bob are playing a game that consists of `n` levels. Some of the levels in the game are **impossible** to clear while others can **always** be cleared. In particular, if `possible[i] == 0`, then the `ith` level is **impossible** to clear for **both** the players. A player gains `1` point on clearing a level and loses `1` point if the player fails to clear it.

At the start of the game, Alice will play some levels in the **given order** starting from the `0th` level, after which Bob will play for the rest of the levels.

Alice wants to know the **minimum** number of levels she should play to gain more points than Bob, if both players play optimally to **maximize** their points.

Return *the **minimum** number of levels Alice should play to gain more points*. *If this is **not** possible, return* `-1`.

**Note** that each player must play at least `1` level.

**Example 1:**

**Input:** possible = \[1,0,1,0\]

**Output:** 1

**Explanation:**

Let's look at all the levels that Alice can play up to:

- If Alice plays only level 0 and Bob plays the rest of the levels, Alice has 1 point, while Bob has -1 + 1 - 1 = -1 point.
- If Alice plays till level 1 and Bob plays the rest of the levels, Alice has 1 - 1 = 0 points, while Bob has 1 - 1 = 0 points.
- If Alice plays till level 2 and Bob plays the rest of the levels, Alice has 1 - 1 + 1 = 1 point, while Bob has -1 point.

Alice must play a minimum of 1 level to gain more points.

**Example 2:**

**Input:** possible = \[1,1,1,1,1\]

**Output:** 3

**Explanation:**

Let's look at all the levels that Alice can play up to:

- If Alice plays only level 0 and Bob plays the rest of the levels, Alice has 1 point, while Bob has 4 points.
- If Alice plays till level 1 and Bob plays the rest of the levels, Alice has 2 points, while Bob has 3 points.
- If Alice plays till level 2 and Bob plays the rest of the levels, Alice has 3 points, while Bob has 2 points.
- If Alice plays till level 3 and Bob plays the rest of the levels, Alice has 4 points, while Bob has 1 point.

Alice must play a minimum of 3 levels to gain more points.

**Example 3:**

**Input:** possible = \[0,0\]

**Output:** -1

**Explanation:**

The only possible way is for both players to play 1 level each. Alice plays level 0 and loses 1 point. Bob plays level 1 and loses 1 point. As both players have equal points, Alice can't gain more points than Bob.

**Constraints:**

- `2 <= n == possible.length <= 105`
- `possible[i]` is either `0` or `1`.

## Hints

- Change all `0` in possible array into `-1`.
- We need to find the shortest non-empty prefix of the new possible array such that the sum of elements in it is strictly larger than the remaining part.

## Similar Questions

- [完成所有任务需要的最少轮数](https://leetcode.cn/problems/minimum-rounds-to-complete-all-tasks/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumLevels(self, possible: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumLevels(vector<int>& possible) {
        
    }
};
```
