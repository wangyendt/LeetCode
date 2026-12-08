---
id: "2726"
slug: "calculator-with-method-chaining"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 68.72050340849502
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/calculator-with-method-chaining/"
leetcode_com_url: "https://leetcode.com/problems/calculator-with-method-chaining/"
---

# 2726. 使用方法链的计算器 / Calculator with Method Chaining

## 中文题目

设计一个类 `Calculator` 。该类应提供加法、减法、乘法、除法和乘方等数学运算功能。同时，它还应支持连续操作的方法链式调用。`Calculator` 类的构造函数应接受一个数字作为 `result` 的初始值。

你的 `Calculator` 类应包含以下方法：

- `add` - 将给定的数字 `value` 与 `result` 相加，并返回更新后的 `Calculator` 对象。
- `subtract` - 从 `result` 中减去给定的数字 `value` ，并返回更新后的 `Calculator` 对象。
- `multiply` - 将 `result` 乘以给定的数字 `value` ，并返回更新后的 `Calculator` 对象。
- `divide` - 将 `result` 除以给定的数字 `value` ，并返回更新后的 `Calculator` 对象。如果传入的值为 `0` ，则抛出错误 `"Division by zero is not allowed"` 。
- `power` - 计算 `result` 的幂，指数为给定的数字 `value` ，并返回更新后的 `Calculator` 对象。（`result = result ^ value` ）
- `getResult` - 返回 `result` 的值。

结果与实际结果相差在 `10-5`<sup> </sup>范围内的解被认为是正确的。

**示例 1：**

```
输入：actions = ["Calculator", "add", "subtract", "getResult"], 
values = [10, 5, 7]
输出：8
解释：
new Calculator(10).add(5).subtract(7).getResult() // 10 + 5 - 7 = 8
```

**示例 2：**

```
输入：actions = ["Calculator", "multiply", "power", "getResult"], 
values = [2, 5, 2]
输出：100
解释：
new Calculator(2).multiply(5).power(2).getResult() // (2 * 5) ^ 2 = 100
```

**示例 3：**

```
输入：actions = ["Calculator", "divide", "getResult"], 
values = [20, 0]
输出："Division by zero is not allowed"
解释：
new Calculator(20).divide(0).getResult() // 20 / 0 

由于不能除以零，因此应抛出错误。
```

**提示：**

- `actions` 是一个有效的 JSON 字符串数组
- `values` 是一个有效的 JSON 字符串数组
- `2 <= actions.length <= 2 * 104`
- `1 <= values.length <= 2 * 104 - 1`
- `actions[i]` 是 "Calculator", "add", "subtract", "multiply", "divide", "power", 和 "getResult" 其中的元素
- 第一个操作总是 "Calculator"
- 最后一个操作总是 "getResult"

## English Statement

Design a `Calculator` class. The class should provide the mathematical operations of addition, subtraction, multiplication, division, and exponentiation. It should also allow consecutive operations to be performed using method chaining. The `Calculator` class constructor should accept a number which serves as the initial value of `result`.

Your `Calculator` class should have the following methods:

- `add` - This method adds the given number `value` to the `result` and returns the updated `Calculator`.
- `subtract` - This method subtracts the given number `value` from the `result` and returns the updated `Calculator`.
- `multiply` - This method multiplies the `result` by the given number `value` and returns the updated `Calculator`.
- `divide` - This method divides the `result` by the given number `value` and returns the updated `Calculator`. If the passed value is `0`, an error `"Division by zero is not allowed"` should be thrown.
- `power` - This method raises the `result` to the power of the given number `value` and returns the updated `Calculator`.
- `getResult` - This method returns the `result`.

Solutions within `10-5` of the actual result are considered correct.

**Example 1:**

```
Input: 
actions = ["Calculator", "add", "subtract", "getResult"], 
values = [10, 5, 7]
Output: 8
Explanation: 
new Calculator(10).add(5).subtract(7).getResult() // 10 + 5 - 7 = 8
```

**Example 2:**

```
Input: 
actions = ["Calculator", "multiply", "power", "getResult"], 
values = [2, 5, 2]
Output: 100
Explanation: 
new Calculator(2).multiply(5).power(2).getResult() // (2 * 5) ^ 2 = 100
```

**Example 3:**

```
Input: 
actions = ["Calculator", "divide", "getResult"], 
values = [20, 0]
Output: "Division by zero is not allowed"
Explanation: 
new Calculator(20).divide(0).getResult() // 20 / 0 

The error should be thrown because we cannot divide by zero.
```

**Constraints:**

- `actions` is a valid JSON array of strings
- `values` is a valid JSON array of numbers
- `2 <= actions.length <= 2 * 104`
- `1 <= values.length <= 2 * 104 - 1`
- `actions[i]` is one of "Calculator", "add", "subtract", "multiply", "divide", "power", and "getResult"
- First action is always "Calculator"
- Last action is always "getResult"

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
