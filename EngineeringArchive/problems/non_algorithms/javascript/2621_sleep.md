---
id: "2621"
slug: "sleep"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 82.547090622167
likes: 30
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sleep/"
leetcode_com_url: "https://leetcode.com/problems/sleep/"
---

# 2621. 睡眠函数 / Sleep

## 中文题目

请你编写一个异步函数，它接收一个正整数参数 `millis` ，并休眠 `millis` 毫秒。要求此函数可以解析任何值。

**请注意**，实际睡眠持续时间与 `millis` 之间的微小偏差是可以接受的。

**示例 1：**

```
输入：millis = 100
输出：100
解释：
在 100ms 后此异步函数执行完时返回一个 Promise 对象
let t = Date.now();
sleep(100).then(() => {
  console.log(Date.now() - t); // 100
});
```

**示例 2：**

```
输入：millis = 200
输出：200
解释：在 200ms 后函数执行完时返回一个 Promise 对象
```

**提示：**

- `1 <= millis <= 1000`

## English Statement

Given a positive integer `millis`, write an asynchronous function that sleeps for `millis` milliseconds. It can resolve any value.

**Note** that *minor* deviation from `millis` in the actual sleep duration is acceptable.

**Example 1:**

```
Input: millis = 100
Output: 100
Explanation: It should return a promise that resolves after 100ms.
let t = Date.now();
sleep(100).then(() => {
  console.log(Date.now() - t); // 100
});
```

**Example 2:**

```
Input: millis = 200
Output: 200
Explanation: It should return a promise that resolves after 200ms.
```

**Constraints:**

- `1 <= millis <= 1000`

## Hints

- In Javascript, you can execute code after some delay with the setTimeout(fn, sleepTime) function.
- An async function is defined as function which returns a Promise.
- To create a Promise, you can code new Promise((resolve, reject) => {}). When you want the function to return a value, code resolve(value) inside the callback.

## Similar Questions

- [有时间限制的 Promise 对象](https://leetcode.cn/problems/promise-time-limit/) (Medium)
- [Promise 对象池](https://leetcode.cn/problems/promise-pool/) (Medium)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
