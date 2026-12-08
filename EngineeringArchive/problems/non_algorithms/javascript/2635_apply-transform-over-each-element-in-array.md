---
id: "2635"
slug: "apply-transform-over-each-element-in-array"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 81.21551799632192
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apply-transform-over-each-element-in-array/"
leetcode_com_url: "https://leetcode.com/problems/apply-transform-over-each-element-in-array/"
---

# 2635. 转换数组中的每个元素 / Apply Transform Over Each Element in Array

## 中文题目

编写一个函数，这个函数接收一个整数数组 `arr` 和一个映射函数 `fn` ，通过该映射函数返回一个新的数组。

返回数组的创建语句应为 `returnedArray[i] = fn(arr[i], i)` 。

请你在不使用内置方法 `Array.map` 的前提下解决这个问题。

**示例 1:**

```
输入：arr = [1,2,3], fn = function plusone(n) { return n + 1; }
输出：[2,3,4]
解释： 
const newArray = map(arr, plusone); // [2,3,4]
此映射函数返回值是将数组中每个元素的值加 1。
```

**示例** **2:**

```
输入：arr = [1,2,3], fn = function plusI(n, i) { return n + i; }
输出：[1,3,5]
解释：此映射函数返回值根据输入数组索引增加每个值。
```

**示例 3:**

```
输入：arr = [10,20,30], fn = function constant() { return 42; }
输出：[42,42,42]
解释：此映射函数返回值恒为 42。
```

**提示：**

- `0 <= arr.length <= 1000`
- `-109 <= arr[i] <= 109`
- `fn` 返回一个整数。

​​​​​​

## English Statement

Given an integer array `arr` and a mapping function `fn`, return a new array with a transformation applied to each element.

The returned array should be created such that `returnedArray[i] = fn(arr[i], i)`.

Please solve it without the built-in `Array.map` method.

**Example 1:**

```
Input: arr = [1,2,3], fn = function plusone(n) { return n + 1; }
Output: [2,3,4]
Explanation:
const newArray = map(arr, plusone); // [2,3,4]
The function increases each value in the array by one. 
```

**Example 2:**

```
Input: arr = [1,2,3], fn = function plusI(n, i) { return n + i; }
Output: [1,3,5]
Explanation: The function increases each value by the index it resides in.
```

**Example 3:**

```
Input: arr = [10,20,30], fn = function constant() { return 42; }
Output: [42,42,42]
Explanation: The function always returns 42.
```

**Constraints:**

- `0 <= arr.length <= 1000`
- `-109 <= arr[i] <= 109`
- `fn` returns an integer.

## Hints

- Start by creating an array that will eventually be returned.
- Loop over each element in the passed array. Push fn(arr\[i\], i) to the returned array.

## Similar Questions

- [分组](https://leetcode.cn/problems/group-by/) (Medium)
- [过滤数组中的元素](https://leetcode.cn/problems/filter-elements-from-array/) (Easy)
- [数组归约运算](https://leetcode.cn/problems/array-reduce-transformation/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
