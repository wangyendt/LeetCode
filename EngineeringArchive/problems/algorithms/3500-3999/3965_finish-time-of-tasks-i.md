---
id: "3965"
slug: "finish-time-of-tasks-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 64.8130393096836
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/finish-time-of-tasks-i/"
leetcode_com_url: "https://leetcode.com/problems/finish-time-of-tasks-i/"
---

# 3965. 任务完成时间 I / Finish Time of Tasks I

## 中文题目

给你一个整数 `n`，表示项目中的任务数量，编号从 0 到 `n - 1`。这些任务以任务 0 为根的 **树** 的形式连接。这由一个长度为 `n - 1` 的二维整数数组 `edges` 表示，其中 `edges[i] = [ui, vi]` 表示任务 `ui` 是任务 `vi` 的父节点。

同时给你一个长度为 `n` 的数组 `baseTime`，其中 `baseTime[i]` 表示完成任务 `i` 所需的时间。

每个任务的 **完成时间** 计算如下：

- 叶子任务：完成时间为 `baseTime[i]`。
- 非叶子任务：

  - 令 `earliest` 为其子节点中的 **最小** 完成时间，`latest` 为其子节点中的 **最大** 完成时间。
  - 令 `ownDuration` 为 `(latest - earliest) + baseTime[i]`。
  - 任务 `i` 的完成时间为 `latest + ownDuration`。

返回根任务 0 的完成时间。

**示例 1：**

**输入：** n = 3, edges = \[\[0,1\],\[1,2\]\], baseTime = \[9,5,3\]

**输出：** 17

**解释：**

0 9  1 5  2 3

- 任务 2 是叶子节点，因此其完成时间为 `baseTime[2] = 3`。
- 任务 1 有一个子任务 2：

  - `earliest = latest = 3`
  - `ownDuration = (latest - earliest) + baseTime[1] = 5`
  - 任务 1 的完成时间为 `3 + 5 = 8`
- 任务 0 有一个完成时间为 8 的子任务：

  - `earliest = latest = 8`
  - `ownDuration = (latest - earliest) + baseTime[0] = 9`
  - 任务 0 的完成时间为 `8 + 9 = 17`

**示例 2：**

**输入：** n = 3, edges = \[\[0,1\],\[0,2\]\], baseTime = \[4,7,6\]

**输出：** 12

**解释：**

0 4  1 7  2 6

- 任务 1 是叶子节点，因此其完成时间为 `baseTime[1] = 7`。
- 任务 2 是叶子节点，因此其完成时间为 `baseTime[2] = 6`。
- 任务 0 有两个子任务，完成时间分别为 7 和 6：

  - `earliest = 6`, `latest = 7`
  - `ownDuration = (latest - earliest) + baseTime[0] = (7 - 6) + 4 = 5`
  - 任务 0 的完成时间为 `latest + ownDuration = 7 + 5 = 12`

**示例 3：**

**输入：** n = 4, edges = \[\[0,1\],\[0,2\],\[2,3\]\], baseTime = \[5,8,2,1\]

**输出：** 18

**解释：**

- 任务 1 是叶子节点，因此其完成时间为 `baseTime[1] = 8`。
- 任务 3 是叶子节点，因此其完成时间为 `baseTime[3] = 1`。
- 任务 2 有一个子任务 3：

  - `earliest = latest = 1`
  - `ownDuration = (latest - earliest) + baseTime[2] = 0 + 2 = 2`
  - 任务 2 的完成时间为 `latest + ownDuration = 1 + 2 = 3`
- 任务 0 有两个子任务，完成时间分别为 8 和 3：

  - `earliest = 3`, `latest = 8`
  - `ownDuration = (latest - earliest) + baseTime[0] = (8 - 3) + 5 = 10`
  - 任务 0 的完成时间为 `latest + ownDuration = 8 + 10 = 18`

**提示：**

