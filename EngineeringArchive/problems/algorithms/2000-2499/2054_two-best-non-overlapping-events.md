---
id: "2054"
slug: "two-best-non-overlapping-events"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","sorting","heap-priority-queue"]
ac_rate: 52.58576081331994
likes: 98
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/two-best-non-overlapping-events/"
leetcode_com_url: "https://leetcode.com/problems/two-best-non-overlapping-events/"
---

# 2054. 两个最好的不重叠活动 / Two Best Non-Overlapping Events

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `events` ，其中 `events[i] = [startTimei, endTimei, valuei]` 。第 `i` 个活动开始于 `startTimei` ，结束于 `endTimei` ，如果你参加这个活动，那么你可以得到价值 `valuei` 。你 **最多** 可以参加 **两个时间不重叠** 活动，使得它们的价值之和 **最大** 。

请你返回价值之和的 **最大值** 。

注意，活动的开始时间和结束时间是 **包括** 在活动时间内的，也就是说，你不能参加两个活动且它们之一的开始时间等于另一个活动的结束时间。更具体的，如果你参加一个活动，且结束时间为 `t` ，那么下一个活动必须在 `t + 1` 或之后的时间开始。

**示例 1:**

![](https://assets.leetcode.com/uploads/2026/01/03/untitled-diagramdrawio.png)

```
输入：events = [[1,3,2],[4,5,2],[2,4,3]]
输出：4
解释：选择绿色的活动 0 和 1 ，价值之和为 2 + 2 = 4 。
```

**示例 2：**

![Example 1 Diagram](https://assets.leetcode.com/uploads/2026/01/03/2054b.png)

```
输入：events = [[1,3,2],[4,5,2],[1,5,5]]
输出：5
解释：选择活动 2 ，价值和为 5 。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2026/01/03/2054c.png)

```
输入：events = [[1,5,3],[1,5,1],[6,6,5]]
输出：8
解释：选择活动 0 和 2 ，价值之和为 3 + 5 = 8 。
```

**提示：**

- `2 <= events.length <= 105`
- `events[i].length == 3`
- `1 <= startTimei <= endTimei <= 109`
- `1 <= valuei <= 106`

## English Statement

You are given a **0-indexed** 2D integer array of `events` where `events[i] = [startTimei, endTimei, valuei]`. The `ith` event starts at `startTimei`<sub> </sub>and ends at `endTimei`, and if you attend this event, you will receive a value of `valuei`. You can choose **at most** **two** **non-overlapping** events to attend such that the sum of their values is **maximized**.

Return *this **maximum** sum.*

Note that the start time and end time is **inclusive**: that is, you cannot attend two events where one of them starts and the other ends at the same time. More specifically, if you attend an event with end time `t`, the next event must start at or after `t + 1`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/01/03/untitled-diagramdrawio.png)

```
Input: events = [[1,3,2],[4,5,2],[2,4,3]]
Output: 4
Explanation: Choose the green events, 0 and 1 for a sum of 2 + 2 = 4.
```

**Example 2:**

![Example 1 Diagram](https://assets.leetcode.com/uploads/2026/01/03/2054b.png)

```
Input: events = [[1,3,2],[4,5,2],[1,5,5]]
Output: 5
Explanation: Choose event 2 for a sum of 5.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2026/01/03/2054c.png)

```
Input: events = [[1,5,3],[1,5,1],[6,6,5]]
Output: 8
Explanation: Choose events 0 and 2 for a sum of 3 + 5 = 8.
```

**Constraints:**

- `2 <= events.length <= 105`
- `events[i].length == 3`
- `1 <= startTimei <= endTimei <= 109`
- `1 <= valuei <= 106`

## Hints

- How can sorting the events on the basis of their start times help? How about end times?
- How can we quickly get the maximum score of an interval not intersecting with the interval we chose?

## Similar Questions

- [规划兼职工作](https://leetcode.cn/problems/maximum-profit-in-job-scheduling/) (Hard)
- [最多可以参加的会议数目 II](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended-ii/) (Hard)
- [两个线段获得的最多奖品](https://leetcode.cn/problems/maximize-win-from-two-segments/) (Medium)
- [不重叠区间的最大得分](https://leetcode.cn/problems/maximum-score-of-non-overlapping-intervals/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxTwoEvents(vector<vector<int>>& events) {
        
    }
};
```
