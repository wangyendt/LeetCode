---
id: "2677"
slug: "chunk-array"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 77.85152586393478
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/chunk-array/"
leetcode_com_url: "https://leetcode.com/problems/chunk-array/"
---

# 2677. 分块数组 / Chunk Array

## 中文题目

给定一个数组 `arr` 和一个块大小 `size` ，返回一个 **分块** 的数组。

**分块** 的数组包含了 `arr` 中的原始元素，但是每个子数组的长度都是 `size` 。如果 `arr.length` 不能被 `size` 整除，那么最后一个子数组的长度可能小于 `size` 。

你可以假设该数组是 `JSON.parse` 的输出结果。换句话说，它是有效的JSON。

请你在不使用 lodash 的函数 `_.chunk` 的情况下解决这个问题。

**示例 1：**

```
输入：arr = [1,2,3,4,5], size = 1
输出：[[1],[2],[3],[4],[5]]
解释：数组 arr 被分割成了每个只有一个元素的子数组。
```

**示例 2：**

```
输入：arr = [1,9,6,3,2], size = 3
输出：[[1,9,6],[3,2]]
解释：数组 arr 被分割成了每个有三个元素的子数组。然而，第二个子数组只有两个元素。
```

**示例 3：**

```
输入：arr = [8,5,3,2,6], size = 6
输出：[[8,5,3,2,6]]
解释：size 大于 arr.length ，因此所有元素都在第一个子数组中。
```

**示例 4：**

```
输入：arr = [], size = 1
输出：[]
解释：没有元素需要分块，因此返回一个空数组。
```

**提示：**

- `arr` 是一个合法 JSON 数组。
- `2 <= JSON.stringify(arr).length <= 105`
- `1 <= size <= arr.length + 1`

## English Statement

Given an array `arr` and a chunk size `size`, return a **chunked** array.

A **chunked** array contains the original elements in `arr`, but consists of subarrays each of length `size`. The length of the last subarray may be less than `size` if `arr.length` is not evenly divisible by `size`.

Please solve it without using lodash's `_.chunk` function.

**Example 1:**

```
Input: arr = [1,2,3,4,5], size = 1
Output: [[1],[2],[3],[4],[5]]
Explanation: The arr has been split into subarrays each with 1 element.
```

**Example 2:**

```
Input: arr = [1,9,6,3,2], size = 3
Output: [[1,9,6],[3,2]]
Explanation: The arr has been split into subarrays with 3 elements. However, only two elements are left for the 2nd subarray.
```

**Example 3:**

```
Input: arr = [8,5,3,2,6], size = 6
Output: [[8,5,3,2,6]]
Explanation: Size is greater than arr.length thus all elements are in the first subarray.
```

**Example 4:**

```
Input: arr = [], size = 1
Output: []
Explanation: There are no elements to be chunked so an empty array is returned.
```

**Constraints:**

- `arr` is a valid JSON array
- `2 <= JSON.stringify(arr).length <= 105`
- `1 <= size <= arr.length + 1`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
