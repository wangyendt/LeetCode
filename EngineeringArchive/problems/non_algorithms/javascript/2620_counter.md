---
id: "2620"
slug: "counter"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 80.63715191565758
likes: 48
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/counter/"
leetcode_com_url: "https://leetcode.com/problems/counter/"
---

# 2620. 计数器 / Counter

## 中文题目

给定一个整型参数 `n`，请你编写并返回一个 `counter` 函数。这个 `counter` 函数最初返回 `n`，每次调用它时会返回前一个值加 1 的值 ( `n` , `n + 1` , `n + 2` ，等等)。

**示例 1：**

```
输入：
n = 10 
["call","call","call"]
输出：[10,11,12]
解释：
counter() = 10 // 第一次调用 counter()，返回 n。
counter() = 11 // 返回上次调用的值加 1。
counter() = 12 // 返回上次调用的值加 1。
```

**示例 2：**

```
输入：
n = -2
["call","call","call","call","call"]
输出：[-2,-1,0,1,2]
解释：counter() 最初返回 -2。然后在每个后续调用后增加 1。
```

**提示：**

- `-1000 <= n <= 1000`
- `0 <= calls.length <= 1000`
- `calls[i] === "call"`

## English Statement

Given an integer `n`, return a `counter` function. This `counter` function initially returns `n` and then returns 1 more than the previous value every subsequent time it is called (`n`, `n + 1`, `n + 2`, etc).

**Example 1:**

```
Input: 
n = 10 
["call","call","call"]
Output: [10,11,12]
Explanation: 
counter() = 10 // The first time counter() is called, it returns n.
counter() = 11 // Returns 1 more than the previous time.
counter() = 12 // Returns 1 more than the previous time.
```

**Example 2:**

```
Input: 
n = -2
["call","call","call","call","call"]
Output: [-2,-1,0,1,2]
Explanation: counter() initially returns -2. Then increases after each sebsequent call.
```

**Constraints:**

- `-1000 <= n <= 1000`
- `0 <= calls.length <= 1000`
- `calls[i] === "call"`

## Hints

- In JavaScript, a function can return a closure. A closure is defined as a function and the variables declared around it (it's lexical environment).
- A count variable can be initialized in the outer function and mutated in the inner function.

## Similar Questions

- [记忆函数](https://leetcode.cn/problems/memoize/) (Medium)
- [复合函数](https://leetcode.cn/problems/function-composition/) (Easy)
- [计数器 II](https://leetcode.cn/problems/counter-ii/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
