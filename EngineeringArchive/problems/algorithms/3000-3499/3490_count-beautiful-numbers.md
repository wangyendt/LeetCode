---
id: "3490"
slug: "count-beautiful-numbers"
difficulty: "Hard"
category: "Algorithms"
tags: ["dynamic-programming"]
ac_rate: 41.99915110356537
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-beautiful-numbers/"
leetcode_com_url: "https://leetcode.com/problems/count-beautiful-numbers/"
---

# 3490. 统计美丽整数的数目 / Count Beautiful Numbers

## 中文题目

给你两个正整数 `l` 和 `r` 。如果正整数每一位上的数字的乘积可以被这些数字之和整除，则认为该整数是一个 **美丽整数** 。

统计并返回 `l` 和 `r` 之间（包括 `l` 和 `r` ）的 **美丽整数** 的数目。

**示例 1：**

**输入：**l = 10, r = 20

**输出：**2

**解释：**

范围内的美丽整数为 10 和 20 。

**示例 2：**

**输入：**l = 1, r = 15

**输出：**10

**解释：**

范围内的美丽整数为 1、2、3、4、5、6、7、8、9 和 10 。

**提示：**

- `1 <= l <= r < 109`

## English Statement

You are given two positive integers, `l` and `r`. A positive integer is called **beautiful** if the product of its digits is divisible by the sum of its digits.

Return the count of **beautiful** numbers between `l` and `r`, inclusive.

**Example 1:**

**Input:** l = 10, r = 20

**Output:** 2

**Explanation:**

The beautiful numbers in the range are 10 and 20.

**Example 2:**

**Input:** l = 1, r = 15

**Output:** 10

**Explanation:**

The beautiful numbers in the range are 1, 2, 3, 4, 5, 6, 7, 8, 9, and 10.

**Constraints:**

- `1 <= l <= r < 109`

## Hints

- Use digit dynamic programming.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def beautifulNumbers(self, l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int beautifulNumbers(int l, int r) {
        
    }
};
```
