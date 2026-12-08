---
id: "2637"
slug: "promise-time-limit"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 71.05241571651219
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/promise-time-limit/"
leetcode_com_url: "https://leetcode.com/problems/promise-time-limit/"
---

# 2637. 有时间限制的 Promise 对象 / Promise Time Limit

## 中文题目

请你编写一个函数，它接受一个异步函数 `fn` 和一个以毫秒为单位的时间 `t`。它应根据限时函数返回一个有 **限时** 效果的函数。函数 `fn` 接受提供给 **限时** 函数的参数。

**限时** 函数应遵循以下规则：

- 如果 `fn` 在 `t` 毫秒的时间限制内完成，**限时** 函数应返回结果。
- 如果 `fn` 的执行超过时间限制，**限时** 函数应拒绝并返回字符串 `"Time Limit Exceeded"` 。

**示例 1：**

```
输入：
fn = async (n) => { 
  await new Promise(res => setTimeout(res, 100)); 
  return n * n; 
}
inputs = [5]
t = 50
输出：{"rejected":"Time Limit Exceeded","time":50}
解释：
const limited = timeLimit(fn, t)
const start = performance.now()
let result;
try {
   const res = await limited(...inputs)
   result = {"resolved": res, "time": Math.floor(performance.now() - start)};
} catch (err) {
   result = {"rejected": err, "time": Math.floor(performance.now() - start)};
}
console.log(result) // 输出结果

提供的函数设置在 100ms 后执行完成，但是设置的超时时间为 50ms，所以在 t=50ms 时拒绝因为达到了超时时间。
```

**示例 2：**

```
输入：
fn = async (n) => { 
  await new Promise(res => setTimeout(res, 100)); 
  return n * n; 
}
inputs = [5]
t = 150
输出：{"resolved":25,"time":100}
解释：
在 t=100ms 时执行 5*5=25 ，没有达到超时时间。
```

**示例 3：**

```
输入：
fn = async (a, b) => { 
  await new Promise(res => setTimeout(res, 120)); 
  return a + b; 
}
inputs = [5,10]
t = 150
输出：{"resolved":15,"time":120}
解释：
在 t=120ms 时执行 5+10=15，没有达到超时时间。
```

**示例 4：**

```
输入：
fn = async () => { 
  throw "Error";
}
inputs = []
t = 1000
输出：{"rejected":"Error","time":0}
解释：
此函数始终丢出 Error
```

**提示：**

- `0 <= inputs.length <= 10`
- `0 <= t <= 1000`
- `fn` 返回一个 Promise 对象

## English Statement

Given an asynchronous function `fn` and a time `t` in milliseconds, return a new **time limited** version of the input function. `fn` takes arguments provided to the **time limited** function.

The **time limited** function should follow these rules:

- If the `fn` completes within the time limit of `t` milliseconds, the **time limited** function should resolve with the result.
- If the execution of the `fn` exceeds the time limit, the **time limited** function should reject with the string `"Time Limit Exceeded"`.

**Example 1:**

```
Input: 
fn = async (n) => { 
  await new Promise(res => setTimeout(res, 100)); 
  return n * n; 
}
inputs = [5]
t = 50
Output: {"rejected":"Time Limit Exceeded","time":50}
Explanation:
const limited = timeLimit(fn, t)
const start = performance.now()
let result;
try {
   const res = await limited(...inputs)
   result = {"resolved": res, "time": Math.floor(performance.now() - start)};
} catch (err) {
   result = {"rejected": err, "time": Math.floor(performance.now() - start)};
}
console.log(result) // Output

The provided function is set to resolve after 100ms. However, the time limit is set to 50ms. It rejects at t=50ms because the time limit was reached.
```

**Example 2:**

```
Input: 
fn = async (n) => { 
  await new Promise(res => setTimeout(res, 100)); 
  return n * n; 
}
inputs = [5]
t = 150
Output: {"resolved":25,"time":100}
Explanation:
The function resolved 5 * 5 = 25 at t=100ms. The time limit is never reached.
```

**Example 3:**

```
Input: 
fn = async (a, b) => { 
  await new Promise(res => setTimeout(res, 120)); 
  return a + b; 
}
inputs = [5,10]
t = 150
Output: {"resolved":15,"time":120}
Explanation:
​​​​The function resolved 5 + 10 = 15 at t=120ms. The time limit is never reached.
```

**Example 4:**

```
Input: 
fn = async () => { 
  throw "Error";
}
inputs = []
t = 1000
Output: {"rejected":"Error","time":0}
Explanation:
The function immediately throws an error.
```

**Constraints:**

- `0 <= inputs.length <= 10`
- `0 <= t <= 1000`
- `fn` returns a promise

## Hints

- You can return a copy of a function with: function outerFunction(fn) { return function innerFunction(...params) { return fn(...params); }; }
- Inside the inner function, you will need to return a new Promise.
- You can create a new promise like: new Promise((resolve, reject) => {}).
- You can execute code with a delay with "setTimeout(fn, delay)"
- To reject a promise after a delay, "setTimeout(() => reject('err'), delay)"
- You can resolve and reject when the passed promise resolves or rejects with: "fn(...params).then(resolve).catch(reject)"

## Similar Questions

- [睡眠函数](https://leetcode.cn/problems/sleep/) (Easy)
- [函数防抖](https://leetcode.cn/problems/debounce/) (Medium)
- [Promise 对象池](https://leetcode.cn/problems/promise-pool/) (Medium)
- [有时间限制的缓存](https://leetcode.cn/problems/cache-with-time-limit/) (Medium)
- [节流](https://leetcode.cn/problems/throttle/) (Medium)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
