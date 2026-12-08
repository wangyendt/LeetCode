---
id: "539"
slug: "minimum-time-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","string","sorting"]
ac_rate: 65.5432045158489
likes: 274
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-difference/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-difference/"
---

# 539. 最小时间差 / Minimum Time Difference

## 中文题目

给定一个 24 小时制（小时:分钟 **"HH:MM"**）的时间列表，找出列表中任意两个时间的最小时间差并以分钟数表示。

**示例 1：**

```
输入：timePoints = ["23:59","00:00"]
输出：1
```

**示例 2：**

```
输入：timePoints = ["00:00","23:59","00:00"]
输出：0
```

**提示：**

- `2 <= timePoints.length <= 2 * 104`
- `timePoints[i]` 格式为 **"HH:MM"**

## English Statement

Given a list of 24-hour clock time points in **"HH:MM"** format, return *the minimum **minutes** difference between any two time-points in the list*.

**Example 1:**

```
Input: timePoints = ["23:59","00:00"]
Output: 1
```

**Example 2:**

```
Input: timePoints = ["00:00","23:59","00:00"]
Output: 0
```

**Constraints:**

- `2 <= timePoints.length <= 2 * 104`
- `timePoints[i]` is in the format **"HH:MM"**.

## Hints

_No hints available._

## Similar Questions

- [设置时间的最少代价](https://leetcode.cn/problems/minimum-cost-to-set-cooking-time/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMinDifference(vector<string>& timePoints) {
        
    }
};
```
