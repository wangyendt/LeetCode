---
id: "3280"
slug: "convert-date-to-binary"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 87.98442936373971
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/convert-date-to-binary/"
leetcode_com_url: "https://leetcode.com/problems/convert-date-to-binary/"
---

# 3280. 将日期转换为二进制表示 / Convert Date to Binary

## 中文题目

给你一个字符串 `date`，它的格式为 `yyyy-mm-dd`，表示一个公历日期。

`date` 可以重写为二进制表示，只需要将年、月、日分别转换为对应的二进制表示（不带前导零）并遵循 `year-month-day` 的格式。

返回 `date` 的 **二进制** 表示。

**示例 1：**

**输入：** date = "2080-02-29"

**输出：** "100000100000-10-11101"

**解释：**

100000100000, 10 和 11101 分别是 2080, 02 和 29 的二进制表示。

**示例 2：**

**输入：** date = "1900-01-01"

**输出：** "11101101100-1-1"

**解释：**

11101101100, 1 和 1 分别是 1900, 1 和 1 的二进制表示。

**提示：**

- `date.length == 10`
- `date[4] == date[7] == '-'`，其余的 `date[i]` 都是数字。
- 输入保证 `date` 代表一个有效的公历日期，日期范围从 1900 年 1 月 1 日到 2100 年 12 月 31 日（包括这两天）。

## English Statement

You are given a string `date` representing a Gregorian calendar date in the `yyyy-mm-dd` format.

`date` can be written in its binary representation obtained by converting year, month, and day to their binary representations without any leading zeroes and writing them down in `year-month-day` format.

Return the **binary** representation of `date`.

**Example 1:**

**Input:** date = "2080-02-29"

**Output:** "100000100000-10-11101"

**Explanation:**

100000100000, 10, and 11101 are the binary representations of 2080, 02, and 29 respectively.

**Example 2:**

**Input:** date = "1900-01-01"

**Output:** "11101101100-1-1"

**Explanation:**

11101101100, 1, and 1 are the binary representations of 1900, 1, and 1 respectively.

**Constraints:**

- `date.length == 10`
- `date[4] == date[7] == '-'`, and all other `date[i]`'s are digits.
- The input is generated such that `date` represents a valid Gregorian calendar date between Jan 1<sup>st</sup>, 1900 and Dec 31<sup>st</sup>, 2100 (both inclusive).

## Hints

_No hints available._

## Similar Questions

- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)
- [负二进制转换](https://leetcode.cn/problems/convert-to-base-2/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def convertDateToBinary(self, date: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string convertDateToBinary(string date) {
        
    }
};
```
