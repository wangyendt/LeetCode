---
id: "3680"
slug: "generate-schedule"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math"]
ac_rate: 46.204188481675395
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/generate-schedule/"
leetcode_com_url: "https://leetcode.com/problems/generate-schedule/"
---

# 3680. 生成赛程 / Generate Schedule

## 中文题目

给你一个整数 `n`，表示 `n` 支队伍。你需要生成一个赛程，使得：

- 每支队伍与其他队伍 **正好比赛两次**：一次在主场，一次在客场。
- 每天 **只有一场** 比赛；赛程是一个 **连续的** 天数列表，`schedule[i]` 表示第 `i` 天的比赛。
- 没有队伍在 **连续** 两天内进行比赛。

返回一个 2D 整数数组 `schedule`，其中 `schedule[i][0]` 表示主队，`schedule[i][1]` 表示客队。如果有多个满足条件的赛程，返回 **其中任意一个** 。

如果没有满足条件的赛程，返回空数组。

**示例 1：**

**输入：** n = 3

**输出：** \[\]

**解释：**

因为每支队伍与其他队伍恰好比赛两次，总共需要进行 6 场比赛：`[0,1],[0,2],[1,2],[1,0],[2,0],[2,1]`。

所有赛程都至少有一支队伍在连续两天比赛，所以无法创建一个赛程。

**示例 2：**

**输入：** n = 5

**输出：** \[\[0,1\],\[2,3\],\[0,4\],\[1,2\],\[3,4\],\[0,2\],\[1,3\],\[2,4\],\[0,3\],\[1,4\],\[2,0\],\[3,1\],\[4,0\],\[2,1\],\[4,3\],\[1,0\],\[3,2\],\[4,1\],\[3,0\],\[4,2\]\]

**解释：**

因为每支队伍与其他队伍恰好比赛两次，总共需要进行 20 场比赛。

输出显示了满足条件的其中一个赛程。没有队伍在连续的两天内比赛。

**提示：**

- `2 <= n <= 50`

## English Statement

You are given an integer `n` representing `n` teams. You are asked to generate a schedule such that:

- Each team plays every other team **exactly twice**: once at home and once away.
- There is **exactly one** match per day; the schedule is a list of **consecutive** days and `schedule[i]` is the match on day `i`.
- No team plays on **consecutive** days.

Return a 2D integer array `schedule`, where `schedule[i][0]` represents the home team and `schedule[i][1]` represents the away team. If multiple schedules meet the conditions, return **any** one of them.

If no schedule exists that meets the conditions, return an empty array.

**Example 1:**

**Input:** n = 3

**Output:** \[\]

**Explanation:**

​​​​​​​Since each team plays every other team exactly twice, a total of 6 matches need to be played: `[0,1],[0,2],[1,2],[1,0],[2,0],[2,1]`.

It's not possible to create a schedule without at least one team playing consecutive days.

**Example 2:**

**Input:** n = 5

**Output:** \[\[0,1\],\[2,3\],\[0,4\],\[1,2\],\[3,4\],\[0,2\],\[1,3\],\[2,4\],\[0,3\],\[1,4\],\[2,0\],\[3,1\],\[4,0\],\[2,1\],\[4,3\],\[1,0\],\[3,2\],\[4,1\],\[3,0\],\[4,2\]\]

**Explanation:**

Since each team plays every other team exactly twice, a total of 20 matches need to be played.

The output shows one of the schedules that meet the conditions. No team plays on consecutive days.

**Constraints:**

- `2 <= n <= 50`​​​​​​​

## Hints

- The problem can be solved greedily or using randomization.
- Try pairing teams greedily while ensuring neither team played on the previous day.
- Keep track of how many games each team still has to play.
- Among teams that didn't play the previous day, match a pair whose combined remaining games is highest.
- If a greedy choice leads to a dead end, try a different match order.

## Similar Questions

- [任务调度器](https://leetcode.cn/problems/task-scheduler/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def generateSchedule(self, n: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> generateSchedule(int n) {
        
    }
};
```
