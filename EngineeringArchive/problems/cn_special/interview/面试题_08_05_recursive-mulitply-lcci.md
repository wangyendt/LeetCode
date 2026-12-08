---
id: "面试题 08.05"
slug: "recursive-mulitply-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation","recursion","math"]
ac_rate: 65.25549689918508
likes: 126
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/recursive-mulitply-lcci/"
leetcode_com_url: "https://leetcode.com/problems/recursive-mulitply-lcci/"
---

# 面试题 08.05. 递归乘法 / Recursive Mulitply LCCI

## 中文题目

递归乘法。 写一个递归函数，不使用 \* 运算符， 实现两个正整数的相乘。可以使用加号、减号、位移，但要吝啬一些。

**示例 1：**

```
 输入：A = 1, B = 10
 输出：10
```

**示例 2：**

```
 输入：A = 3, B = 4
 输出：12
```

**提示：**

1. 保证乘法范围不会溢出

## English Statement

Write a recursive function to multiply two positive integers without using the \* operator. You can use addition, subtraction, and bit shifting, but you should minimize the number of those operations.

**Example 1:**

```
 Input: A = 1, B = 10
 Output: 10
```

**Example 2:**

```
 Input: A = 3, B = 4
 Output: 12
```

**Note:**

1. The result will not overflow.

## Hints

- 考虑将8乘以9看作是计算宽度为8、高度为9的矩阵中的单元数。
- 如果你想计算8×9矩阵中的单元格数，可以先计算4×9矩阵中的单元格数，然后加倍。
- 想想你如何处理奇数。
- 如果不同的递归调用有重复的工作，你可以缓存它吗？
- 如果你在做9×7（都是奇数），那么你可以换成4×7和5×7。
- 或者，如果你在计算9×7，可以计算4×7，加倍，然后再加7。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def multiply(self, A: int, B: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int multiply(int A, int B) {
        
    }
};
```
