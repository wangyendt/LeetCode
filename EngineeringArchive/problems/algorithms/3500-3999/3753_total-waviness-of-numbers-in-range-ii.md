---
id: "3753"
slug: "total-waviness-of-numbers-in-range-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 61.85557986870897
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/total-waviness-of-numbers-in-range-ii/"
leetcode_com_url: "https://leetcode.com/problems/total-waviness-of-numbers-in-range-ii/"
---

# 3753. 范围内总波动值 II / Total Waviness of Numbers in Range II

## 中文题目

给你两个整数 `num1` 和 `num2`，表示一个 **闭** 区间 `[num1, num2]`。

一个数字的 **波动值** 定义为该数字中 **峰** 和 **谷** 的总数：

- 如果一个数位 **严格大于** 其两个相邻数位，则该数位为 **峰**。
- 如果一个数位 **严格小于** 其两个相邻数位，则该数位为 **谷**。
- 数字的第一个和最后一个数位 **不能** 是峰或谷。
- 任何少于 3 位的数字，其波动值均为 0。

返回范围 `[num1, num2]` 内所有数字的波动值之和。

**示例 1：**

**输入：** num1 = 120, num2 = 130

**输出：** 3

**解释：**

在范围 `[120, 130]` 内：

- `120`：中间数位 2 是峰，波动值 = 1。
- `121`：中间数位 2 是峰，波动值 = 1。
- `130`：中间数位 3 是峰，波动值 = 1。
- 范围内所有其他数字的波动值均为 0。

因此，总波动值为 `1 + 1 + 1 = 3`。

**示例 2：**

**输入：** num1 = 198, num2 = 202

**输出：** 3

**解释：**

在范围 `[198, 202]` 内：

- `198`：中间数位 9 是峰，波动值 = 1。
- `201`：中间数位 0 是谷，波动值 = 1。
- `202`：中间数位 0 是谷，波动值 = 1。
- 范围内所有其他数字的波动值均为 0。

因此，总波动值为 `1 + 1 + 1 = 3`。

**示例 3：**

**输入：** num1 = 4848, num2 = 4848

**输出：** 2

**解释：**

数字 `4848`：第二个数位 8 是峰，第三个数位 4 是谷，波动值为 2。

**提示：**

- `1 <= num1 <= num2 <= 1015`

## English Statement

You are given two integers `num1` and `num2` representing an **inclusive** range `[num1, num2]`.

The **waviness** of a number is defined as the total count of its **peaks** and **valleys**:

- A digit is a **peak** if it is **strictly greater** than both of its immediate neighbors.
- A digit is a **valley** if it is **strictly less** than both of its immediate neighbors.
- The first and last digits of a number **cannot** be peaks or valleys.
- Any number with fewer than 3 digits has a waviness of 0.

Return the total sum of waviness for all numbers in the range `[num1, num2]`.

**Example 1:**

**Input:** num1 = 120, num2 = 130

**Output:** 3

**Explanation:**

In the range `[120, 130]`:

- `120`: middle digit 2 is a peak, waviness = 1.
- `121`: middle digit 2 is a peak, waviness = 1.
- `130`: middle digit 3 is a peak, waviness = 1.
- All other numbers in the range have a waviness of 0.

Thus, total waviness is `1 + 1 + 1 = 3`.

**Example 2:**

**Input:** num1 = 198, num2 = 202

**Output:** 3

**Explanation:**

In the range `[198, 202]`:

- `198`: middle digit 9 is a peak, waviness = 1.
- `201`: middle digit 0 is a valley, waviness = 1.
- `202`: middle digit 0 is a valley, waviness = 1.
- All other numbers in the range have a waviness of 0.

Thus, total waviness is `1 + 1 + 1 = 3`.

**Example 3:**

**Input:** num1 = 4848, num2 = 4848

**Output:** 2

**Explanation:**

Number `4848`: the second digit 8 is a peak, and the third digit 4 is a valley, giving a waviness of 2.

**Constraints:**

- `1 <= num1 <= num2 <= 1015`​​​​​​​

## Hints

- Use digit dynamic programming
- Build a digit-DP state `(position, tight, lastDigit, secondLastDigit)`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long totalWaviness(long long num1, long long num2) {
        
    }
};
```
