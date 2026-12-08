---
id: "2705"
slug: "compact-object"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 64.67073024979085
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/compact-object/"
leetcode_com_url: "https://leetcode.com/problems/compact-object/"
---

# 2705. 精简对象 / Compact Object

## 中文题目

现给定一个对象或数组 `obj`，返回一个 **精简对象** 。

**精简对象** 与原始对象相同，只是将包含 **假** 值的键移除。该操作适用于对象及其嵌套对象。数组被视为索引作为键的对象。当 `Boolean(value)` 返回 `false` 时，值被视为 **假** 值。

你可以假设 `obj` 是 `JSON.parse` 的输出结果。换句话说，它是有效的 JSON。

**示例 1：**

```
输入：obj = [null, 0, false, 1]
输出：[1]
解释：数组中的所有假值已被移除。
```

**示例 2：**

```
输入：obj = {"a": null, "b": [false, 1]}
输出：{"b": [1]}
解释：obj["a"] 和 obj["b"][0] 包含假值，因此被移除。
```

**示例 3：**

```
输入：obj = [null, 0, 5, [0], [false, 16]]
输出：[5, [], [16]]
解释：obj[0], obj[1], obj[3][0], 和 obj[4][0] 包含假值，因此被移除。
```

**提示：**

- `obj` 是一个有效的 JSON 对象
- `2 <= JSON.stringify(obj).length <= 106`

## English Statement

Given an object or array `obj`, return a **compact object**.

A **compact object** is the same as the original object, except with keys containing **falsy** values removed. This operation applies to the object and any nested objects. Arrays are considered objects where the indices are keys. A value is considered **falsy** when `Boolean(value)` returns `false`.

You may assume the `obj` is the output of `JSON.parse`. In other words, it is valid JSON.

**Example 1:**

```
Input: obj = [null, 0, false, 1]
Output: [1]
Explanation: All falsy values have been removed from the array.
```

**Example 2:**

```
Input: obj = {"a": null, "b": [false, 1]}
Output: {"b": [1]}
Explanation: obj["a"] and obj["b"][0] had falsy values and were removed.
```

**Example 3:**

```
Input: obj = [null, 0, 5, [0], [false, 16]]
Output: [5, [], [16]]
Explanation: obj[0], obj[1], obj[3][0], and obj[4][0] were falsy and removed.
```

**Constraints:**

- `obj` is a valid JSON object
- `2 <= JSON.stringify(obj).length <= 106`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
