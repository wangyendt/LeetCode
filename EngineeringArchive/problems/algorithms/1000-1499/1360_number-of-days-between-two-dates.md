---
id: "1360"
slug: "number-of-days-between-two-dates"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 53.25494414158946
likes: 76
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-days-between-two-dates/"
leetcode_com_url: "https://leetcode.com/problems/number-of-days-between-two-dates/"
---

# 1360. 日期之间隔几天 / Number of Days Between Two Dates

## 中文题目

请你编写一个程序来计算两个日期之间隔了多少天。

日期以字符串形式给出，格式为 `YYYY-MM-DD`，如示例所示。

**示例 1：**

```
输入：date1 = "2019-06-29", date2 = "2019-06-30"
输出：1
```

**示例 2：**

```
输入：date1 = "2020-01-15", date2 = "2019-12-31"
输出：15
```

**提示：**

- 给定的日期是 `1971` 年到 `2100` 年之间的有效日期。

## English Statement

Write a program to count the number of days between two dates.

The two dates are given as strings, their format is `YYYY-MM-DD` as shown in the examples.

**Example 1:**

```
Input: date1 = "2019-06-29", date2 = "2019-06-30"
Output: 1
```

**Example 2:**

```
Input: date1 = "2020-01-15", date2 = "2019-12-31"
Output: 15
```

**Constraints:**

- The given dates are valid dates between the years `1971` and `2100`.

## Hints

- Create a function f(date) that counts the number of days from 1900-01-01 to date. How can we calculate the answer ?
- The answer is just |f(date1) - f(date2)|.
- How to construct f(date) ?
- For each year from 1900 to year - 1 sum up 365 or 366 in case of leap years. Then sum up for each month the number of days, consider the case when the current year is leap, finally sum up the days.

## Similar Questions

- [统计共同度过的日子数](https://leetcode.cn/problems/count-days-spent-together/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def daysBetweenDates(self, date1: str, date2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int daysBetweenDates(string date1, string date2) {
        
    }
};
```
