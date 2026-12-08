---
id: "2446"
slug: "determine-if-two-events-have-conflict"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 63.77501152604887
likes: 69
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/determine-if-two-events-have-conflict/"
leetcode_com_url: "https://leetcode.com/problems/determine-if-two-events-have-conflict/"
---

# 2446. 判断两个事件是否存在冲突 / Determine if Two Events Have Conflict

## 中文题目

给你两个字符串数组 `event1` 和 `event2` ，表示发生在同一天的两个闭区间时间段事件，其中：

- `event1 = [startTime1, endTime1]` 且
- `event2 = [startTime2, endTime2]`

事件的时间为有效的 24 小时制且按 `HH:MM` 格式给出。

当两个事件存在某个非空的交集时（即，某些时刻是两个事件都包含的），则认为出现 **冲突** 。

如果两个事件之间存在冲突，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：event1 = ["01:15","02:00"], event2 = ["02:00","03:00"]
输出：true
解释：两个事件在 2:00 出现交集。
```

**示例 2：**

```
输入：event1 = ["01:00","02:00"], event2 = ["01:20","03:00"]
输出：true
解释：两个事件的交集从 01:20 开始，到 02:00 结束。
```

**示例 3：**

```
输入：event1 = ["10:00","11:00"], event2 = ["14:00","15:00"]
输出：false
解释：两个事件不存在交集。
```

**提示：**

- `event1.length == event2.length == 2`
- `event1[i].length == event2[i].length == 5`
- `startTime1 <= endTime1`
- `startTime2 <= endTime2`
- 所有事件的时间都按照 `HH:MM` 格式给出

## English Statement

You are given two arrays of strings that represent two inclusive events that happened **on the same day**, `event1` and `event2`, where:

- `event1 = [startTime1, endTime1]` and
- `event2 = [startTime2, endTime2]`.

Event times are valid 24 hours format in the form of `HH:MM`.

A **conflict** happens when two events have some non-empty intersection (i.e., some moment is common to both events).

Return `true` *if there is a conflict between two events. Otherwise, return* `false`.

**Example 1:**

```
Input: event1 = ["01:15","02:00"], event2 = ["02:00","03:00"]
Output: true
Explanation: The two events intersect at time 2:00.
```

**Example 2:**

```
Input: event1 = ["01:00","02:00"], event2 = ["01:20","03:00"]
Output: true
Explanation: The two events intersect starting from 01:20 to 02:00.
```

**Example 3:**

```
Input: event1 = ["10:00","11:00"], event2 = ["14:00","15:00"]
Output: false
Explanation: The two events do not intersect.
```

**Constraints:**

- `event1.length == event2.length == 2`
- `event1[i].length == event2[i].length == 5`
- `startTime1 <= endTime1`
- `startTime2 <= endTime2`
- All the event times follow the `HH:MM` format.

## Hints

- Parse time format to some integer interval first
- How would you determine if two intervals overlap?

## Similar Questions

- [合并区间](https://leetcode.cn/problems/merge-intervals/) (Medium)
- [无重叠区间](https://leetcode.cn/problems/non-overlapping-intervals/) (Medium)
- [我的日程安排表 I](https://leetcode.cn/problems/my-calendar-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def haveConflict(self, event1: List[str], event2: List[str]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool haveConflict(vector<string>& event1, vector<string>& event2) {
        
    }
};
```
