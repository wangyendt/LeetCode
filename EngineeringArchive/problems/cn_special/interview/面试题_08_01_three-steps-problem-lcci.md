---
id: "面试题 08.01"
slug: "three-steps-problem-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["memoization","math","dynamic-programming"]
ac_rate: 36.51440684889686
likes: 133
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/three-steps-problem-lcci/"
leetcode_com_url: "https://leetcode.com/problems/three-steps-problem-lcci/"
---

# 面试题 08.01. 三步问题 / Three Steps Problem LCCI

## 中文题目

三步问题。有个小孩正在上楼梯，楼梯有 n 阶台阶，小孩一次可以上 1 阶、2 阶或 3 阶。实现一种方法，计算小孩有多少种上楼梯的方式。结果可能很大，你需要对结果模 1000000007。

**示例 1：**

```
 输入：n = 3 
 输出：4
 说明：有四种走法
```

**示例 2：**

```
 输入：n = 5
 输出：13
```

**提示:**

1. n 范围在\[1, 1000000\]之间

## English Statement

A child is running up a staircase with n steps and can hop either 1 step, 2 steps, or 3 steps at a time. Implement a method to count how many possible ways the child can run up the stairs. The result may be large, so return it modulo 1000000007.

**Example1:**

```
 Input: n = 3 
 Output: 4
```

**Example2:**

```
 Input: n = 5
 Output: 13
```

**Note:**

1. `1 <= n <= 1000000`

## Hints

- 自上而下地处理这个问题。小孩的最后一跳是什么？
- 如果知道跳到第100级台阶之前的每一级台阶的跳法数量，可以计算第100级台阶的跳法数量吗？
- 可以通过步数99、98、97的数量，来计算100步的数量。这对应孩子最后迈1步、2步或3步。我们把它们加起来还是相乘？也就是说，它是f(100) = f(99) + f(98)+ f(97) 或者f(100) = f(99)×f(98)×f(97)吗？
- 当“我们这样做然后那样做”时，将这些值相乘。当“我们这样做或者那样做”时，将这些值相加。
- 这个方法的运行时间是多少？仔细想想。你能优化它吗？
- 尝试用制表法的方式优化效率低下的递归过程。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def waysToStep(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int waysToStep(int n) {
        
    }
};
```
