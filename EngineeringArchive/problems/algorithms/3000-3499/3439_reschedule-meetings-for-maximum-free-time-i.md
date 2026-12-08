---
id: "3439"
slug: "reschedule-meetings-for-maximum-free-time-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sliding-window"]
ac_rate: 60.14503477874796
likes: 106
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-i/"
leetcode_com_url: "https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-i/"
---

# 3439. 重新安排会议得到最多空余时间 I / Reschedule Meetings for Maximum Free Time I

## 中文题目

给你一个整数 `eventTime` 表示一个活动的总时长，这个活动开始于 `t = 0` ，结束于 `t = eventTime` 。

同时给你两个长度为 `n` 的整数数组 `startTime` 和 `endTime` 。它们表示这次活动中 `n` 个时间 **没有重叠** 的会议，其中第 `i` 个会议的时间为 `[startTime[i], endTime[i]]` 。

你可以重新安排 **至多** `k` 个会议，安排的规则是将会议时间平移，且保持原来的 **会议时长** ，你的目的是移动会议后 **最大化** 相邻两个会议之间的 **最长** 连续空余时间。

移动前后所有会议之间的 **相对** 顺序需要保持不变，而且会议时间也需要保持互不重叠。

请你返回重新安排会议以后，可以得到的 **最大** 空余时间。

**注意**，会议 **不能** 安排到整个活动的时间以外。

**示例 1：**

**输入：**eventTime = 5, k = 1, startTime = \[1,3\], endTime = \[2,5\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/21/example0_rescheduled.png)

将 `[1, 2]` 的会议安排到 `[2, 3]` ，得到空余时间 `[0, 2]` 。

**示例 2：**

**输入：**eventTime = 10, k = 1, startTime = \[0,2,9\], endTime = \[1,4,10\]

**输出：**6

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/21/example1_rescheduled.png)

将 `[2, 4]` 的会议安排到 `[1, 3]` ，得到空余时间 `[3, 9]` 。

**示例 3：**

**输入：**eventTime = 5, k = 2, startTime = \[0,1,2,3,4\], endTime = \[1,2,3,4,5\]

**输出：**0

**解释：**

活动中的所有时间都被会议安排满了。

**提示：**

- `1 <= eventTime <= 109`
- `n == startTime.length == endTime.length`
- `2 <= n <= 105`
- `1 <= k <= n`
- `0 <= startTime[i] < endTime[i] <= eventTime`
- `endTime[i] <= startTime[i + 1]` 其中 `i` 在范围 `[0, n - 2]` 之间。

## English Statement

You are given an integer `eventTime` denoting the duration of an event, where the event occurs from time `t = 0` to time `t = eventTime`.

You are also given two integer arrays `startTime` and `endTime`, each of length `n`. These represent the start and end time of `n` **non-overlapping** meetings, where the `ith` meeting occurs during the time `[startTime[i], endTime[i]]`.

You can reschedule **at most** `k` meetings by moving their start time while maintaining the **same duration**, to **maximize** the **longest** *continuous period of free time* during the event.

The **relative** order of all the meetings should stay the *same* and they should remain non-overlapping.

Return the **maximum** amount of free time possible after rearranging the meetings.

**Note** that the meetings can **not** be rescheduled to a time outside the event.

**Example 1:**

**Input:** eventTime = 5, k = 1, startTime = \[1,3\], endTime = \[2,5\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/21/example0_rescheduled.png)

Reschedule the meeting at `[1, 2]` to `[2, 3]`, leaving no meetings during the time `[0, 2]`.

**Example 2:**

**Input:** eventTime = 10, k = 1, startTime = \[0,2,9\], endTime = \[1,4,10\]

**Output:** 6

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/21/example1_rescheduled.png)

Reschedule the meeting at `[2, 4]` to `[1, 3]`, leaving no meetings during the time `[3, 9]`.

**Example 3:**

**Input:** eventTime = 5, k = 2, startTime = \[0,1,2,3,4\], endTime = \[1,2,3,4,5\]

**Output:** 0

**Explanation:**

There is no time during the event not occupied by meetings.

**Constraints:**

- `1 <= eventTime <= 109`
- `n == startTime.length == endTime.length`
- `2 <= n <= 105`
- `1 <= k <= n`
- `0 <= startTime[i] < endTime[i] <= eventTime`
- `endTime[i] <= startTime[i + 1]` where `i` lies in the range `[0, n - 2]`.

## Hints

- In a sequence of `K` meetings and `K + 1` gaps, you could move all meetings to the start of the sequence to get the max free time.
- Use a sliding window of `K + 1` size to store sum of gaps and take the maximum.

## Similar Questions

- [安排会议日程](https://leetcode.cn/problems/meeting-scheduler/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxFreeTime(self, eventTime: int, k: int, startTime: List[int], endTime: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFreeTime(int eventTime, int k, vector<int>& startTime, vector<int>& endTime) {
        
    }
};
```
