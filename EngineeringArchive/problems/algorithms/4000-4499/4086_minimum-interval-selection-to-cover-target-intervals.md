---
id: "4086"
slug: "minimum-interval-selection-to-cover-target-intervals"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 46.721311475409834
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-interval-selection-to-cover-target-intervals/"
leetcode_com_url: "https://leetcode.com/problems/minimum-interval-selection-to-cover-target-intervals/"
---

# 4086. 覆盖目标区间的最少区间 / Minimum Interval Selection to Cover Target Intervals

## 中文题目

给你两个二维整数数组 `availableIntervals` 和 `targetIntervals`，每个数组都表示一系列 **闭区间**。

从 `availableIntervals` 中选择一个 **子集**，使得 `targetIntervals` 中任何区间包含的 **每一个实数点** 都属于至少一个被选中的区间。

目标区间之外的点不需要被覆盖。选中的区间可以相互重叠，也可以延伸到目标区间之外。

返回你需要选择的 **最小** 区间数量。如果无法覆盖所有的目标区间，返回 `-1`。

数组的 **子集** 是指从该数组中选择的一些元素（可能不选择任何元素）组成的集合。

**示例 1：**

**输入：** availableIntervals = \[\[1,4\],\[1,7\],\[3,9\],\[5,10\],\[10,15\]\], targetIntervals = \[\[1,3\],\[2,5\],\[7,8\],\[10,13\],\[11,15\],\[12,13\]\]

**输出：** 3

**解释：**

目标区间覆盖了 `[1, 5]`、`[7, 8]` 和 `[10, 15]` 的范围。通过从 `availableIntervals` 中选择 `[1, 4]`、`[3, 9]` 和 `[10, 15]`，可以用三个区间完全覆盖所有的目标区间。

**示例 2：**

**输入：** availableIntervals = \[\[4,6\],\[1,4\],\[2,5\]\], targetIntervals = \[\[3,4\],\[2,5\],\[6,7\]\]

**输出：** -1

**解释：**

无法从 `availableIntervals` 中选择区间来覆盖 `targetIntervals` 中的所有区间。

**示例 3：**

**输入：** availableIntervals = \[\[1,2\],\[3,4\]\], targetIntervals = \[\[1,4\]\]

**输出：** -1

**解释：**

即使选择所有可用的区间，也会使介于 2 和 3 之间的每一个实数点处于未覆盖状态。例如，2.5 属于目标区间，但不属于任何可用的区间。

**提示：**

- `1 <= availableIntervals.length, targetIntervals.length <= 5 * 104`
- `availableIntervals[i].length == targetIntervals[j].length == 2`
- `1 <= availableIntervals[i][0] <= availableIntervals[i][1] <= 105`
- `1 <= targetIntervals[j][0] <= targetIntervals[j][1] <= 105`

## English Statement

You are given two 2D integer arrays, `availableIntervals` and `targetIntervals`, each representing a list of **closed intervals**.

Select a **subset** of intervals from `availableIntervals` so that **every real point** contained in any interval in `targetIntervals` belongs to at least one selected interval.

Points outside the target intervals do not need to be covered. Selected intervals may overlap or extend beyond the target intervals.

Return the **minimum** number of intervals you need to select. If it is impossible to cover all the target intervals, return -1.

**Example 1:**

**Input:** availableIntervals = \[\[1,4\],\[1,7\],\[3,9\],\[5,10\],\[10,15\]\], targetIntervals = \[\[1,3\],\[2,5\],\[7,8\],\[10,13\],\[11,15\],\[12,13\]\]

**Output:** 3

**Explanation:**

The target intervals cover the ranges `[1, 5]`, `[7, 8]`, and `[10, 15]`. By selecting `[1, 4]`, `[3, 9]`, and `[10, 15]` from `availableIntervals`, all target intervals can be fully covered with three intervals.

**Example 2:**

**Input:** availableIntervals = \[\[4,6\],\[1,4\],\[2,5\]\], targetIntervals = \[\[3,4\],\[2,5\],\[6,7\]\]

**Output:** -1

**Explanation:**

It is impossible to select intervals from `availableIntervals` to cover all the intervals in `targetIntervals`.

**Example 3:**

**Input:** availableIntervals = \[\[1,2\],\[3,4\]\], targetIntervals = \[\[1,4\]\]

**Output:** -1

**Explanation:**

Selecting both available intervals leaves every real point strictly between 2 and 3 uncovered. For example, 2.5 belongs to the target interval but to neither available interval.

**Constraints:**

- `1 <= availableIntervals.length, targetIntervals.length <= 5 * 104`
- `availableIntervals[i].length == targetIntervals[j].length == 2`
- `1 <= availableIntervals[i][0] <= availableIntervals[i][1] <= 105`
- `1 <= targetIntervals[j][0] <= targetIntervals[j][1] <= 105`

## Hints

- **1a (Sorting and Greedy)**: Sort both lists by left endpoint and merge overlapping target intervals. Intervals sharing an endpoint can be merged, but intervals separated by a positive gap cannot.
- **1b (Sorting and Greedy)**: At the start of an uncovered target interval, choose an available interval containing that point whose right endpoint is farthest.
- **1c (Sorting and Greedy)**: If coverage currently reaches `x` inside a target interval, the next selected interval must start at or before `x` and extend beyond it. Do not advance to `x + 1`, since every real point must be covered.
- **1d (Sorting and Greedy)**: Once a target interval is covered, move to the next target interval while retaining the coverage already obtained. Return -1 if a required point cannot be covered or coverage cannot be extended.
- **2a (Doubled-Coordinate Sweep)**: Map each interval `[l, r]` to the integer positions from `2 * l` through `2 * r`. These positions represent original integer coordinates and their midpoints, which suffice because all interval endpoints are integers.
- **2b (Doubled-Coordinate Sweep)**: Use a difference array to mark required positions. For each position, precompute the farthest right endpoint among available intervals starting at or before it.
- **2c (Doubled-Coordinate Sweep)**: Sweep from left to right. Whenever a required position is not covered, select the interval reaching farthest right that covers it. If none exists, return -1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSelection(self, availableIntervals: List[List[int]], targetIntervals: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSelection(vector<vector<int>>& availableIntervals, vector<vector<int>>& targetIntervals) {
        
    }
};
```
