---
id: "2406"
slug: "divide-intervals-into-minimum-number-of-groups"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","prefix-sum","sorting","heap-priority-queue"]
ac_rate: 54.05491054708882
likes: 109
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/divide-intervals-into-minimum-number-of-groups/"
leetcode_com_url: "https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/"
---

# 2406. 将区间分为最少组数 / Divide Intervals Into Minimum Number of Groups

## 中文题目

给你一个二维整数数组 `intervals` ，其中 `intervals[i] = [lefti, righti]` 表示 **闭** 区间 `[lefti, righti]` 。

你需要将 `intervals` 划分为一个或者多个区间 **组** ，每个区间 **只** 属于一个组，且同一个组中任意两个区间 **不相交** 。

请你返回 **最少** 需要划分成多少个组。

如果两个区间覆盖的范围有重叠（即至少有一个公共数字），那么我们称这两个区间是 **相交** 的。比方说区间 `[1, 5]` 和 `[5, 8]` 相交。

**示例 1：**

```
输入：intervals = [[5,10],[6,8],[1,5],[2,3],[1,10]]
输出：3
解释：我们可以将区间划分为如下的区间组：
- 第 1 组：[1, 5] ，[6, 8] 。
- 第 2 组：[2, 3] ，[5, 10] 。
- 第 3 组：[1, 10] 。
可以证明无法将区间划分为少于 3 个组。
```

**示例 2：**

```
输入：intervals = [[1,3],[5,6],[8,10],[11,13]]
输出：1
解释：所有区间互不相交，所以我们可以把它们全部放在一个组内。
```

**提示：**

- `1 <= intervals.length <= 105`
- `intervals[i].length == 2`
- `1 <= lefti <= righti <= 106`

## English Statement

You are given a 2D integer array `intervals` where `intervals[i] = [lefti, righti]` represents the **inclusive** interval `[lefti, righti]`.

You have to divide the intervals into one or more **groups** such that each interval is in **exactly** one group, and no two intervals that are in the same group **intersect** each other.

Return *the **minimum** number of groups you need to make*.

Two intervals **intersect** if there is at least one common number between them. For example, the intervals `[1, 5]` and `[5, 8]` intersect.

**Example 1:**

```
Input: intervals = [[5,10],[6,8],[1,5],[2,3],[1,10]]
Output: 3
Explanation: We can divide the intervals into the following groups:
- Group 1: [1, 5], [6, 8].
- Group 2: [2, 3], [5, 10].
- Group 3: [1, 10].
It can be proven that it is not possible to divide the intervals into fewer than 3 groups.
```

**Example 2:**

```
Input: intervals = [[1,3],[5,6],[8,10],[11,13]]
Output: 1
Explanation: None of the intervals overlap, so we can put all of them in one group.
```

**Constraints:**

- `1 <= intervals.length <= 105`
- `intervals[i].length == 2`
- `1 <= lefti <= righti <= 106`

## Hints

- Can you find a different way to describe the question?
- The minimum number of groups we need is equivalent to the maximum number of intervals that overlap at some point. How can you find that?

## Similar Questions

- [合并区间](https://leetcode.cn/problems/merge-intervals/) (Medium)
- [数青蛙](https://leetcode.cn/problems/minimum-number-of-frogs-croaking/) (Medium)
- [每段建筑物的平均高度](https://leetcode.cn/problems/average-height-of-buildings-in-each-segment/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minGroups(vector<vector<int>>& intervals) {
        
    }
};
```
