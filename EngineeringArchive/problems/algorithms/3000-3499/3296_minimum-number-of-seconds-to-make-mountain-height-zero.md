---
id: "3296"
slug: "minimum-number-of-seconds-to-make-mountain-height-zero"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","binary-search","heap-priority-queue"]
ac_rate: 51.55119503617588
likes: 71
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-seconds-to-make-mountain-height-zero/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-seconds-to-make-mountain-height-zero/"
---

# 3296. 移山所需的最少秒数 / Minimum Number of Seconds to Make Mountain Height Zero

## 中文题目

给你一个整数 `mountainHeight` 表示山的高度。

同时给你一个整数数组 `workerTimes`，表示工人们的工作时间（单位：**秒**）。

工人们需要 **同时** 进行工作以 **降低** 山的高度。对于工人 `i` :

- 山的高度降低 1，需要 `workerTimes[i]` 秒。
- 山的高度降低 2，需要 `workerTimes[i] * 2` 秒。
- ...
- 山的高度降低 `x`，需要 `workerTimes[i] * x` 秒。

工人 `i` 所花费的总时间是所有 `x` 单位所需时间的总和。由于所有工人同时操作，所需的总时间是任何工人花费的 **最大** 时间。

返回一个整数，表示工人们使山的高度降低到 0 所需的 **最少** 秒数。

**示例 1：**

**输入：** mountainHeight = 4, workerTimes = \[2,1,1\]

**输出：** 3

**解释：**

将山的高度降低到 0 的一种方式是：

- 工人 0 将高度降低 1，花费 `workerTimes[0] = 2` 秒。
- 工人 1 将高度降低 2，花费 `workerTimes[1] + workerTimes[1] * 2 = 3` 秒。
- 工人 2 将高度降低 1，花费 `workerTimes[2] = 1` 秒。

因为工人同时工作，所需的最少时间为 `max(2, 3, 1) = 3` 秒。

**示例 2：**

**输入：** mountainHeight = 10, workerTimes = \[3,2,2,4\]

**输出：** 12

**解释：**

- 工人 0 将高度降低 2，花费 `workerTimes[0] + workerTimes[0] * 2 = 9` 秒。
- 工人 1 将高度降低 3，花费 `workerTimes[1] + workerTimes[1] * 2 + workerTimes[1] * 3 = 12` 秒。
- 工人 2 将高度降低 3，花费 `workerTimes[2] + workerTimes[2] * 2 + workerTimes[2] * 3 = 12` 秒。
- 工人 3 将高度降低 2，花费 `workerTimes[3] + workerTimes[3] * 2 = 12` 秒。

所需的最少时间为 `max(9, 12, 12, 12) = 12` 秒。

**示例 3：**

**输入：** mountainHeight = 5, workerTimes = \[1\]

**输出：** 15

**解释：**

这个示例中只有一个工人，所以答案是 `workerTimes[0] + workerTimes[0] * 2 + workerTimes[0] * 3 + workerTimes[0] * 4 + workerTimes[0] * 5 = 15` 秒。

**提示：**

- `1 <= mountainHeight <= 105`
- `1 <= workerTimes.length <= 104`
- `1 <= workerTimes[i] <= 106`

## English Statement

You are given an integer `mountainHeight` denoting the height of a mountain.

You are also given an integer array `workerTimes` representing the work time of workers in **seconds**.

Each worker may reduce the mountain's height by any **non-negative integer** amount. If worker `i` reduces the height by `x`, then:

- reducing the first unit of height takes `workerTimes[i]` seconds,
- reducing the second unit takes `workerTimes[i] * 2` seconds,
- ...
- reducing the `x`-th unit takes `workerTimes[i] * x` seconds.

The total time spent by worker `i` is the sum of the times required for all `x` units they reduce. As all workers operate simultaneously, the total time required is the **maximum** time spent by any worker.

Return an integer representing the **minimum** number of seconds required for the workers to make the height of the mountain 0.

**Example 1:**

**Input:** mountainHeight = 4, workerTimes = \[2,1,1\]

**Output:** 3

**Explanation:**

One way the height of the mountain can be reduced to 0 is:

- Worker 0 reduces the height by 1, taking `workerTimes[0] = 2` seconds.
- Worker 1 reduces the height by 2, taking `workerTimes[1] + workerTimes[1] * 2 = 3` seconds.
- Worker 2 reduces the height by 1, taking `workerTimes[2] = 1` second.

Since they work simultaneously, the minimum time needed is `max(2, 3, 1) = 3` seconds.

**Example 2:**

**Input:** mountainHeight = 10, workerTimes = \[3,2,2,4\]

**Output:** 12

**Explanation:**

- Worker 0 reduces the height by 2, taking `workerTimes[0] + workerTimes[0] * 2 = 9` seconds.
- Worker 1 reduces the height by 3, taking `workerTimes[1] + workerTimes[1] * 2 + workerTimes[1] * 3 = 12` seconds.
- Worker 2 reduces the height by 3, taking `workerTimes[2] + workerTimes[2] * 2 + workerTimes[2] * 3 = 12` seconds.
- Worker 3 reduces the height by 2, taking `workerTimes[3] + workerTimes[3] * 2 = 12` seconds.

The number of seconds needed is `max(9, 12, 12, 12) = 12` seconds.

**Example 3:**

**Input:** mountainHeight = 5, workerTimes = \[1\]

**Output:** 15

**Explanation:**

There is only one worker in this example, so the answer is `workerTimes[0] + workerTimes[0] * 2 + workerTimes[0] * 3 + workerTimes[0] * 4 + workerTimes[0] * 5 = 15`.

**Constraints:**

- `1 <= mountainHeight <= 105`
- `1 <= workerTimes.length <= 104`
- `1 <= workerTimes[i] <= 106`

## Hints

- Can we use binary search to solve this problem?
- Do a binary search on the number of seconds to check if it's enough to reduce the mountain height to 0 or less with all workers working simultaneously.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minNumberOfSeconds(self, mountainHeight: int, workerTimes: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minNumberOfSeconds(int mountainHeight, vector<int>& workerTimes) {
        
    }
};
```
