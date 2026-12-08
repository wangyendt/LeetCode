---
id: "2491"
slug: "divide-players-into-teams-of-equal-skill"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","sorting"]
ac_rate: 56.25743162901308
likes: 22
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/divide-players-into-teams-of-equal-skill/"
leetcode_com_url: "https://leetcode.com/problems/divide-players-into-teams-of-equal-skill/"
---

# 2491. 划分技能点相等的团队 / Divide Players Into Teams of Equal Skill

## 中文题目

给你一个正整数数组 `skill` ，数组长度为 **偶数** `n` ，其中 `skill[i]` 表示第 `i` 个玩家的技能点。将所有玩家分成 `n / 2` 个 `2` 人团队，使每一个团队的技能点之和 **相等** 。

团队的 **化学反应** 等于团队中玩家的技能点 **乘积** 。

返回所有团队的 **化学反应** 之和，如果无法使每个团队的技能点之和相等，则返回 `-1` 。

**示例 1：**

```
输入：skill = [3,2,5,1,3,4]
输出：22
解释：
将玩家分成 3 个团队 (1, 5), (2, 4), (3, 3) ，每个团队的技能点之和都是 6 。
所有团队的化学反应之和是 1 * 5 + 2 * 4 + 3 * 3 = 5 + 8 + 9 = 22 。
```

**示例 2：**

```
输入：skill = [3,4]
输出：12
解释：
两个玩家形成一个团队，技能点之和是 7 。
团队的化学反应是 3 * 4 = 12 。
```

**示例 3：**

```
输入：skill = [1,1,2,3]
输出：-1
解释：
无法将玩家分成每个团队技能点都相等的若干个 2 人团队。
```

**提示：**

- `2 <= skill.length <= 105`
- `skill.length` 是偶数
- `1 <= skill[i] <= 1000`

## English Statement

You are given a positive integer array `skill` of **even** length `n` where `skill[i]` denotes the skill of the `ith` player. Divide the players into `n / 2` teams of size `2` such that the total skill of each team is **equal**.

The **chemistry** of a team is equal to the **product** of the skills of the players on that team.

Return *the sum of the **chemistry** of all the teams, or return* `-1` *if there is no way to divide the players into teams such that the total skill of each team is equal.*

**Example 1:**

```
Input: skill = [3,2,5,1,3,4]
Output: 22
Explanation: 
Divide the players into the following teams: (1, 5), (2, 4), (3, 3), where each team has a total skill of 6.
The sum of the chemistry of all the teams is: 1 * 5 + 2 * 4 + 3 * 3 = 5 + 8 + 9 = 22.
```

**Example 2:**

```
Input: skill = [3,4]
Output: 12
Explanation: 
The two players form a team with a total skill of 7.
The chemistry of the team is 3 * 4 = 12.
```

**Example 3:**

```
Input: skill = [1,1,2,3]
Output: -1
Explanation: 
There is no way to divide the players into teams such that the total skill of each team is equal.
```

**Constraints:**

- `2 <= skill.length <= 105`
- `skill.length` is even.
- `1 <= skill[i] <= 1000`

## Hints

- Try sorting the skill array.
- It is always optimal to pair the weakest available player with the strongest available player.

## Similar Questions

- [最小操作次数使数组元素相等](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements/) (Medium)
- [K 和数对的最大数目](https://leetcode.cn/problems/max-number-of-k-sum-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long dividePlayers(vector<int>& skill) {
        
    }
};
```
