---
id: "2544"
slug: "alternating-digit-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 77.49437956349601
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/alternating-digit-sum/"
leetcode_com_url: "https://leetcode.com/problems/alternating-digit-sum/"
---

# 2544. 交替数字和 / Alternating Digit Sum

## 中文题目

给你一个正整数 `n` 。`n` 中的每一位数字都会按下述规则分配一个符号：

- **最高有效位** 上的数字分配到 **正** 号。
- 剩余每位上数字的符号都与其相邻数字相反。

返回所有数字及其对应符号的和。

**示例 1：**

```
输入：n = 521
输出：4
解释：(+5) + (-2) + (+1) = 4
```

**示例 2：**

```
输入：n = 111
输出：1
解释：(+1) + (-1) + (+1) = 1
```

**示例 3：**

```
输入：n = 886996
输出：0
解释：(+8) + (-8) + (+6) + (-9) + (+9) + (-6) = 0
```

**提示：**

- `1 <= n <= 109`

## English Statement

You are given a positive integer `n`. Each digit of `n` has a sign according to the following rules:

- The **most significant digit** is assigned a **positive** sign.
- Each other digit has an opposite sign to its adjacent digits.

Return *the sum of all digits with their corresponding sign*.

**Example 1:**

```
Input: n = 521
Output: 4
Explanation: (+5) + (-2) + (+1) = 4.
```

**Example 2:**

```
Input: n = 111
Output: 1
Explanation: (+1) + (-1) + (+1) = 1.
```

**Example 3:**

```
Input: n = 886996
Output: 0
Explanation: (+8) + (-8) + (+6) + (-9) + (+9) + (-6) = 0.
```

**Constraints:**

- `1 <= n <= 109`

## Hints

- The first step is to loop over the digits. We can convert the integer into a string, an array of digits, or just loop over its digits.
- Keep a variable sign that initially equals 1 and a variable answer that initially equals 0.
- Each time you loop over a digit i, add sign \* i to answer, then multiply sign by -1.

## Similar Questions

- [各位相加](https://leetcode.cn/problems/add-digits/) (Easy)
- [拆分数位后四位数字的最小和](https://leetcode.cn/problems/minimum-sum-of-four-digit-number-after-splitting-digits/) (Easy)
- [分割数组中数字的数位](https://leetcode.cn/problems/separate-the-digits-in-an-array/) (Easy)
- [计算交替和](https://leetcode.cn/problems/compute-alternating-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def alternateDigitSum(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int alternateDigitSum(int n) {
        
    }
};
```
