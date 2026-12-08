---
id: "621"
slug: "task-scheduler"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting","sorting","heap-priority-queue"]
ac_rate: 61.33753339710393
likes: 1380
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/task-scheduler/"
leetcode_com_url: "https://leetcode.com/problems/task-scheduler/"
---

# 621. 任务调度器 / Task Scheduler

## 中文题目

给你一个用字符数组 `tasks` 表示的 CPU 需要执行的任务列表，用字母 A 到 Z 表示，以及一个冷却时间 `n`。每个周期或时间间隔允许完成一项任务。任务可以按任何顺序完成，但有一个限制：两个 **相同种类** 的任务之间必须有长度为 `n` 的冷却时间。

返回完成所有任务所需要的 **最短时间间隔** 。

**示例 1：**

**输入：**tasks = \["A","A","A","B","B","B"\], n = 2

**输出：**8

**解释：**

在完成任务 A 之后，你必须等待两个间隔。对任务 B 来说也是一样。在第 3 个间隔，A 和 B 都不能完成，所以你需要待命。在第 4 个间隔，由于已经经过了 2 个间隔，你可以再次执行 A 任务。

**示例 2：**

**输入：**tasks = \["A","C","A","B","D","B"\], n = 1

**输出：**6

**解释：**一种可能的序列是：A -> B -> C -> D -> A -> B。

由于冷却间隔为 1，你可以在完成另一个任务后重复执行这个任务。

**示例 3：**

**输入：**tasks = \["A","A","A","B","B","B"\], n = 3

**输出：**10

**解释：**一种可能的序列为：A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B。

只有两种任务类型，A 和 B，需要被 3 个间隔分割。这导致重复执行这些任务的间隔当中有两次待命状态。

**提示：**

- `1 <= tasks.length <= 104`
- `tasks[i]` 是大写英文字母
- `0 <= n <= 100`

## English Statement

You are given an array of CPU `tasks`, each labeled with a letter from A to Z, and a number `n`. Each CPU interval can be idle or allow the completion of one task. Tasks can be completed in any order, but there's a constraint: there has to be a gap of **at least** `n` intervals between two tasks with the same label.

Return the **minimum** number of CPU intervals required to complete all tasks.

**Example 1:**

**Input:** tasks = \["A","A","A","B","B","B"\], n = 2

**Output:** 8

**Explanation:** A possible sequence is: A -> B -> idle -> A -> B -> idle -> A -> B.

After completing task A, you must wait two intervals before doing A again. The same applies to task B. In the 3<sup>rd</sup> interval, neither A nor B can be done, so you idle. By the 4<sup>th</sup> interval, you can do A again as 2 intervals have passed.

**Example 2:**

**Input:** tasks = \["A","C","A","B","D","B"\], n = 1

**Output:** 6

**Explanation:** A possible sequence is: A -> B -> C -> D -> A -> B.

With a cooling interval of 1, you can repeat a task after just one other task.

**Example 3:**

**Input:** tasks = \["A","A","A", "B","B","B"\], n = 3

**Output:** 10

**Explanation:** A possible sequence is: A -> B -> idle -> idle -> A -> B -> idle -> idle -> A -> B.

There are only two types of tasks, A and B, which need to be separated by 3 intervals. This leads to idling twice between repetitions of these tasks.

**Constraints:**

- `1 <= tasks.length <= 104`
- `tasks[i]` is an uppercase English letter.
- `0 <= n <= 100`

## Hints

- There are many different solutions for this problem, including a greedy algorithm.
- For every cycle, find the most frequent letter that can be placed in this cycle. After placing, decrease the frequency of that letter by one.
- Use Priority Queue.

## Similar Questions

- [K 距离间隔重排字符串](https://leetcode.cn/problems/rearrange-string-k-distance-apart/) (Hard)
- [重构字符串](https://leetcode.cn/problems/reorganize-string/) (Medium)
- [你可以工作的最大周数](https://leetcode.cn/problems/maximum-number-of-weeks-for-which-you-can-work/) (Medium)
- [完成所有工作的最短时间 II](https://leetcode.cn/problems/find-minimum-time-to-finish-all-jobs-ii/) (Medium)
- [任务调度器 II](https://leetcode.cn/problems/task-scheduler-ii/) (Medium)
- [生成赛程](https://leetcode.cn/problems/generate-schedule/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        
    }
};
```
