---
id: "1124"
slug: "longest-well-performing-interval"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","hash-table","prefix-sum","monotonic-stack"]
ac_rate: 42.4159263851903
likes: 599
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-well-performing-interval/"
leetcode_com_url: "https://leetcode.com/problems/longest-well-performing-interval/"
---

# 1124. 表现良好的最长时间段 / Longest Well-Performing Interval

## 中文题目

给你一份工作时间表 `hours`，上面记录着某一位员工每天的工作小时数。

我们认为当员工一天中的工作小时数大于 `8` 小时的时候，那么这一天就是「**劳累的一天**」。

所谓「表现良好的时间段」，意味在这段时间内，「劳累的天数」是严格 **大于**「不劳累的天数」。

请你返回「表现良好时间段」的最大长度。

**示例 1：**

```
输入：hours = [9,9,6,0,6,6,9]
输出：3
解释：最长的表现良好时间段是 [9,9,6]。
```

**示例 2：**

```
输入：hours = [6,6,6]
输出：0
```

**提示：**

- `1 <= hours.length <= 104`
- `0 <= hours[i] <= 16`

## English Statement

We are given `hours`, a list of the number of hours worked per day for a given employee.

A day is considered to be a *tiring day* if and only if the number of hours worked is (strictly) greater than `8`.

A *well-performing interval* is an interval of days for which the number of tiring days is strictly larger than the number of non-tiring days.

Return the length of the longest well-performing interval.

**Example 1:**

```
Input: hours = [9,9,6,0,6,6,9]
Output: 3
Explanation: The longest well-performing interval is [9,9,6].
```

**Example 2:**

```
Input: hours = [6,6,6]
Output: 0
```

**Constraints:**

- `1 <= hours.length <= 104`
- `0 <= hours[i] <= 16`

## Hints

- Make a new array A of +1/-1s corresponding to if hours\[i\] is > 8 or not. The goal is to find the longest subarray with positive sum.
- Using prefix sums (PrefixSum\[i+1\] = A\[0\] + A\[1\] + ... + A\[i\]), you need to find for each j, the smallest i < j with PrefixSum\[i\] + 1 == PrefixSum\[j\].

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestWPI(vector<int>& hours) {
        
    }
};
```
