---
id: "2634"
slug: "filter-elements-from-array"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 77.8252427184466
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/filter-elements-from-array/"
leetcode_com_url: "https://leetcode.com/problems/filter-elements-from-array/"
---

# 2634. 过滤数组中的元素 / Filter Elements from Array

## 中文题目

给定一个整数数组 `arr` 和一个过滤函数 `fn`，并返回一个过滤后的数组 `filteredArr` 。

`fn` 函数接受一个或两个参数：

- `arr[i]` - `arr` 中的数字
- `i` - `arr[i]` 的索引

`filteredArr` 应该只包含使表达式 `fn(arr[i], i)` 的值为 **真值** 的 `arr` 中的元素。**真值** 是指 `Boolean(value)` 返回参数为 `true` 的值。

请在不使用内置的 `Array.filter` 方法的情况下解决该问题。

**示例 1：**

```
输入：arr = [0,10,20,30], fn = function greaterThan10(n) { return n > 10; }
输出： [20,30]
解释：
const newArray = filter(arr, fn); // [20, 30]
过滤函数过滤掉不大于 10 的值
```

**示例 2：**

```
输入：arr = [1,2,3], fn = function firstIndex(n, i) { return i === 0; }
输出：[1]
解释：
过滤函数 fn 也可以接受每个元素的索引
在这种情况下，过滤函数删除索引不为 0 的元素
```

**示例 3：**

```
输入：arr = [-2,-1,0,1,2], fn = function plusOne(n) { return n + 1 }
输出：[-2,0,1,2]
解释：
像 0 这样的假值应被过滤掉
```

**提示：**

- `0 <= arr.length <= 1000`
- `-109 <= arr[i] <= 109`

## English Statement

Given an integer array `arr` and a filtering function `fn`, return a filtered array `filteredArr`.

The `fn` function takes one or two arguments:

- `arr[i]` - number from the `arr`
- `i` - index of `arr[i]`

`filteredArr` should only contain the elements from the `arr` for which the expression `fn(arr[i], i)` evaluates to a **truthy** value. A **truthy** value is a value where `Boolean(value)` returns `true`.

Please solve it without the built-in `Array.filter` method.

**Example 1:**

```
Input: arr = [0,10,20,30], fn = function greaterThan10(n) { return n > 10; }
Output: [20,30]
Explanation:
const newArray = filter(arr, fn); // [20, 30]
The function filters out values that are not greater than 10
```

**Example 2:**

```
Input: arr = [1,2,3], fn = function firstIndex(n, i) { return i === 0; }
Output: [1]
Explanation:
fn can also accept the index of each element
In this case, the function removes elements not at index 0
```

**Example 3:**

```
Input: arr = [-2,-1,0,1,2], fn = function plusOne(n) { return n + 1 }
Output: [-2,0,1,2]
Explanation:
Falsey values such as 0 should be filtered out
```

**Constraints:**

- `0 <= arr.length <= 1000`
- `-109 <= arr[i] <= 109`

## Hints

- Start by declaring a new array which will eventually be returned.
- In Javascript, there is the concept of "truthiness" and "falsiness". Values such as 0, undefined, null, and false are falsy. Most values are truthy: 1, {}, \[\], true, etc. In Javascript, the contents of if-statements don't need to be booleans. You can say "if (\[1,2,3\]) {}", and it's equivalent to saying 'if (true) {}".
- Loop over each element in the array. If fn(arr\[i\], i) is truthy, push it to the array.

## Similar Questions

- [分组](https://leetcode.cn/problems/group-by/) (Medium)
- [转换数组中的每个元素](https://leetcode.cn/problems/apply-transform-over-each-element-in-array/) (Easy)
- [数组归约运算](https://leetcode.cn/problems/array-reduce-transformation/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
