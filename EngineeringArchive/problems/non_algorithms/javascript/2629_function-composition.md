---
id: "2629"
slug: "function-composition"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 82.74569683509162
likes: 37
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/function-composition/"
leetcode_com_url: "https://leetcode.com/problems/function-composition/"
---

# 2629. 复合函数 / Function Composition

## 中文题目

请你编写一个函数，它接收一个函数数组 `[f1, f2, f3，…， fn]` ，并返回一个新的函数 `fn` ，它是函数数组的 **复合函数** 。

`[f(x)， g(x)， h(x)]` 的 **复合函数** 为 `fn(x) = f(g(h(x)))` 。

一个空函数列表的 **复合函数** 是 **恒等函数** `f(x) = x` 。

你可以假设数组中的每个函数接受一个整型参数作为输入，并返回一个整型作为输出。

**示例 1：**

```
输入：functions = [x => x + 1, x => x * x, x => 2 * x], x = 4
输出：65
解释：
从右向左计算......
Starting with x = 4.
2 * (4) = 8
(8) * (8) = 64
(64) + 1 = 65
```

**示例 2：**

```
输入：functions = [x => 10 * x, x => 10 * x, x => 10 * x], x = 1
输出：1000
解释：
从右向左计算......
10 * (1) = 10
10 * (10) = 100
10 * (100) = 1000
```

**示例 3：**

```
输入：functions = [], x = 42
输出：42
解释：
空函数列表的复合函数就是恒等函数
```

**提示：**

- `-1000 <= x <= 1000`
- `0 <= functions.length <= 1000`
- 所有函数都接受并返回一个整型

## English Statement

Given an array of functions `[f1, f2, f3, ..., fn]`, return a new function `fn` that is the **function composition** of the array of functions.

The **function composition** of `[f(x), g(x), h(x)]` is `fn(x) = f(g(h(x)))`.

The **function composition** of an empty list of functions is the **identity function** `f(x) = x`.

You may assume each function in the array accepts one integer as input and returns one integer as output.

**Example 1:**

```
Input: functions = [x => x + 1, x => x * x, x => 2 * x], x = 4
Output: 65
Explanation:
Evaluating from right to left ...
Starting with x = 4.
2 * (4) = 8
(8) * (8) = 64
(64) + 1 = 65
```

**Example 2:**

```
Input: functions = [x => 10 * x, x => 10 * x, x => 10 * x], x = 1
Output: 1000
Explanation:
Evaluating from right to left ...
10 * (1) = 10
10 * (10) = 100
10 * (100) = 1000
```

**Example 3:**

```
Input: functions = [], x = 42
Output: 42
Explanation:
The composition of zero functions is the identity function
```

**Constraints:**

- `-1000 <= x <= 1000`
- `0 <= functions.length <= 1000`
- all functions accept and return a single integer

## Hints

- Start by returning a function that takes in a number and returns a number.
- Call each of the functions in the correct order. Each time passing the output of the previous function into the next function.

## Similar Questions

- [记忆函数](https://leetcode.cn/problems/memoize/) (Medium)
- [计数器](https://leetcode.cn/problems/counter/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
