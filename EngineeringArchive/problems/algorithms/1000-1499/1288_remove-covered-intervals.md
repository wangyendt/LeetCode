---
id: "1288"
slug: "remove-covered-intervals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 58.19981149858624
likes: 143
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-covered-intervals/"
leetcode_com_url: "https://leetcode.com/problems/remove-covered-intervals/"
---

# 1288. 删除被覆盖区间 / Remove Covered Intervals

## 中文题目

给你一个区间列表，请你删除列表中被其他区间所覆盖的区间。

只有当 `c <= a` 且 `b <= d` 时，我们才认为区间 `[a,b)` 被区间 `[c,d)` 覆盖。

在完成所有删除操作后，请你返回列表中剩余区间的数目。

**示例：**

```
输入：intervals = [[1,4],[3,6],[2,8]]
输出：2
解释：区间 [3,6] 被区间 [2,8] 覆盖，所以它被删除了。
```

**提示：**​​​​​​

- `1 <= intervals.length <= 1000`
- `0 <= intervals[i][0] < intervals[i][1] <= 10^5`
- 对于所有的 `i != j`：`intervals[i] != intervals[j]`

## English Statement

Given an array `intervals` where `intervals[i] = [li, ri]` represent the interval `[li, ri)`, remove all intervals that are covered by another interval in the list.

The interval `[a, b)` is covered by the interval `[c, d)` if and only if `c <= a` and `b <= d`.

Return *the number of remaining intervals*.

**Example 1:**

```
Input: intervals = [[1,4],[3,6],[2,8]]
Output: 2
Explanation: Interval [3,6] is covered by [2,8], therefore it is removed.
```

**Example 2:**

```
Input: intervals = [[1,4],[2,3]]
Output: 1
```

**Constraints:**

- `1 <= intervals.length <= 1000`
- `intervals[i].length == 2`
- `0 <= li < ri <= 105`
- All the given intervals are **unique**.

## Hints

- How to check if an interval is covered by another?
- Compare each interval to all others and check if it is covered by any interval.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def removeCoveredIntervals(self, intervals: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int removeCoveredIntervals(vector<vector<int>>& intervals) {
        
    }
};
```
