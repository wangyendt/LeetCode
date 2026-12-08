---
id: "2667"
slug: "create-hello-world-function"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 86.04761904761905
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/create-hello-world-function/"
leetcode_com_url: "https://leetcode.com/problems/create-hello-world-function/"
---

# 2667. 创建 Hello World 函数 / Create Hello World Function

## 中文题目

请你编写一个名为 `createHelloWorld` 的函数。它应该返回一个新的函数，该函数总是返回 `"Hello World"` 。

**示例 1：**

```
输入：args = []
输出："Hello World"
解释：
const f = createHelloWorld();
f(); // "Hello World"

createHelloWorld 返回的函数应始终返回 "Hello World"。
```

**示例 2：**

```
输入：args = [{},null,42]
输出："Hello World"
解释：
const f = createHelloWorld();
f({}, null, 42); // "Hello World"

可以传递任何参数给函数，但它应始终返回 "Hello World"。
```

**提示：**

- `0 <= args.length <= 10`

## English Statement

Write a function `createHelloWorld`. It should return a new function that always returns `"Hello World"`.

**Example 1:**

```
Input: args = []
Output: "Hello World"
Explanation:
const f = createHelloWorld();
f(); // "Hello World"

The function returned by createHelloWorld should always return "Hello World".
```

**Example 2:**

```
Input: args = [{},null,42]
Output: "Hello World"
Explanation:
const f = createHelloWorld();
f({}, null, 42); // "Hello World"

Any arguments could be passed to the function but it should still always return "Hello World".
```

**Constraints:**

- `0 <= args.length <= 10`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
