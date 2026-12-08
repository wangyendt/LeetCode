---
id: "2648"
slug: "generate-fibonacci-sequence"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 80.42482299042065
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/generate-fibonacci-sequence/"
leetcode_com_url: "https://leetcode.com/problems/generate-fibonacci-sequence/"
---

# 2648. 生成斐波那契数列 / Generate Fibonacci Sequence

## 中文题目

请你编写一个生成器函数，并返回一个可以生成 **斐波那契数列** 的生成器对象。

**斐波那契数列** 的递推公式为 `Xn = Xn-1 + Xn-2` 。

这个数列的前几个数字是 `0, 1, 1, 2, 3, 5, 8, 13` 。

**示例 1：**

```
输入：callCount = 5
输出：[0,1,1,2,3]
解释：
const gen = fibGenerator();
gen.next().value; // 0
gen.next().value; // 1
gen.next().value; // 1
gen.next().value; // 2
gen.next().value; // 3
```

**示例 2：**

```
输入：callCount = 0
输出：[]
解释：gen.next() 永远不会被调用，所以什么也不会输出
```

**提示：**

- `0 <= callCount <= 50`

## English Statement

Write a generator function that returns a generator object which yields the **fibonacci sequence**.

The **fibonacci sequence** is defined by the relation `Xn = Xn-1 + Xn-2`.

The first few numbers of the series are `0, 1, 1, 2, 3, 5, 8, 13`.

**Example 1:**

```
Input: callCount = 5
Output: [0,1,1,2,3]
Explanation:
const gen = fibGenerator();
gen.next().value; // 0
gen.next().value; // 1
gen.next().value; // 1
gen.next().value; // 2
gen.next().value; // 3
```

**Example 2:**

```
Input: callCount = 0
Output: []
Explanation: gen.next() is never called so nothing is outputted
```

**Constraints:**

- `0 <= callCount <= 50`

## Hints

- Javascript has the concept of generators. They are critical to this problem.
- First yield 0 and 1.
- Create an infinite "while(true)" loop.
- In that loop, continuously yield the next value which is the sum of the previous two.

## Similar Questions

- [嵌套数组生成器](https://leetcode.cn/problems/nested-array-generator/) (Medium)
- [设计可取消函数](https://leetcode.cn/problems/design-cancellable-function/) (Hard)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