- `1 <= n <= 105`
- `edges.length = n - 1`
- `edges[i] == [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- 输入保证 `edges` 表示一棵有效的树。
- `baseTime.length == n`
- `1 <= baseTime[i] <= 105`
- 每个任务的完成时间保证小于 `253`。

## English Statement

You are given an integer `n` representing the number of tasks in a project, numbered from 0 to `n - 1`. These tasks are connected as a **tree** rooted at task 0. This is represented by a 2D integer array `edges` of length `n - 1`, where `edges[i] = [ui, vi]` indicates that task `ui` is the parent of task `vi`.

You are also given an array `baseTime` of length `n`, where `baseTime[i]` represents the time to complete task `i`.

The **finish time** of each task is calculated as follows:

- Leaf task: The finish time is `baseTime[i]`.
- Non-leaf task:

  - Let `earliest` be the **minimum** finish time among its children, and `latest` be the **maximum** finish time among its children.
  - Let `ownDuration` be `(latest - earliest) + baseTime[i]`.
  - The finish time of task `i` is `latest + ownDuration`.

Return the finish time of the root task 0.

**Example 1:**

**Input:** n = 3, edges = \[\[0,1\],\[1,2\]\], baseTime = \[9,5,3\]

**Output:** 17

**Explanation:**

0 9  1 5  2 3

- Task 2 is a leaf, so its finish time is `baseTime[2] = 3`.
- Task 1 has one child task 2:

  - `earliest = latest = 3`
  - `ownDuration = (latest - earliest) + baseTime[1] = 5`
  - Finish time of task 1 is `3 + 5 = 8`
- Task 0 has one child with finish time 8:

  - `earliest = latest = 8`
  - `ownDuration = (latest - earliest) + baseTime[0] = 9`
  - Finish time of task 0 is `8 + 9 = 17`

**Example 2:**

**Input:** n = 3, edges = \[\[0,1\],\[0,2\]\], baseTime = \[4,7,6\]

**Output:** 12

**Explanation:**

0 4  1 7  2 6

- Task 1 is a leaf, so its finish time is `baseTime[1] = 7`.
- Task 2 is a leaf, so its finish time is `baseTime[2] = 6`.
- Task 0 has two children with finish times 7 and 6:

  - `earliest = 6`, `latest = 7`
  - `ownDuration = (latest - earliest) + baseTime[0] = (7 - 6) + 4 = 5`
  - Finish time of task 0 is `latest + ownDuration = 7 + 5 = 12`

**Example 3:**

**Input:** n = 4, edges = \[\[0,1\],\[0,2\],\[2,3\]\], baseTime = \[5,8,2,1\]

**Output:** 18

**Explanation:**

- Task 1 is a leaf, so its finish time is `baseTime[1] = 8`.
- Task 3 is a leaf, so its finish time is `baseTime[3] = 1`.
- Task 2 has one child task 3:

  - `earliest = latest = 1`
  - `ownDuration = (latest - earliest) + baseTime[2] = 0 + 2 = 2`
  - Finish time of task 2 is `latest + ownDuration = 1 + 2 = 3`
- Task 0 has two children with finish times 8 and 3:

  - `earliest = 3`, `latest = 8`
  - `ownDuration = (latest - earliest) + baseTime[0] = (8 - 3) + 5 = 10`
  - Finish time of task 0 is `latest + ownDuration = 8 + 10 = 18`

**Constraints:**

- `1 <= n <= 105`
- `edges.length = n - 1`
- `edges[i] == [ui, vi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- The input is generated such that `edges` represents a valid tree.
- `baseTime.length == n`
- `1 <= baseTime[i] <= 105`​​​​​​​
- The finish time of every task is guaranteed to be less than `253`.

## Hints

- Build the children list from `edges`, since the tree is rooted and each edge already points from parent to child.
- Compute finish times using a postorder DFS, so all children of a task are processed before the task itself.
- For each non-leaf task, keep only the minimum and maximum finish times among its children.

## Similar Questions

- [任务完成时间 II](https://leetcode.cn/problems/finish-time-of-tasks-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def finishTime(self, n: int, edges: List[List[int]], baseTime: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long finishTime(int n, vector<vector<int>>& edges, vector<int>& baseTime) {
        
    }
};
```
