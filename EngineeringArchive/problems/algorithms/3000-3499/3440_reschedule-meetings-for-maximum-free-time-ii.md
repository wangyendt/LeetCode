---
id: "3440"
slug: "reschedule-meetings-for-maximum-free-time-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","enumeration"]
ac_rate: 60.89328697512704
likes: 30
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reschedule-meetings-for-maximum-free-time-ii/"
leetcode_com_url: "https://leetcode.com/problems/reschedule-meetings-for-maximum-free-time-ii/"
---

# 3440. 重新安排会议得到最多空余时间 II / Reschedule Meetings for Maximum Free Time II

## 中文题目

给你一个整数 `eventTime` 表示一个活动的总时长，这个活动开始于 `t = 0` ，结束于 `t = eventTime` 。

同时给你两个长度为 `n` 的整数数组 `startTime` 和 `endTime` 。它们表示这次活动中 `n` 个时间 **没有重叠** 的会议，其中第 `i` 个会议的时间为 `[startTime[i], endTime[i]]` 。

你可以重新安排 **至多** 一个会议，安排的规则是将会议时间平移，且保持原来的 **会议时长** ，你的目的是移动会议后 **最大化** **最长** 连续空余时间。

请你返回重新安排会议以后，可以得到的 **最大** 空余时间。

**注意**，会议 **不能** 安排到整个活动的时间以外，且会议之间需要保持互不重叠。

**注意：**重新安排会议以后，会议之间的顺序可以发生改变。

**示例 1：**

**输入：**eventTime = 5, startTime = \[1,3\], endTime = \[2,5\]

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/22/example0_rescheduled.png)

将 `[1, 2]` 的会议安排到 `[2, 3]` ，得到空余时间 `[0, 2]` 。

**示例 2：**

**输入：**eventTime = 10, startTime = \[0,7,9\], endTime = \[1,8,10\]

**输出：**7

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/22/rescheduled_example0.png)

将 `[0, 1]` 的会议安排到 `[8, 9]` ，得到空余时间 `[0, 7]` 。

**示例 3：**

**输入：**eventTime = 10, startTime = \[0,3,7,9\], endTime = \[1,4,8,10\]

**输出：**6

**解释：**

**![](https://assets.leetcode.com/uploads/2025/01/28/image3.png)**

将 `[3, 4]` 的会议安排到 `[8, 9]` ，得到空余时间 `[1, 7]` 。

**示例 4：**

**输入：**eventTime = 5, startTime = \[0,1,2,3,4\], endTime = \[1,2,3,4,5\]

**输出：**0

**解释：**

活动中的所有时间都被会议安排满了。

**提示：**

- `1 <= eventTime <= 109`
- `n == startTime.length == endTime.length`
- `2 <= n <= 105`
- `0 <= startTime[i] < endTime[i] <= eventTime`
- `endTime[i] <= startTime[i + 1]` 其中 `i` 在范围 `[0, n - 2]` 之间。

## English Statement

You are given an integer `eventTime` denoting the duration of an event. You are also given two integer arrays `startTime` and `endTime`, each of length `n`.

These represent the start and end times of `n` **non-overlapping** meetings that occur during the event between time `t = 0` and time `t = eventTime`, where the `ith` meeting occurs during the time `[startTime[i], endTime[i]].`

You can reschedule **at most** one meeting by moving its start time while maintaining the **same duration**, such that the meetings remain non-overlapping, to **maximize** the **longest** *continuous period of free time* during the event.

Return the **maximum** amount of free time possible after rearranging the meetings.

**Note** that the meetings can **not** be rescheduled to a time outside the event and they should remain non-overlapping.

**Note:** *In this version*, it is **valid** for the relative ordering of the meetings to change after rescheduling one meeting.

**Example 1:**

**Input:** eventTime = 5, startTime = \[1,3\], endTime = \[2,5\]

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/22/example0_rescheduled.png)

Reschedule the meeting at `[1, 2]` to `[2, 3]`, leaving no meetings during the time `[0, 2]`.

**Example 2:**

**Input:** eventTime = 10, startTime = \[0,7,9\], endTime = \[1,8,10\]

**Output:** 7

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/22/rescheduled_example0.png)

Reschedule the meeting at `[0, 1]` to `[8, 9]`, leaving no meetings during the time `[0, 7]`.

**Example 3:**

**Input:** eventTime = 10, startTime = \[0,3,7,9\], endTime = \[1,4,8,10\]

**Output:** 6

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/01/28/image3.png)**

Reschedule the meeting at `[3, 4]` to `[8, 9]`, leaving no meetings during the time `[1, 7]`.

**Example 4:**

**Input:** eventTime = 5, startTime = \[0,1,2,3,4\], endTime = \[1,2,3,4,5\]

**Output:** 0

**Explanation:**

There is no time during the event not occupied by meetings.

**Constraints:**

- `1 <= eventTime <= 109`
- `n == startTime.length == endTime.length`
- `2 <= n <= 105`
- `0 <= startTime[i] < endTime[i] <= eventTime`
- `endTime[i] <= startTime[i + 1]` where `i` lies in the range `[0, n - 2]`.

## Hints

- If we reschedule a meeting earlier or later, we need to find a gap of length at least `endTime[i] - startTime[i]`. Try maintaining the gaps in some sorted data structure.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxFreeTime(self, eventTime: int, startTime: List[int], endTime: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxFreeTime(int eventTime, vector<int>& startTime, vector<int>& endTime) {
        
    }
};
```
