---
id: "1185"
slug: "day-of-the-week"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 63.58849202422963
likes: 180
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/day-of-the-week/"
leetcode_com_url: "https://leetcode.com/problems/day-of-the-week/"
---

# 1185. 一周中的第几天 / Day of the Week

## 中文题目

给你一个日期，请你设计一个算法来判断它是对应一周中的哪一天。

输入为三个整数：`day`、`month` 和 `year`，分别表示日、月、年。

您返回的结果必须是这几个值中的一个 `{"Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"}`。

**注意**：1971 年 1 月 1 日是星期五。

**示例 1：**

```
输入：day = 31, month = 8, year = 2019
输出："Saturday"
```

**示例 2：**

```
输入：day = 18, month = 7, year = 1999
输出："Sunday"
```

**示例 3：**

```
输入：day = 15, month = 8, year = 1993
输出："Sunday"
```

**提示：**

- 给出的日期一定是在 `1971` 到 `2100` 年之间的有效日期。

## English Statement

Given a date, return the corresponding day of the week for that date.

The input is given as three integers representing the `day`, `month` and `year` respectively.

Return the answer as one of the following values `{"Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"}`.

**Note:** January 1, 1971 was a Friday.

**Example 1:**

```
Input: day = 31, month = 8, year = 2019
Output: "Saturday"
```

**Example 2:**

```
Input: day = 18, month = 7, year = 1999
Output: "Sunday"
```

**Example 3:**

```
Input: day = 15, month = 8, year = 1993
Output: "Sunday"
```

**Constraints:**

- The given dates are valid dates between the years `1971` and `2100`.

## Hints

- Sum up the number of days for the years before the given year.
- Handle the case of a leap year.
- Find the number of days for each month of the given year.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string dayOfTheWeek(int day, int month, int year) {
        
    }
};
```
