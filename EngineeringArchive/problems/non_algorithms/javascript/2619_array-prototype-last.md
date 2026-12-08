---
id: "2619"
slug: "array-prototype-last"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 69.83108741382543
likes: 47
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/array-prototype-last/"
leetcode_com_url: "https://leetcode.com/problems/array-prototype-last/"
---

# 2619. 数组原型对象的最后一个元素 / Array Prototype Last

## 中文题目

请你编写一段代码实现一个数组方法，使任何数组都可以调用 `array.last()` 方法，这个方法将返回数组最后一个元素。如果数组中没有元素，则返回 `-1` 。

你可以假设数组是 `JSON.parse` 的输出结果。

**示例 1 ：**

```
输入：nums = [null, {}, 3]
输出：3
解释：调用 nums.last() 后返回最后一个元素： 3。
```

**示例 2 ：**

```
输入：nums = []
输出：-1
解释：因为此数组没有元素，所以应该返回 -1。
```

**提示：**

- `arr` 是一个有效的 JSON 数组
- `0 <= arr.length <= 1000`

## English Statement

Write code that enhances all arrays such that you can call the `array.last()` method on any array and it will return the last element. If there are no elements in the array, it should return `-1`.

You may assume the array is the output of `JSON.parse`.

**Example 1:**

```
Input: nums = [null, {}, 3]
Output: 3
Explanation: Calling nums.last() should return the last element: 3.
```

**Example 2:**

```
Input: nums = []
Output: -1
Explanation: Because there are no elements, return -1.
```

**Constraints:**

- `arr` is a valid JSON array
- `0 <= arr.length <= 1000`

## Hints

- Inside the Array.prototype.last function body, you have access to the "this" keyword. "this" is equal to the contents of the array in this case.
- You can access elements in the array via this\[0\], this\[1\], etc. You can also access properties and method like this.length, this.forEach, etc.

## Similar Questions

- [蜗牛排序](https://leetcode.cn/problems/snail-traversal/) (Medium)
- [数组的上界](https://leetcode.cn/problems/array-upper-bound/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
