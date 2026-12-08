---
id: "3767"
slug: "maximize-points-after-choosing-k-tasks"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 66.73098125689084
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-points-after-choosing-k-tasks/"
leetcode_com_url: "https://leetcode.com/problems/maximize-points-after-choosing-k-tasks/"
---

# 3767. 选择 K 个任务的最大总分数 / Maximize Points After Choosing K Tasks

## 中文题目

给你两个整数数组 `technique1` 和 `technique2`，长度均为 `n`，其中 `n` 代表需要完成的任务数量。

- 如果第 `i` 个任务使用技巧 1 完成，你将获得 `technique1[i]` 分。
- 如果使用技巧 2 完成，你将获得 `technique2[i]` 分。

此外给你一个整数 `k`，表示 **必须** 使用技巧 1 完成的 **最少** 任务数量。

你 **必须** 使用技巧 1 完成 **至少** `k` 个任务（不需要是前 `k` 个任务）。

剩余的任务可以使用 **任一** 技巧完成。

返回一个整数，表示你能获得的 **最大总分数**。

**示例 1：**

**输入：**technique1 = \[5,2,10\], technique2 = \[10,3,8\], k = 2

**输出：**22

**解释：**

我们必须使用 `technique1` 完成至少 `k = 2` 个任务。

选择 `technique1[1]` 和 `technique1[2]`（使用技巧 1 完成），以及 `technique2[0]`（使用技巧 2 完成），可以获得最大分数：`2 + 10 + 10 = 22`。

**示例 2：**

**输入：**technique1 = \[10,20,30\], technique2 = \[5,15,25\], k = 2

**输出：**60

**解释：**

我们必须使用 `technique1` 完成至少 `k = 2` 个任务。

选择所有任务都使用技巧 1 完成，可以获得最大分数：`10 + 20 + 30 = 60`。

**示例 3：**

**输入：**technique1 = \[1,2,3\], technique2 = \[4,5,6\], k = 0

**输出：**15

**解释：**

由于 `k = 0`，我们不需要选择任何使用 `technique1` 的任务。

选择所有任务都使用技巧 2 完成，可以获得最大分数：`4 + 5 + 6 = 15`。

**提示：**

- `1 <= n == technique1.length == technique2.length <= 105`
- `1 <= technique1[i], technique2[i] <= 105`
- `0 <= k <= n`

## English Statement

You are given two integer arrays, `technique1` and `technique2`, each of length `n`, where `n` represents the number of tasks to complete.

- If the `ith` task is completed using technique 1, you earn `technique1[i]` points.
- If it is completed using technique 2, you earn `technique2[i]` points.

You are also given an integer `k`, representing the **minimum** number of tasks that **must** be completed using technique 1.

You **must** complete **at least** `k` tasks using technique 1 (they do not need to be the first `k` tasks).

The remaining tasks may be completed using **either** technique.

Return an integer denoting the **maximum total points** you can earn.

**Example 1:**

**Input:** technique1 = \[5,2,10\], technique2 = \[10,3,8\], k = 2

**Output:** 22

**Explanation:**

We must complete at least `k = 2` tasks using `technique1`.

Choosing `technique1[1]` and `technique1[2]` (completed using technique 1), and `technique2[0]` (completed using technique 2), yields the maximum points: `2 + 10 + 10 = 22`.

**Example 2:**

**Input:** technique1 = \[10,20,30\], technique2 = \[5,15,25\], k = 2

**Output:** 60

**Explanation:**

We must complete at least `k = 2` tasks using `technique1`.

Choosing all tasks using technique 1 yields the maximum points: `10 + 20 + 30 = 60`.

**Example 3:**

**Input:** technique1 = \[1,2,3\], technique2 = \[4,5,6\], k = 0

**Output:** 15

**Explanation:**

Since `k = 0`, we are not required to choose any task using `technique1`.

Choosing all tasks using technique 2 yields the maximum points: `4 + 5 + 6 = 15`.

**Constraints:**

- `1 <= n == technique1.length == technique2.length <= 105`
- `1 <= technique1[i], technique2​​​​​​​[i] <= 10​​​​​​​5`
- `0 <= k <= n`

## Hints

- Initially complete all tasks using way 1; let the initial total be `sum(reward1)`.
- The delta when switching task `i` from way 1 to way 2 is `reward2[i] - reward1[i]`.
- Sort deltas descending and apply the largest `n - k`; after each switch update the maximum.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxPoints(self, technique1: List[int], technique2: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxPoints(vector<int>& technique1, vector<int>& technique2, int k) {
        
    }
};
```
