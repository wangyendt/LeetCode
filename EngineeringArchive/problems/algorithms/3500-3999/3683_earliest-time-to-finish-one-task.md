---
id: "3683"
slug: "earliest-time-to-finish-one-task"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 87.55230125523012
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/earliest-time-to-finish-one-task/"
leetcode_com_url: "https://leetcode.com/problems/earliest-time-to-finish-one-task/"
---

# 3683. 完成一个任务的最早时间 / Earliest Time to Finish One Task

## 中文题目

给你一个二维整数数组 `tasks`，其中 `tasks[i] = [si, ti]`。

数组中的每个 `[si, ti]` 表示一个任务，该任务的开始时间为 `si`，完成该任务需要 `ti` 个时间单位。

返回至少完成一个任务的最早时间。

**示例 1：**

**输入：** tasks = \[\[1,6\],\[2,3\]\]

**输出：** 5

**解释：**

第一个任务从时间 `t = 1` 开始，并在 `1 + 6 = 7` 时完成。第二个任务在时间 `t = 2` 开始，并在 `2 + 3 = 5` 时完成。因此，最早完成的任务在时间 5。

**示例 2：**

**输入：** tasks = \[\[100,100\],\[100,100\],\[100,100\]\]

**输出：** 200

**解释：**

三个任务都在时间 `100 + 100 = 200` 时完成。

**提示：**

- `1 <= tasks.length <= 100`
- `tasks[i] = [si, ti]`
- `1 <= si, ti <= 100`

## English Statement

You are given a 2D integer array `tasks` where `tasks[i] = [si, ti]`.

Each `[si, ti]` in `tasks` represents a task with start time `si` that takes `ti` units of time to finish.

Return the earliest time at which at least one task is finished.

**Example 1:**

**Input:** tasks = \[\[1,6\],\[2,3\]\]

**Output:** 5

**Explanation:**

The first task starts at time `t = 1` and finishes at time `1 + 6 = 7`. The second task finishes at time `2 + 3 = 5`. You can finish one task at time 5.

**Example 2:**

**Input:** tasks = \[\[100,100\],\[100,100\],\[100,100\]\]

**Output:** 200

**Explanation:**

All three tasks finish at time `100 + 100 = 200`.

**Constraints:**

- `1 <= tasks.length <= 100`
- `tasks[i] = [si, ti]`
- `1 <= si, ti <= 100`

## Hints

- Compute `finish[i] = s[i] + t[i]` for each task and take the minimum.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def earliestTime(self, tasks: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int earliestTime(vector<vector<int>>& tasks) {
        
    }
};
```
