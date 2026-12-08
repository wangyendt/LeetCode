---
id: "面试题 16.07"
slug: "maximum-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation","brainteaser","math"]
ac_rate: 74.78594480669169
likes: 161
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-lcci/"
leetcode_com_url: "https://leetcode.com/problems/maximum-lcci/"
---

# 面试题 16.07. 最大数值 / Maximum LCCI

## 中文题目

编写一个方法，找出两个数字`a`和`b`中最大的那一个。不得使用if-else或其他比较运算符。

**示例：**

```
输入： a = 1, b = 2
输出： 2
```

## English Statement

Write a method that finds the maximum of two numbers. You should not use if-else or any other comparison operator.

**Example:**

```
Input:  a = 1, b = 2
Output:  2
```

## Hints

- 如果a > b，则k为1，否则为0。如果给定k，你能返回最大值吗（没有比较或if-else逻辑）？
- 如果当a > b时，k等于1，那么当k等于0时则相反，然后你可以返回a\*k + b\* (非k)。但你如何创建k？
- 当a > b时，a – b > 0。你能得到a – b的符号位吗？
- 你考虑过如何处理a – b中的整数溢出吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximum(self, a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximum(int a, int b) {
        
    }
};
```
