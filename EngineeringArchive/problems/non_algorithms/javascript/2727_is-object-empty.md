---
id: "2727"
slug: "is-object-empty"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 76.83872319620032
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/is-object-empty/"
leetcode_com_url: "https://leetcode.com/problems/is-object-empty/"
---

# 2727. 判断对象是否为空 / Is Object Empty

## 中文题目

给定一个对象或数组，判断它是否为空。

- 一个空对象不包含任何键值对。
- 一个空数组不包含任何元素。

你可以假设对象或数组是通过 `JSON.parse` 解析得到的。

**示例 1：**

```
输入：obj = {"x": 5, "y": 42}
输出：false
解释：这个对象有两个键值对，所以它不为空。
```

**示例 2：**

```
输入：obj = {}
输出：true
解释：这个对象没有任何键值对，所以它为空。
```

**示例 3：**

```
输入：obj = [null, false, 0]
输出：false
解释：这个数组有 3 个元素，所以它不为空。
```

**提示：**

- `obj` 是一个有效的 JSON 对象或数组
- `2 <= JSON.stringify(obj).length <= 105`

**你可以在 O(1) 时间复杂度内解决这个问题吗？**

## English Statement

Given an object or an array, return if it is empty.

- An empty object contains no key-value pairs.
- An empty array contains no elements.

You may assume the object or array is the output of `JSON.parse`.

**Example 1:**

```
Input: obj = {"x": 5, "y": 42}
Output: false
Explanation: The object has 2 key-value pairs so it is not empty.
```

**Example 2:**

```
Input: obj = {}
Output: true
Explanation: The object doesn't have any key-value pairs so it is empty.
```

**Example 3:**

```
Input: obj = [null, false, 0]
Output: false
Explanation: The array has 3 elements so it is not empty.
```

**Constraints:**

- `obj` is a valid JSON object or array
- `2 <= JSON.stringify(obj).length <= 105`

**Can you solve it in O(1) time?**

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
