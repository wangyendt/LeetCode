---
id: "3169"
slug: "count-days-without-meetings"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 49.79635717091526
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-days-without-meetings/"
leetcode_com_url: "https://leetcode.com/problems/count-days-without-meetings/"
---

# 3169. 无需开会的工作日 / Count Days Without Meetings

## 中文题目

给你一个正整数 `days`，表示员工可工作的总天数（从第 1 天开始）。另给你一个二维数组 `meetings`，长度为 `n`，其中 `meetings[i] = [start_i, end_i]` 表示第 `i` 次会议的开始和结束天数（包含首尾）。

返回员工可工作且没有安排会议的天数。

**注意：**会议时间可能会有重叠。

**示例 1：**

**输入：**days = 10, meetings = \[\[5,7\],\[1,3\],\[9,10\]\]

**输出：**2

**解释：**

第 4 天和第 8 天没有安排会议。

**示例 2：**

**输入：**days = 5, meetings = \[\[2,4\],\[1,3\]\]

**输出：**1

**解释：**

第 5 天没有安排会议。

**示例 3：**

**输入：**days = 6, meetings = \[\[1,6\]\]

**输出：**0

**解释：**

所有工作日都安排了会议。

**提示：**

- `1 <= days <= 109`
- `1 <= meetings.length <= 105`
- `meetings[i].length == 2`
- `1 <= meetings[i][0] <= meetings[i][1] <= days`

## English Statement

You are given a positive integer `days` representing the total number of days an employee is available for work (starting from day 1). You are also given a 2D array `meetings` of size `n` where, `meetings[i] = [start_i, end_i]` represents the starting and ending days of meeting `i` (inclusive).

Return the count of days when the employee is available for work but no meetings are scheduled.

**Note:** The meetings may overlap.

**Example 1:**

**Input:** days = 10, meetings = \[\[5,7\],\[1,3\],\[9,10\]\]

**Output:** 2

**Explanation:**

There is no meeting scheduled on the 4<sup>th</sup> and 8<sup>th</sup> days.

**Example 2:**

**Input:** days = 5, meetings = \[\[2,4\],\[1,3\]\]

**Output:** 1

**Explanation:**

There is no meeting scheduled on the 5<sup>th </sup>day.

**Example 3:**

**Input:** days = 6, meetings = \[\[1,6\]\]

**Output:** 0

**Explanation:**

Meetings are scheduled for all working days.

**Constraints:**

- `1 <= days <= 109`
- `1 <= meetings.length <= 105`
- `meetings[i].length == 2`
- `1 <= meetings[i][0] <= meetings[i][1] <= days`

## Hints

- Merge the overlapping meetings and sort the new meetings timings.
- Return the sum of difference between the end time of a meeting and the start time of the next meeting for all adjacent pairs.

## Similar Questions

- [合并区间](https://leetcode.cn/problems/merge-intervals/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countDays(self, days: int, meetings: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDays(int days, vector<vector<int>>& meetings) {
        
    }
};
```
