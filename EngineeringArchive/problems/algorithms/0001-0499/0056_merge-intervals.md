---
id: "56"
slug: "merge-intervals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting","quicksort"]
ac_rate: 54.471867903934964
likes: 2907
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/merge-intervals/"
leetcode_com_url: "https://leetcode.com/problems/merge-intervals/"
---

# 56. 合并区间 / Merge Intervals

## 中文题目

以数组 `intervals` 表示若干个区间的集合，其中单个区间为 `intervals[i] = [starti, endi]` 。请你合并所有重叠的区间，并返回 *一个不重叠的区间数组，该数组需恰好覆盖输入中的所有区间* 。

**示例 1：**

```
输入：intervals = [[1,3],[2,6],[8,10],[15,18]]
输出：[[1,6],[8,10],[15,18]]
解释：区间 [1,3] 和 [2,6] 重叠, 将它们合并为 [1,6].
```

**示例 2：**

```
输入：intervals = [[1,4],[4,5]]
输出：[[1,5]]
解释：区间 [1,4] 和 [4,5] 可被视为重叠区间。
```

**示例 3：**

```
输入：intervals = [[4,7],[1,4]]
输出：[[1,7]]
解释：区间 [1,4] 和 [4,7] 可被视为重叠区间。
```

**提示：**

- `1 <= intervals.length <= 104`
- `intervals[i].length == 2`
- `0 <= starti <= endi <= 104`

## English Statement

Given an array of `intervals` where `intervals[i] = [starti, endi]`, merge all overlapping intervals, and return *an array of the non-overlapping intervals that cover all the intervals in the input*.

**Example 1:**

```
Input: intervals = [[1,3],[2,6],[8,10],[15,18]]
Output: [[1,6],[8,10],[15,18]]
Explanation: Since intervals [1,3] and [2,6] overlap, merge them into [1,6].
```

**Example 2:**

```
Input: intervals = [[1,4],[4,5]]
Output: [[1,5]]
Explanation: Intervals [1,4] and [4,5] are considered overlapping.
```

**Example 3:**

```
Input: intervals = [[4,7],[1,4]]
Output: [[1,7]]
Explanation: Intervals [1,4] and [4,7] are considered overlapping.
```

**Constraints:**

- `1 <= intervals.length <= 104`
- `intervals[i].length == 2`
- `0 <= starti <= endi <= 104`

## Hints

_No hints available._

## Similar Questions

- [插入区间](https://leetcode.cn/problems/insert-interval/) (Medium)
- [会议室](https://leetcode.cn/problems/meeting-rooms/) (Easy)
- [会议室 II](https://leetcode.cn/problems/meeting-rooms-ii/) (Medium)
- [提莫攻击](https://leetcode.cn/problems/teemo-attacking/) (Easy)
- [给字符串添加加粗标签](https://leetcode.cn/problems/add-bold-tag-in-string/) (Medium)
- [Range 模块](https://leetcode.cn/problems/range-module/) (Hard)
- [员工空闲时间](https://leetcode.cn/problems/employee-free-time/) (Hard)
- [划分字母区间](https://leetcode.cn/problems/partition-labels/) (Medium)
- [区间列表的交集](https://leetcode.cn/problems/interval-list-intersections/) (Medium)
- [每天绘制新区域的数量](https://leetcode.cn/problems/amount-of-new-area-painted-each-day/) (Hard)
- [由单个字符重复的最长子字符串](https://leetcode.cn/problems/longest-substring-of-one-repeating-character/) (Hard)
- [统计区间中的整数数目](https://leetcode.cn/problems/count-integers-in-intervals/) (Hard)
- [将区间分为最少组数](https://leetcode.cn/problems/divide-intervals-into-minimum-number-of-groups/) (Medium)
- [判断两个事件是否存在冲突](https://leetcode.cn/problems/determine-if-two-events-have-conflict/) (Easy)
- [统计将重叠区间合并成组的方案数](https://leetcode.cn/problems/count-ways-to-group-overlapping-ranges/) (Medium)
- [与车相交的点](https://leetcode.cn/problems/points-that-intersect-with-cars/) (Easy)
- [无需开会的工作日](https://leetcode.cn/problems/count-days-without-meetings/) (Medium)
- [通过插入区间最小化连通组](https://leetcode.cn/problems/minimize-connected-groups-by-inserting-interval/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> merge(vector<vector<int>>& intervals) {
        
    }
};
```
