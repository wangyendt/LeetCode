---
id: "2626"
slug: "array-reduce-transformation"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 79.90130103185285
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/array-reduce-transformation/"
leetcode_com_url: "https://leetcode.com/problems/array-reduce-transformation/"
---

# 2626. 数组归约运算 / Array Reduce Transformation

## 中文题目

给定一个整数数组 `nums`、一个 reducer 函数 `fn` 和一个初始值 `init`，返回通过依次对数组的每个元素执行 `fn` 函数得到的最终结果。

通过以下操作实现这个结果：`val = fn(init, nums[0])，val = fn(val, nums[1])，val = fn(val, nums[2])，...` 直到处理数组中的每个元素。然后返回 `val` 的最终值。

如果数组的长度为 0，则函数应返回 `init`。

请你在不使用内置数组方法的 `Array.reduce` 前提下解决这个问题。

**示例 1：**

```
输入：
nums = [1,2,3,4]
fn = function sum(accum, curr) { return accum + curr; }
init = 0
输出：10
解释：
初始值为 init=0 。
(0) + nums[0] = 1
(1) + nums[1] = 3
(3) + nums[2] = 6
(6) + nums[3] = 10
Val 最终值为 10。
```

**示例 2：**

```
输入： 
nums = [1,2,3,4]
fn = function sum(accum, curr) { return accum + curr * curr; }
init = 100
输出：130
解释：
初始值为 init=100 。
(100) + nums[0]^2 = 101
(101) + nums[1]^2 = 105
(105) + nums[2]^2 = 114
(114) + nums[3]^2 = 130
Val 最终值为 130。
```

**示例3:**

```
输入： 
nums = []
fn = function sum(accum, curr) { return 0; }
init = 25
输出：25
解释：这是一个空数组，所以返回 init 。
```

**提示：**

- `0 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`
- `0 <= init <= 1000`

## English Statement

Given an integer array `nums`, a reducer function `fn`, and an initial value `init`, return the final result obtained by executing the `fn` function on each element of the array, sequentially, passing in the return value from the calculation on the preceding element.

This result is achieved through the following operations: `val = fn(init, nums[0]), val = fn(val, nums[1]), val = fn(val, nums[2]), ...` until every element in the array has been processed. The ultimate value of `val` is then returned.

If the length of the array is 0, the function should return `init`.

Please solve it without using the built-in `Array.reduce` method.

**Example 1:**

```
Input: 
nums = [1,2,3,4]
fn = function sum(accum, curr) { return accum + curr; }
init = 0
Output: 10
Explanation:
initially, the value is init=0.
(0) + nums[0] = 1
(1) + nums[1] = 3
(3) + nums[2] = 6
(6) + nums[3] = 10
The final answer is 10.
```

**Example 2:**

```
Input: 
nums = [1,2,3,4]
fn = function sum(accum, curr) { return accum + curr * curr; }
init = 100
Output: 130
Explanation:
initially, the value is init=100.
(100) + nums[0] * nums[0] = 101
(101) + nums[1] * nums[1] = 105
(105) + nums[2] * nums[2] = 114
(114) + nums[3] * nums[3] = 130
The final answer is 130.
```

**Example 3:**

```
Input: 
nums = []
fn = function sum(accum, curr) { return 0; }
init = 25
Output: 25
Explanation: For empty arrays, the answer is always init.
```

**Constraints:**

- `0 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`
- `0 <= init <= 1000`

## Hints

- Declare a variable "res" and set it it equal to the initial value.
- Loop over each value in the array and set "res" = fn(res, arr\[i\]).

## Similar Questions

- [分组](https://leetcode.cn/problems/group-by/) (Medium)
- [过滤数组中的元素](https://leetcode.cn/problems/filter-elements-from-array/) (Easy)
- [转换数组中的每个元素](https://leetcode.cn/problems/apply-transform-over-each-element-in-array/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
