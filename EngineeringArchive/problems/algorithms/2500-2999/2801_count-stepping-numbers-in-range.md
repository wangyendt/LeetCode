---
id: "2801"
slug: "count-stepping-numbers-in-range"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 46.21761658031088
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-stepping-numbers-in-range/"
leetcode_com_url: "https://leetcode.com/problems/count-stepping-numbers-in-range/"
---

# 2801. 统计范围内的步进数字数目 / Count Stepping Numbers in Range

## 中文题目

给你两个正整数 `low` 和 `high` ，都用字符串表示，请你统计闭区间 `[low, high]` 内的 **步进数字** 数目。

如果一个整数相邻数位之间差的绝对值都 **恰好** 是 `1` ，那么这个数字被称为 **步进数字** 。

请你返回一个整数，表示闭区间 `[low, high]` 之间步进数字的数目。

由于答案可能很大，请你将它对 `109 + 7` **取余** 后返回。

**注意：**步进数字不能有前导 0 。

**示例 1：**

```
输入：low = "1", high = "11"
输出：10
解释：区间 [1,11] 内的步进数字为 1 ，2 ，3 ，4 ，5 ，6 ，7 ，8 ，9 和 10 。总共有 10 个步进数字。所以输出为 10 。
```

**示例 2：**

```
输入：low = "90", high = "101"
输出：2
解释：区间 [90,101] 内的步进数字为 98 和 101 。总共有 2 个步进数字。所以输出为 2 。
```

**提示：**

- `1 <= int(low) <= int(high) < 10100`
- `1 <= low.length, high.length <= 100`
- `low` 和 `high` 只包含数字。
- `low` 和 `high` 都不含前导 0 。

## English Statement

Given two positive integers `low` and `high` represented as strings, find the count of **stepping numbers** in the inclusive range `[low, high]`.

A **stepping number** is an integer such that all of its adjacent digits have an absolute difference of **exactly** `1`.

Return *an integer denoting the count of stepping numbers in the inclusive range* `[low, high]`*.*

Since the answer may be very large, return it **modulo** `109 + 7`.

**Note:** A stepping number should not have a leading zero.

**Example 1:**

```
Input: low = "1", high = "11"
Output: 10
Explanation: The stepping numbers in the range [1,11] are 1, 2, 3, 4, 5, 6, 7, 8, 9 and 10. There are a total of 10 stepping numbers in the range. Hence, the output is 10.
```

**Example 2:**

```
Input: low = "90", high = "101"
Output: 2
Explanation: The stepping numbers in the range [90,101] are 98 and 101. There are a total of 2 stepping numbers in the range. Hence, the output is 2. 
```

**Constraints:**

- `1 <= int(low) <= int(high) < 10100`
- `1 <= low.length, high.length <= 100`
- `low` and `high` consist of only digits.
- `low` and `high` don't have any leading zeros.

## Hints

- Calculate the number of stepping numbers in the range \[1, high\] and subtract the number of stepping numbers in the range \[1, low - 1\].
- The main problem is calculating the number of stepping numbers in the range \[1, x\].
- First, calculate the number of stepping numbers shorter than x in length, which can be done using dynamic programming. (dp\[i\]\[j\] is the number of i-digit stepping numbers ending with digit j).
- Finally, calculate the number of stepping numbers that have the same length as x similarly. However, this time we need to maintain whether the prefix (in string) is smaller than or equal to x in the DP state.

## Similar Questions

- [步进数](https://leetcode.cn/problems/stepping-numbers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSteppingNumbers(self, low: str, high: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSteppingNumbers(string low, string high) {
        
    }
};
```
