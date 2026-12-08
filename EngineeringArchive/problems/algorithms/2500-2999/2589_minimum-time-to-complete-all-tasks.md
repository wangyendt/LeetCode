---
id: "2589"
slug: "minimum-time-to-complete-all-tasks"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","binary-search","sorting"]
ac_rate: 58.980335032774946
likes: 96
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-complete-all-tasks/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-complete-all-tasks/"
---

# 2589. 完成所有任务的最少时间 / Minimum Time to Complete All Tasks

## 中文题目

你有一台电脑，它可以 **同时** 运行无数个任务。给你一个二维整数数组 `tasks` ，其中 `tasks[i] = [starti, endi, durationi]` 表示第 `i` 个任务需要在 **闭区间** 时间段 `[starti, endi]` 内运行 `durationi` 个整数时间点（但不需要连续）。

当电脑需要运行任务时，你可以打开电脑，如果空闲时，你可以将电脑关闭。

请你返回完成所有任务的情况下，电脑最少需要运行多少秒。

**示例 1：**

```
输入：tasks = [[2,3,1],[4,5,1],[1,5,2]]
输出：2
解释：
- 第一个任务在闭区间 [2, 2] 运行。
- 第二个任务在闭区间 [5, 5] 运行。
- 第三个任务在闭区间 [2, 2] 和 [5, 5] 运行。
电脑总共运行 2 个整数时间点。
```

**示例 2：**

```
输入：tasks = [[1,3,2],[2,5,3],[5,6,2]]
输出：4
解释：
- 第一个任务在闭区间 [2, 3] 运行
- 第二个任务在闭区间 [2, 3] 和 [5, 5] 运行。
- 第三个任务在闭区间 [5, 6] 运行。
电脑总共运行 4 个整数时间点。
```

**提示：**

- `1 <= tasks.length <= 2000`
- `tasks[i].length == 3`
- `1 <= starti, endi <= 2000`
- ` 1 <= durationi <= endi - starti + 1  `

## English Statement

There is a computer that can run an unlimited number of tasks **at the same time**. You are given a 2D integer array `tasks` where `tasks[i] = [starti, endi, durationi]` indicates that the `ith` task should run for a total of `durationi` seconds (not necessarily continuous) within the **inclusive** time range `[starti, endi]`.

You may turn on the computer only when it needs to run a task. You can also turn it off if it is idle.

Return *the minimum time during which the computer should be turned on to complete all tasks*.

**Example 1:**

```
Input: tasks = [[2,3,1],[4,5,1],[1,5,2]]
Output: 2
Explanation: 
- The first task can be run in the inclusive time range [2, 2].
- The second task can be run in the inclusive time range [5, 5].
- The third task can be run in the two inclusive time ranges [2, 2] and [5, 5].
The computer will be on for a total of 2 seconds.
```

**Example 2:**

```
Input: tasks = [[1,3,2],[2,5,3],[5,6,2]]
Output: 4
Explanation: 
- The first task can be run in the inclusive time range [2, 3].
- The second task can be run in the inclusive time ranges [2, 3] and [5, 5].
- The third task can be run in the two inclusive time range [5, 6].
The computer will be on for a total of 4 seconds.
```

**Constraints:**

- `1 <= tasks.length <= 2000`
- `tasks[i].length == 3`
- `1 <= starti, endi <= 2000`
- ` 1 <= durationi <= endi - starti + 1  `

## Hints

- Sort the tasks in ascending order of end time
- Since there are only up to 2000 time points to consider, you can check them one by one
- It is always beneficial to run the task as late as possible so that later tasks can run simultaneously.

## Similar Questions

- [单线程 CPU](https://leetcode.cn/problems/single-threaded-cpu/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMinimumTime(self, tasks: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMinimumTime(vector<vector<int>>& tasks) {
        
    }
};
```
