---
id: "2365"
slug: "task-scheduler-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","simulation"]
ac_rate: 50.158924887079685
likes: 26
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/task-scheduler-ii/"
leetcode_com_url: "https://leetcode.com/problems/task-scheduler-ii/"
---

# 2365. 任务调度器 II / Task Scheduler II

## 中文题目

给你一个下标从 **0** 开始的正整数数组 `tasks` ，表示需要 **按顺序** 完成的任务，其中 `tasks[i]` 表示第 `i` 件任务的 **类型** 。

同时给你一个正整数 `space` ，表示一个任务完成 **后** ，另一个 **相同** 类型任务完成前需要间隔的 **最少** 天数。

在所有任务完成前的每一天，你都必须进行以下两种操作中的一种：

- 完成 `tasks` 中的下一个任务
- 休息一天

请你返回完成所有任务所需的 **最少** 天数。

**示例 1：**

```
输入：tasks = [1,2,1,2,3,1], space = 3
输出：9
解释：
9 天完成所有任务的一种方法是：
第 1 天：完成任务 0 。
第 2 天：完成任务 1 。
第 3 天：休息。
第 4 天：休息。
第 5 天：完成任务 2 。
第 6 天：完成任务 3 。
第 7 天：休息。
第 8 天：完成任务 4 。
第 9 天：完成任务 5 。
可以证明无法少于 9 天完成所有任务。
```

**示例 2：**

```
输入：tasks = [5,8,8,5], space = 2
输出：6
解释：
6 天完成所有任务的一种方法是：
第 1 天：完成任务 0 。
第 2 天：完成任务 1 。
第 3 天：休息。
第 4 天：休息。
第 5 天：完成任务 2 。
第 6 天：完成任务 3 。
可以证明无法少于 6 天完成所有任务。
```

**提示：**

- `1 <= tasks.length <= 105`
- `1 <= tasks[i] <= 109`
- `1 <= space <= tasks.length`

## English Statement

You are given a **0-indexed** array of positive integers `tasks`, representing tasks that need to be completed **in order**, where `tasks[i]` represents the **type** of the `ith` task.

You are also given a positive integer `space`, which represents the **minimum** number of days that must pass **after** the completion of a task before another task of the **same** type can be performed.

Each day, until all tasks have been completed, you must either:

- Complete the next task from `tasks`, or
- Take a break.

Return *the **minimum** number of days needed to complete all tasks*.

**Example 1:**

```
Input: tasks = [1,2,1,2,3,1], space = 3
Output: 9
Explanation:
One way to complete all tasks in 9 days is as follows:
Day 1: Complete the 0th task.
Day 2: Complete the 1st task.
Day 3: Take a break.
Day 4: Take a break.
Day 5: Complete the 2nd task.
Day 6: Complete the 3rd task.
Day 7: Take a break.
Day 8: Complete the 4th task.
Day 9: Complete the 5th task.
It can be shown that the tasks cannot be completed in less than 9 days.
```

**Example 2:**

```
Input: tasks = [5,8,8,5], space = 2
Output: 6
Explanation:
One way to complete all tasks in 6 days is as follows:
Day 1: Complete the 0th task.
Day 2: Complete the 1st task.
Day 3: Take a break.
Day 4: Take a break.
Day 5: Complete the 2nd task.
Day 6: Complete the 3rd task.
It can be shown that the tasks cannot be completed in less than 6 days.
```

**Constraints:**

- `1 <= tasks.length <= 105`
- `1 <= tasks[i] <= 109`
- `1 <= space <= tasks.length`

## Hints

- Try taking breaks as late as possible, such that tasks are still spaced appropriately.
- Whenever considering whether to complete the next task, if it is not the first task of its type, check how many days ago the previous task was completed and add an appropriate number of breaks.

## Similar Questions

- [任务调度器](https://leetcode.cn/problems/task-scheduler/) (Medium)
- [到最近的人的最大距离](https://leetcode.cn/problems/maximize-distance-to-closest-person/) (Medium)
- [是否所有 1 都至少相隔 k 个元素](https://leetcode.cn/problems/check-if-all-1s-are-at-least-length-k-places-away/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def taskSchedulerII(self, tasks: List[int], space: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long taskSchedulerII(vector<int>& tasks, int space) {
        
    }
};
```
