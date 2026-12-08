---
id: "2625"
slug: "flatten-deeply-nested-array"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 57.378415120817436
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/flatten-deeply-nested-array/"
leetcode_com_url: "https://leetcode.com/problems/flatten-deeply-nested-array/"
---

# 2625. 扁平化嵌套数组 / Flatten Deeply Nested Array

## 中文题目

请你编写一个函数，它接收一个 **多维数组** `arr` 和它的深度 `n` ，并返回该数组的 **扁平化** 后的结果。

**多维数组** 是一种包含整数或其他 **多维数组** 的递归数据结构。

数组 **扁平化** 是对数组的一种操作，定义是将原数组部分或全部子数组删除，并替换为该子数组中的实际元素。只有当嵌套的数组深度小于 `n` 时，才应该执行扁平化操作。第一层数组中元素的深度被认为是 0。

请在没有使用内置方法 `Array.flat` 的前提下解决这个问题。

**示例 1：**

```
输入
arr = [1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 0
输出
[1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]

解释
传递深度 n=0 的多维数组将始终得到原始数组。这是因为子数组(0)的最小可能的深度不小于 n = 0。因此，任何子数组都不应该被平面化。
```

**示例 2：**

```
输入
arr = [1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 1
输出
[1, 2, 3, 4, 5, 6, 7, 8, [9, 10, 11], 12, 13, 14, 15]

解释
以 4 、7 和 13 开头的子数组都被扁平化了，这是因为它们的深度为 0， 而 0 小于 1。然而 [9,10,11] 其深度为 1，所以未被扁平化。
```

**示例 3：**

```
输入
arr = [[1, 2, 3], [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 2
输出
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

解释
所有子数组的最大深度都为 1。因此，它们都被扁平化了。
```

**提示：**

- `0 <= arr 的元素个数 <= 105`
- `0 <= arr 的子数组个数 <= 105`
- `maxDepth <= 1000`
- `-1000 <= each number <= 1000`
- `0 <= n <= 1000`

## English Statement

Given a **multi-dimensional** array `arr` and a depth `n`, return a **flattened** version of that array.

A **multi-dimensional** array is a recursive data structure that contains integers or other **multi-dimensional** arrays.

A **flattened** array is a version of that array with some or all of the sub-arrays removed and replaced with the actual elements in that sub-array. This flattening operation should only be done if the current depth of nesting is less than `n`. The depth of the elements in the first array are considered to be `0`.

Please solve it without the built-in `Array.flat` method.

**Example 1:**

```
Input
arr = [1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 0
Output
[1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]

Explanation
Passing a depth of n=0 will always result in the original array. This is because the smallest possible depth of a subarray (0) is not less than n=0. Thus, no subarray should be flattened. 
```

**Example 2:**

```
Input
arr = [1, 2, 3, [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 1
Output
[1, 2, 3, 4, 5, 6, 7, 8, [9, 10, 11], 12, 13, 14, 15]

Explanation
The subarrays starting with 4, 7, and 13 are all flattened. This is because their depth of 0 is less than 1. However [9, 10, 11] remains unflattened because its depth is 1.
```

**Example 3:**

```
Input
arr = [[1, 2, 3], [4, 5, 6], [7, 8, [9, 10, 11], 12], [13, 14, 15]]
n = 2
Output
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

Explanation
The maximum depth of any subarray is 1. Thus, all of them are flattened.
```

**Constraints:**

- `0 <= count of numbers in arr <= 105`
- `0 <= count of subarrays in arr <= 105`
- `maxDepth <= 1000`
- `-1000 <= each number <= 1000`
- `0 <= n <= 1000`

## Hints

- Write a recursive function that keeps track of the current depth.
- if the current depth >= the maximum depth, always just push the value to the returned array. Otherwise recursively call flat on the array.

## Similar Questions

- [完全相等的 JSON 对象](https://leetcode.cn/problems/json-deep-equal/) (Medium)
- [将对象转换为 JSON 字符串](https://leetcode.cn/problems/convert-object-to-json-string/) (Medium)
- [嵌套数组生成器](https://leetcode.cn/problems/nested-array-generator/) (Medium)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
