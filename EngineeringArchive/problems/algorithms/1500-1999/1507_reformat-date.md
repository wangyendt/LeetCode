---
id: "1507"
slug: "reformat-date"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 62.04003926584764
likes: 26
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reformat-date/"
leetcode_com_url: "https://leetcode.com/problems/reformat-date/"
---

# 1507. 转变日期格式 / Reformat Date

## 中文题目

给你一个字符串 `date` ，它的格式为 `Day Month Year` ，其中：

- `Day` 是集合 `{"1st", "2nd", "3rd", "4th", ..., "30th", "31st"}` 中的一个元素。
- `Month` 是集合 `{"Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"}` 中的一个元素。
- `Year` 的范围在 ​`[1900, 2100]` 之间。

请你将字符串转变为 `YYYY-MM-DD` 的格式，其中：

- `YYYY` 表示 4 位的年份。
- `MM` 表示 2 位的月份。
- `DD` 表示 2 位的天数。

**示例 1：**

```
输入：date = "20th Oct 2052"
输出："2052-10-20"
```

**示例 2：**

```
输入：date = "6th Jun 1933"
输出："1933-06-06"
```

**示例 3：**

```
输入：date = "26th May 1960"
输出："1960-05-26"
```

**提示：**

- 给定日期保证是合法的，所以不需要处理异常输入。

## English Statement

Given a `date` string in the form `Day Month Year`, where:

- `Day` is in the set `{"1st", "2nd", "3rd", "4th", ..., "30th", "31st"}`.
- `Month` is in the set `{"Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"}`.
- `Year` is in the range `[1900, 2100]`.

Convert the date string to the format `YYYY-MM-DD`, where:

- `YYYY` denotes the 4 digit year.
- `MM` denotes the 2 digit month.
- `DD` denotes the 2 digit day.

**Example 1:**

```
Input: date = "20th Oct 2052"
Output: "2052-10-20"
```

**Example 2:**

```
Input: date = "6th Jun 1933"
Output: "1933-06-06"
```

**Example 3:**

```
Input: date = "26th May 1960"
Output: "1960-05-26"
```

**Constraints:**

- The given dates are guaranteed to be valid, so no error handling is necessary.

## Hints

- Handle the conversions of day, month and year separately.
- Notice that days always have a two-word ending, so if you erase the last two characters of this days you'll get the number.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reformatDate(self, date: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reformatDate(string date) {
        
    }
};
```
