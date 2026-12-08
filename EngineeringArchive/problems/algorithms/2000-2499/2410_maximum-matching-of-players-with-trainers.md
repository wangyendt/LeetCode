---
id: "2410"
slug: "maximum-matching-of-players-with-trainers"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","sorting"]
ac_rate: 73.75212224108658
likes: 47
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-matching-of-players-with-trainers/"
leetcode_com_url: "https://leetcode.com/problems/maximum-matching-of-players-with-trainers/"
---

# 2410. 运动员和训练师的最大匹配数 / Maximum Matching of Players With Trainers

## 中文题目

给你一个下标从 **0** 开始的整数数组 `players` ，其中 `players[i]` 表示第 `i` 名运动员的 **能力** 值，同时给你一个下标从 **0** 开始的整数数组 `trainers` ，其中 `trainers[j]` 表示第 `j` 名训练师的 **训练能力值** 。

如果第 `i` 名运动员的能力值 **小于等于** 第 `j` 名训练师的能力值，那么第 `i` 名运动员可以 **匹配** 第 `j` 名训练师。除此以外，每名运动员至多可以匹配一位训练师，每位训练师最多可以匹配一位运动员。

请你返回满足上述要求 `players` 和 `trainers` 的 **最大** 匹配数。

**示例 1：**

```
输入：players = [4,7,9], trainers = [8,2,5,8]
输出：2
解释：
得到两个匹配的一种方案是：
- players[0] 与 trainers[0] 匹配，因为 4 <= 8 。
- players[1] 与 trainers[3] 匹配，因为 7 <= 8 。
可以证明 2 是可以形成的最大匹配数。
```

**示例 2：**

```
输入：players = [1,1,1], trainers = [10]
输出：1
解释：
训练师可以匹配所有 3 个运动员
每个运动员至多只能匹配一个训练师，所以最大答案是 1 。
```

**提示：**

- `1 <= players.length, trainers.length <= 105`
- `1 <= players[i], trainers[j] <= 109`

## English Statement

You are given a **0-indexed** integer array `players`, where `players[i]` represents the **ability** of the `ith` player. You are also given a **0-indexed** integer array `trainers`, where `trainers[j]` represents the **training capacity** of the `jth` trainer.

The `ith` player can **match** with the `jth` trainer if the player's ability is **less than or equal to** the trainer's training capacity. Additionally, the `ith` player can be matched with at most one trainer, and the `jth` trainer can be matched with at most one player.

Return *the **maximum** number of matchings between* `players` *and* `trainers` *that satisfy these conditions.*

**Example 1:**

```
Input: players = [4,7,9], trainers = [8,2,5,8]
Output: 2
Explanation:
One of the ways we can form two matchings is as follows:
- players[0] can be matched with trainers[0] since 4 <= 8.
- players[1] can be matched with trainers[3] since 7 <= 8.
It can be proven that 2 is the maximum number of matchings that can be formed.
```

**Example 2:**

```
Input: players = [1,1,1], trainers = [10]
Output: 1
Explanation:
The trainer can be matched with any of the 3 players.
Each player can only be matched with one trainer, so the maximum answer is 1.
```

**Constraints:**

- `1 <= players.length, trainers.length <= 105`
- `1 <= players[i], trainers[j] <= 109`

**Note:** This question is the same as [445: Assign Cookies.](https://leetcode.com/problems/assign-cookies/description/)

## Hints

- Sort both the arrays.
- Construct the matching greedily.

## Similar Questions

- [安排工作以达到最大收益](https://leetcode.cn/problems/most-profit-assigning-work/) (Medium)
- [长按键入](https://leetcode.cn/problems/long-pressed-name/) (Easy)
- [区间列表的交集](https://leetcode.cn/problems/interval-list-intersections/) (Medium)
- [构造字典序最大的合并字符串](https://leetcode.cn/problems/largest-merge-of-two-strings/) (Medium)
- [你可以安排的最多任务数目](https://leetcode.cn/problems/maximum-number-of-tasks-you-can-assign/) (Hard)
- [咒语和药水的成功对数](https://leetcode.cn/problems/successful-pairs-of-spells-and-potions/) (Medium)
- [坐上公交的最晚时间](https://leetcode.cn/problems/the-latest-time-to-catch-a-bus/) (Medium)
- [最大化数组的伟大值](https://leetcode.cn/problems/maximize-greatness-of-an-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int matchPlayersAndTrainers(vector<int>& players, vector<int>& trainers) {
        
    }
};
```
