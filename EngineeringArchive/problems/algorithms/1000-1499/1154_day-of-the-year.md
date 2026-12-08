---
id: "1154"
slug: "day-of-the-year"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 62.1179982121483
likes: 155
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/day-of-the-year/"
leetcode_com_url: "https://leetcode.com/problems/day-of-the-year/"
---

# 1154. 一年中的第几天 / Day of the Year

## 中文题目

给你一个字符串 `date` ，按 `YYYY-MM-DD` 格式表示一个 [现行公元纪年法](https://baike.baidu.com/item/%E5%85%AC%E5%85%83/17855) 日期。返回该日期是当年的第几天。

**示例 1：**

```
输入：date = "2019-01-09"
输出：9
解释：给定日期是2019年的第九天。
```

**示例 2：**

```
输入：date = "2019-02-10"
输出：41
```

**提示：**

- `date.length == 10`
- `date[4] == date[7] == '-'`，其他的 `date[i]` 都是数字
- `date` 表示的范围从 1900 年 1 月 1 日至 2019 年 12 月 31 日

## English Statement

Given a string `date` representing a [Gregorian calendar](https://en.wikipedia.org/wiki/Gregorian_calendar) date formatted as `YYYY-MM-DD`, return *the day number of the year*.

**Example 1:**

```
Input: date = "2019-01-09"
Output: 9
Explanation: Given date is the 9th day of the year in 2019.
```

**Example 2:**

```
Input: date = "2019-02-10"
Output: 41
```

**Constraints:**

- `date.length == 10`
- `date[4] == date[7] == '-'`, and all other `date[i]`'s are digits
- `date` represents a calendar date between Jan 1<sup>st</sup>, 1900 and Dec 31<sup>st</sup>, 2019.

## Hints

- Have a integer array of how many days there are per month. February gets one extra day if its a leap year. Then, we can manually count the ordinal as day + (number of days in months before this one).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def dayOfYear(self, date: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int dayOfYear(string date) {
        
    }
};
```
