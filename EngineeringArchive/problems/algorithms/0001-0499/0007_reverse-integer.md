---
id: "7"
slug: "reverse-integer"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 35.72267591928598
likes: 4202
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-integer/"
leetcode_com_url: "https://leetcode.com/problems/reverse-integer/"
---

# 7. 整数反转 / Reverse Integer

## 中文题目

给你一个 32 位的有符号整数 `x` ，返回将 `x` 中的数字部分反转后的结果。

如果反转后整数超过 32 位的有符号整数的范围 `[−231,  231 − 1]` ，就返回 0。

**假设环境不允许存储 64 位整数（有符号或无符号）。**

**示例 1：**

```
输入：x = 123
输出：321
```

**示例 2：**

```
输入：x = -123
输出：-321
```

**示例 3：**

```
输入：x = 120
输出：21
```

**示例 4：**

```
输入：x = 0
输出：0
```

**提示：**

- `-231 <= x <= 231 - 1`

## English Statement

Given a signed 32-bit integer `x`, return `x` *with its digits reversed*. If reversing `x` causes the value to go outside the signed 32-bit integer range `[-231, 231 - 1]`, then return `0`.

**Assume the environment does not allow you to store 64-bit integers (signed or unsigned).**

**Example 1:**

```
Input: x = 123
Output: 321
```

**Example 2:**

```
Input: x = -123
Output: -321
```

**Example 3:**

```
Input: x = 120
Output: 21
```

**Constraints:**

- `-231 <= x <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [字符串转换整数 (atoi)](https://leetcode.cn/problems/string-to-integer-atoi/) (Medium)
- [颠倒二进制位](https://leetcode.cn/problems/reverse-bits/) (Easy)
- [反转两次的数字](https://leetcode.cn/problems/a-number-after-a-double-reversal/) (Easy)
- [反转之后不同整数的数目](https://leetcode.cn/problems/count-number-of-distinct-integers-after-reverse-operations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def reverse(self, x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reverse(int x) {
        
    }
};
```
