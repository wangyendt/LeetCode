---
id: "436"
slug: "find-right-interval"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","sorting"]
ac_rate: 58.27883937661524
likes: 297
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-right-interval/"
leetcode_com_url: "https://leetcode.com/problems/find-right-interval/"
---

# 436. 寻找右区间 / Find Right Interval

## 中文题目

给你一个区间数组 `intervals` ，其中 `intervals[i] = [starti, endi]` ，且每个 `starti` 都 **不同** 。

区间 `i` 的 **右侧区间** 是满足 `startj >= endi`，且 `startj` **最小** 的区间 `j`。注意 `i` 可能等于 `j` 。

返回一个由每个区间 `i` 对应的 **右侧区间** 下标组成的数组。如果某个区间 `i` 不存在对应的 **右侧区间** ，则下标 `i` 处的值设为 `-1` 。

**示例 1：**

```
输入：intervals = [[1,2]]
输出：[-1]
解释：集合中只有一个区间，所以输出-1。
```

**示例 2：**

```
输入：intervals = [[3,4],[2,3],[1,2]]
输出：[-1,0,1]
解释：对于 [3,4] ，没有满足条件的“右侧”区间。
对于 [2,3] ，区间[3,4]具有最小的“右”起点;
对于 [1,2] ，区间[2,3]具有最小的“右”起点。
```

**示例 3：**

```
输入：intervals = [[1,4],[2,3],[3,4]]
输出：[-1,2,-1]
解释：对于区间 [1,4] 和 [3,4] ，没有满足条件的“右侧”区间。
对于 [2,3] ，区间 [3,4] 有最小的“右”起点。
```

**提示：**

- `1 <= intervals.length <= 2 * 104`
- `intervals[i].length == 2`
- `-106 <= starti <= endi <= 106`
- 每个间隔的起点都 **不相同**

## English Statement

You are given an array of `intervals`, where `intervals[i] = [starti, endi]` and each `starti` is **unique**.

The **right interval** for an interval `i` is an interval `j` such that `startj >= endi` and `startj` is **minimized**. Note that `i` may equal `j`.

Return *an array of **right interval** indices for each interval `i`*. If no **right interval** exists for interval `i`, then put `-1` at index `i`.

**Example 1:**

```
Input: intervals = [[1,2]]
Output: [-1]
Explanation: There is only one interval in the collection, so it outputs -1.
```

**Example 2:**

```
Input: intervals = [[3,4],[2,3],[1,2]]
Output: [-1,0,1]
Explanation: There is no right interval for [3,4].
The right interval for [2,3] is [3,4] since start0 = 3 is the smallest start that is >= end1 = 3.
The right interval for [1,2] is [2,3] since start1 = 2 is the smallest start that is >= end2 = 2.
```

**Example 3:**

```
Input: intervals = [[1,4],[2,3],[3,4]]
Output: [-1,2,-1]
Explanation: There is no right interval for [1,4] and [3,4].
The right interval for [2,3] is [3,4] since start2 = 3 is the smallest start that is >= end1 = 3.
```

**Constraints:**

- `1 <= intervals.length <= 2 * 104`
- `intervals[i].length == 2`
- `-106 <= starti <= endi <= 106`
- The start point of each interval is **unique**.

## Hints

_No hints available._

## Similar Questions

- [将数据流变为多个不相交区间](https://leetcode.cn/problems/data-stream-as-disjoint-intervals/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findRightInterval(self, intervals: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findRightInterval(vector<vector<int>>& intervals) {
        
    }
};
```
