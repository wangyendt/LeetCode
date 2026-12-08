---
id: "3975"
slug: "filter-occupied-intervals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 61.46416843731891
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/filter-occupied-intervals/"
leetcode_com_url: "https://leetcode.com/problems/filter-occupied-intervals/"
---

# 3975. 筛选忙碌区间 / Filter Occupied Intervals

## 中文题目

给你一个二维整数数组 `occupiedIntervals`，其中 `occupiedIntervals[i] = [starti, endi]` 表示你处于忙碌状态的一个时间区间。每个区间从 `starti` **开始**，到 `endi` **结束**，并且 **包含** 两个端点。这些区间可能会 **重叠**。

此外，另给你两个整数 `freeStart` 和 `freeEnd`，它们定义了一个你空闲的时间区间。该空闲区间从 `freeStart` 开始，到 `freeEnd` 结束，并且 **包含** 两个端点。

你的任务是先将所有重叠或相接的忙碌区间 **合并** ，然后从合并后的忙碌区间中 **移除** 空闲区间内的 **所有** 整数点。

如果第二个区间正好从第一个区间结束后的下一个位置开始，则称这两个区间相接。例如，`[1, 1]` 和 `[2, 2]` 相接，应合并为 `[1, 2]`。

返回按 **升序** 排列的 **剩余** 忙碌区间。返回的区间必须 **互不重叠** ，并且区间数量应尽可能 **最少** 。如果没有剩余的忙碌整数点，则返回 **空列表** 。

**示例 1：**

**输入：** occupiedIntervals = \[\[2,6\],\[4,8\],\[10,10\],\[10,12\],\[14,16\]\], freeStart = 7, freeEnd = 11

**输出：** \[\[2,6\],\[12,12\],\[14,16\]\]

**解释：**

- 合并后，忙碌区间为 `[2, 8]`、`[10, 12]` 和 `[14, 16]`。
- 排除空闲区间 `[7, 11]` 后，得到 `[2, 6]`、`[12, 12]` 和 `[14, 16]`。

**示例 2：**

**输入：** occupiedIntervals = \[\[1,5\],\[2,3\]\], freeStart = 3, freeEnd = 8

**输出：** \[\[1,2\]\]

**解释：**

- 合并后，忙碌区间为 `[1, 5]`。
- 排除空闲区间 `[3, 8]` 后，得到 `[1, 2]`。

**提示：**

- `1 <= occupiedIntervals.length <= 5 * 104`
- `occupiedIntervals[i].length == 2`
- `1 <= starti <= endi <= 109`
- `1 <= freeStart <= freeEnd <= 109`

## English Statement

You are given a 2D integer array `occupiedIntervals`, where `occupiedIntervals[i] = [starti, endi]` represents a time interval during which you are occupied. Each interval starts at `starti` and ends at `endi`, **inclusive**. These intervals may **overlap**.

You are also given two integers `freeStart` and `freeEnd`, which define a free time interval from `freeStart` to `freeEnd`, inclusive.

Your task is to merge **all** occupied intervals that overlap or touch, then remove **all** integer points in the free interval from the merged occupied intervals.

Two intervals touch if the second interval starts **immediately after** the first one ends. For example, `[1, 1]` and `[2, 2]` touch and should be merged into `[1, 2]`.

Return the **remaining** occupied intervals in **sorted** order. The returned intervals must be **non-overlapping** and must contain the **minimum** number of intervals possible. If there are no remaining occupied points, return an empty list.

**Example 1:**

**Input:** occupiedIntervals = \[\[2,6\],\[4,8\],\[10,10\],\[10,12\],\[14,16\]\], freeStart = 7, freeEnd = 11

**Output:** \[\[2,6\],\[12,12\],\[14,16\]\]

**Explanation:**

- After merging, the occupied intervals are `[2, 8]`, `[10, 12]`, and `[14, 16]`.
- Excluding the free interval `[7, 11]` results in `[2, 6]`, `[12, 12]`, and `[14, 16]`.

**Example 2:**

**Input:** occupiedIntervals = \[\[1,5\],\[2,3\]\], freeStart = 3, freeEnd = 8

**Output:** \[\[1,2\]\]

**Explanation:**

- After merging, the occupied interval is `[1, 5]`.
- Excluding the free interval `[3, 8]` results in `[1, 2]`.

**Constraints:**

- `1 <= occupiedIntervals.length <= 5 * 104`
- `occupiedIntervals[i].length == 2`
- `1 <= starti <= endi <= 109`
- `1 <= freeStart <= freeEnd <= 109`

## Hints

- Sort the occupied intervals by start time.
- While merging, two intervals should be combined if the next interval starts at most one point after the current interval ends.
- After merging, remove `[freeStart, freeEnd]` from each merged interval independently.
- An interval may disappear completely, shrink on one side, remain unchanged, or split into two intervals.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> filterOccupiedIntervals(vector<vector<int>>& occupiedIntervals, int freeStart, int freeEnd) {
        
    }
};
```
