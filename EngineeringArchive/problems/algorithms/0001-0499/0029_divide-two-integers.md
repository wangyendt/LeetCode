---
id: "29"
slug: "divide-two-integers"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","math"]
ac_rate: 22.61679584611602
likes: 1360
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/divide-two-integers/"
leetcode_com_url: "https://leetcode.com/problems/divide-two-integers/"
---

# 29. 两数相除 / Divide Two Integers

## 中文题目

给你两个整数，被除数 `dividend` 和除数 `divisor`。将两数相除，要求 **不使用** 乘法、除法和取余运算。

整数除法应该向零截断，也就是截去（`truncate`）其小数部分。例如，`8.345` 将被截断为 `8` ，`-2.7335` 将被截断至 `-2` 。

返回被除数 `dividend` 除以除数 `divisor` 得到的 **商** 。

**注意：**假设我们的环境只能存储 **32 位** 有符号整数，其数值范围是 `[−231,  231 − 1]` 。本题中，如果商 **严格大于** `231 − 1` ，则返回 `231 − 1` ；如果商 **严格小于** `-231` ，则返回 `-231`<sup> </sup>。

**示例 1:**

```
输入: dividend = 10, divisor = 3
输出: 3
解释: 10/3 = 3.33333.. ，向零截断后得到 3 。
```

**示例 2:**

```
输入: dividend = 7, divisor = -3
输出: -2
解释: 7/-3 = -2.33333.. ，向零截断后得到 -2 。
```

**提示：**

- `-231 <= dividend, divisor <= 231 - 1`
- `divisor != 0`

## English Statement

Given two integers `dividend` and `divisor`, divide two integers **without** using multiplication, division, and mod operator.

The integer division should truncate toward zero, which means losing its fractional part. For example, `8.345` would be truncated to `8`, and `-2.7335` would be truncated to `-2`.

Return *the **quotient** after dividing* `dividend` *by* `divisor`.

**Note:** Assume we are dealing with an environment that could only store integers within the **32-bit** signed integer range: `[−231, 231 − 1]`. For this problem, if the quotient is **strictly greater than** `231 - 1`, then return `231 - 1`, and if the quotient is **strictly less than** `-231`, then return `-231`.

**Example 1:**

```
Input: dividend = 10, divisor = 3
Output: 3
Explanation: 10/3 = 3.33333.. which is truncated to 3.
```

**Example 2:**

```
Input: dividend = 7, divisor = -3
Output: -2
Explanation: 7/-3 = -2.33333.. which is truncated to -2.
```

**Constraints:**

- `-231 <= dividend, divisor <= 231 - 1`
- `divisor != 0`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int divide(int dividend, int divisor) {
        
    }
};
```
