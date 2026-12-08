---
id: "4068"
slug: "maximize-meeting-earnings-with-idle-gaps"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","sorting"]
ac_rate: 54.41067457375834
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-meeting-earnings-with-idle-gaps/"
leetcode_com_url: "https://leetcode.com/problems/maximize-meeting-earnings-with-idle-gaps/"
---

# 4068. 考虑空闲时间的会议最大收益 / Maximize Meeting Earnings with Idle Gaps

## 中文题目

给你一个二维整数数组 `meetings`，其中 `meetings[i] = [starti, endi, revenuei]` 表示一场会议从时间 `starti` 开始，在时间 `endi` 结束，并可获得 `revenuei` 的收益。

所有会议均采用 **左闭右开区间** `[start, end)` 表示，因此仅在端点处相接的会议 **不视为** 重叠。

你可以选择任意一个会议 **非空子集** ，所选会议两两不重叠。每选择一场会议，你都可以获得该会议对应的收益。

将所选会议按照 **开始时间递增** 的顺序排列。对于该顺序中每一对相邻会议，你还可以根据它们之间的空闲时间获得额外收益，每单位空闲时间获得 1 单位收益。空闲时间等于后一场会议的开始时间减去前一场会议的结束时间。

最早一场所选会议开始之前，以及最晚一场所选会议结束之后的空闲时间不会产生收益。如果只选择一场会议，则不会获得任何空闲时间收益。

返回可以获得的 **最大总收益** 。

数组的 **子集** 是从数组中选择若干元素得到的集合。

**示例 1：**

**输入：** meetings = \[\[2,5,4\],\[6,8,3\]\]

**输出：** 8

**解释：**

- 选择两场会议。它们互不重叠，会议收益为 `4 + 3 = 7`。
- 第一场会议在时间 5 结束，第二场会议在时间 6 开始，因此中间的空闲时间可额外获得 `6 - 5 = 1` 单位收益。
- 最大总收益为 `7 + 1 = 8`。

**示例 2：**

**输入：** meetings = \[\[3,5,4\],\[4,7,8\],\[8,10,3\]\]

**输出：** 12

**解释：**

- 选择下标为 1 和 2 的会议。它们互不重叠，会议收益为 `8 + 3 = 11`。
- 按时间顺序，这两场会议分别从时间 4 到 7、从时间 8 到 10。中间的空闲时间可额外获得 `8 - 7 = 1` 单位收益。
- 最大总收益为 `11 + 1 = 12`。

**示例 3：**

**输入：** meetings = \[\[1,2,2\],\[4,5,2\],\[7,9,3\]\]

**输出：** 11

**解释：**

- 选择全部三场会议。它们互不重叠，会议收益为 `2 + 2 + 3 = 7`。
- 从时间 2 到 4 的空闲时间可额外获得 `4 - 2 = 2` 单位收益。
- 从时间 5 到 7 的空闲时间可额外获得 `7 - 5 = 2` 单位收益。
- 最大总收益为 `7 + 2 + 2 = 11`。

### **提示**

- `1 <= meetings.length <= 105`
- `meetings[i] = [starti, endi, revenuei]`
- `0 <= starti < endi <= 109`
- `1 <= revenuei <= 109`

## English Statement

You are given a 2D integer array `meetings`, where `meetings[i] = [starti, endi, revenuei]` represents a meeting starting at time `starti`, ending at time `endi`, with revenue `revenuei`.

All meetings use **half-open intervals** `[start, end)`, so meetings that only touch at endpoints do **not** overlap.

You may select any **non-empty subset** of meetings such that no two selected meetings overlap. You earn the revenue of each selected meeting.

Arrange the selected meetings in **increasing order of their start times**. For each pair of adjacent meetings in this order, you also earn 1 unit of revenue per unit of idle time between them. This idle time equals the later meeting's start time minus the earlier meeting's end time.

No idle revenue is earned before the earliest selected meeting starts or after the latest selected meeting ends. If only one meeting is selected, no idle revenue is earned.

Return the **maximum total earnings** achievable.

**Example 1:**

**Input:** meetings = \[\[2,5,4\],\[6,8,3\]\]

**Output:** 8

**Explanation:**

- Select both meetings. They do not overlap and earn `4 + 3 = 7` units of meeting revenue.
- The first meeting ends at time 5, and the second starts at time 6. This idle gap earns `6 - 5 = 1` additional unit.
- The maximum total earnings are `7 + 1 = 8`.

**Example 2:**

**Input:** meetings = \[\[3,5,4\],\[4,7,8\],\[8,10,3\]\]

**Output:** 12

**Explanation:**

- Select the meetings at indices 1 and 2. They do not overlap and earn `8 + 3 = 11` units of meeting revenue.
- In chronological order, these meetings run from time 4 to 7 and from time 8 to 10. The idle gap earns `8 - 7 = 1` additional unit.
- The maximum total earnings are `11 + 1 = 12`.

**Example 3:**

**Input:** meetings = \[\[1,2,2\],\[4,5,2\],\[7,9,3\]\]

**Output:** 11

**Explanation:**

- Select all three meetings. They do not overlap and earn `2 + 2 + 3 = 7` units of meeting revenue.
- The idle gap from time 2 to 4 earns `4 - 2 = 2` additional units.
- The idle gap from time 5 to 7 earns `7 - 5 = 2` additional units.
- The maximum total earnings are `7 + 2 + 2 = 11`.

### **Constraints**

- `1 <= meetings.length <= 105`
- `meetings[i] = [starti, endi, revenuei]`
- `0 <= starti < endi <= 109`
- `1 <= revenuei <= 109`

## Hints

- **1a (Dynamic Programming and Binary Search)**: Let `dp[i]` be the maximum earnings of a schedule whose last meeting is `i`. Appending meeting `i` after meeting `j` gives `dp[j] - end[j] + start[i] + revenue[i]`.
- **1b (Dynamic Programming and Binary Search)**: Sort meetings by end time and maintain prefix maxima of `dp[j] - end[j]`. Binary search for the last meeting ending at or before `start[i]`. Also consider selecting meeting `i` alone.
- **2a (Sweep Line and Heap)**: Process meetings by increasing start time. Keep previously processed meetings in a min-heap ordered by end time.
- **2b (Sweep Line and Heap)**: Before processing a meeting, remove all heap entries ending at or before its start and update the maximum eligible value of `dp[j] - end[j]`. Use this value to extend a schedule, or start a new schedule with the current meeting.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxEarnings(self, meetings: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxEarnings(vector<vector<int>>& meetings) {
        
    }
};
```
