---
id: "2244"
slug: "minimum-rounds-to-complete-all-tasks"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting"]
ac_rate: 65.61486287230905
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-rounds-to-complete-all-tasks/"
leetcode_com_url: "https://leetcode.com/problems/minimum-rounds-to-complete-all-tasks/"
---

# 2244. 完成所有任务需要的最少轮数 / Minimum Rounds to Complete All Tasks

## 中文题目

给你一个下标从 **0** 开始的整数数组 `tasks` ，其中 `tasks[i]` 表示任务的难度级别。在每一轮中，你可以完成 2 个或者 3 个 **相同难度级别** 的任务。

返回完成所有任务需要的 **最少** 轮数，如果无法完成所有任务，返回 `-1` 。

**示例 1：**

```
输入：tasks = [2,2,3,3,2,4,4,4,4,4]
输出：4
解释：要想完成所有任务，一个可能的计划是：
- 第一轮，完成难度级别为 2 的 3 个任务。 
- 第二轮，完成难度级别为 3 的 2 个任务。 
- 第三轮，完成难度级别为 4 的 3 个任务。 
- 第四轮，完成难度级别为 4 的 2 个任务。 
可以证明，无法在少于 4 轮的情况下完成所有任务，所以答案为 4 。
```

**示例 2：**

```
输入：tasks = [2,3,3]
输出：-1
解释：难度级别为 2 的任务只有 1 个，但每一轮执行中，只能选择完成 2 个或者 3 个相同难度级别的任务。因此，无法完成所有任务，答案为 -1 。
```

**提示：**

- `1 <= tasks.length <= 105`
- `1 <= tasks[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `tasks`, where `tasks[i]` represents the difficulty level of a task. In each round, you can complete either 2 or 3 tasks of the **same difficulty level**.

Return *the **minimum** rounds required to complete all the tasks, or* `-1` *if it is not possible to complete all the tasks.*

**Example 1:**

```
Input: tasks = [2,2,3,3,2,4,4,4,4,4]
Output: 4
Explanation: To complete all the tasks, a possible plan is:
- In the first round, you complete 3 tasks of difficulty level 2. 
- In the second round, you complete 2 tasks of difficulty level 3. 
- In the third round, you complete 3 tasks of difficulty level 4. 
- In the fourth round, you complete 2 tasks of difficulty level 4.  
It can be shown that all the tasks cannot be completed in fewer than 4 rounds, so the answer is 4.
```

**Example 2:**

```
Input: tasks = [2,3,3]
Output: -1
Explanation: There is only 1 task of difficulty level 2, but in each round, you can only complete either 2 or 3 tasks of the same difficulty level. Hence, you cannot complete all the tasks, and the answer is -1.
```

**Constraints:**

- `1 <= tasks.length <= 105`
- `1 <= tasks[i] <= 109`

**Note:** This question is the same as [2870: Minimum Number of Operations to Make Array Empty.](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/description/)

## Hints

- Which data structure can you use to store the number of tasks of each difficulty level?
- For any particular difficulty level, what can be the optimal strategy to complete the tasks using minimum rounds?
- When can we not complete all tasks of a difficulty level?

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [差值数组不同的字符串](https://leetcode.cn/problems/odd-string-difference/) (Easy)
- [得到更多分数的最少关卡数目](https://leetcode.cn/problems/minimum-levels-to-gain-more-points/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumRounds(self, tasks: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumRounds(vector<int>& tasks) {
        
    }
};
```
