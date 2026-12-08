---
id: "1353"
slug: "maximum-number-of-events-that-can-be-attended"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 35.33559434807921
likes: 362
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-events-that-can-be-attended/"
---

# 1353. 最多可以参加的会议数目 / Maximum Number of Events That Can Be Attended

## 中文题目

给你一个数组 `events`，其中 `events[i] = [startDayi, endDayi]` ，表示会议 `i` 开始于 `startDayi` ，结束于 `endDayi` 。

你可以在满足 `startDayi <= d <= endDayi`<sub> </sub>中的任意一天 `d` 参加会议 `i` 。在任意一天 `d` 中只能参加一场会议。

请你返回你可以参加的 **最大** 会议数目。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/02/16/e1.png)

```
输入：events = [[1,2],[2,3],[3,4]]
输出：3
解释：你可以参加所有的三个会议。
安排会议的一种方案如上图。
第 1 天参加第一个会议。
第 2 天参加第二个会议。
第 3 天参加第三个会议。
```

**示例 2：**

```
输入：events= [[1,2],[2,3],[3,4],[1,2]]
输出：4
```

**提示：**​​​​​​

- `1 <= events.length <= 105`
- `events[i].length == 2`
- `1 <= startDayi <= endDayi <= 105`

## English Statement

You are given an array of `events` where `events[i] = [startDayi, endDayi]`. Every event `i` starts at `startDayi`<sub> </sub>and ends at `endDayi`.

You can attend an event `i` at any day `d` where `startDayi <= d <= endDayi`. You can only attend one event at any time `d`.

Return *the maximum number of events you can attend*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/02/05/e1.png)

```
Input: events = [[1,2],[2,3],[3,4]]
Output: 3
Explanation: You can attend all the three events.
One way to attend them all is as shown.
Attend the first event on day 1.
Attend the second event on day 2.
Attend the third event on day 3.
```

**Example 2:**

```
Input: events= [[1,2],[2,3],[3,4],[1,2]]
Output: 4
```

**Constraints:**

- `1 <= events.length <= 105`
- `events[i].length == 2`
- `1 <= startDayi <= endDayi <= 105`

## Hints

- Sort the events by the start time and in case of tie by the end time in ascending order.
- Loop over the sorted events. Attend as much as you can and keep the last day occupied. When you try to attend new event keep in mind the first day you can attend a new event in.

## Similar Questions

- [最多可以参加的会议数目 II](https://leetcode.cn/problems/maximum-number-of-events-that-can-be-attended-ii/) (Hard)
- [出租车的最大盈利](https://leetcode.cn/problems/maximum-earnings-from-taxi/) (Medium)
- [会议室 III](https://leetcode.cn/problems/meeting-rooms-iii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxEvents(vector<vector<int>>& events) {
        
    }
};
```
