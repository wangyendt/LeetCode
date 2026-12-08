---
id: "2649"
slug: "nested-array-generator"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 77.9317697228145
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/nested-array-generator/"
leetcode_com_url: "https://leetcode.com/problems/nested-array-generator/"
---

# 2649. 嵌套数组生成器 / Nested Array Generator

## 中文题目

现给定一个整数的 **多维数组** ，请你返回一个生成器对象，按照 **中序遍历** 的顺序逐个生成整数。

**多维数组** 是一个递归数据结构，包含整数和其他 **多维数组**。

**中序遍历** 是从左到右遍历每个数组，在遇到任何整数时生成它，遇到任何数组时递归应用 **中序遍历** 。

**示例 1：**

```
输入：arr = [[[6]],[1,3],[]]
输出：[6,1,3]
解释：
const generator = inorderTraversal(arr);
generator.next().value; // 6
generator.next().value; // 1
generator.next().value; // 3
generator.next().done; // true
```

**示例 2：**

```
输入：arr = []
输出：[]
解释：输入的多维数组没有任何参数，所以生成器不需要生成任何值。
```

**提示：**

- `0 <= arr.flat().length <= 105`
- `0 <= arr.flat()[i] <= 105`
- `maxNestingDepth <= 105`

## English Statement

Given a **multi-dimensional array** of integers, return a generator object which yields integers in the same order as **inorder traversal**.

A **multi-dimensional array** is a recursive data structure that contains both integers and other **multi-dimensional arrays**.

**inorder traversal** iterates over each array from left to right, yielding any integers it encounters or applying **inorder traversal** to any arrays it encounters.

**Example 1:**

```
Input: arr = [[[6]],[1,3],[]]
Output: [6,1,3]
Explanation:
const generator = inorderTraversal(arr);
generator.next().value; // 6
generator.next().value; // 1
generator.next().value; // 3
generator.next().done; // true
```

**Example 2:**

```
Input: arr = []
Output: []
Explanation: There are no integers so the generator doesn't yield anything.
```

**Constraints:**

- `0 <= arr.flat().length <= 105`
- `0 <= arr.flat()[i] <= 105`
- `maxNestingDepth <= 105`

**Can you solve this without creating a new flattened version of the array?**

## Hints

- Generator functions can pass control to another generator function with "yield\*" syntax.
- Generator functions can recursively yield control to themselves.
- You don't need to worry about recursion depth for this problem.

## Similar Questions

- [扁平化嵌套数组](https://leetcode.cn/problems/flatten-deeply-nested-array/) (Medium)
- [生成斐波那契数列](https://leetcode.cn/problems/generate-fibonacci-sequence/) (Easy)
- [设计可取消函数](https://leetcode.cn/problems/design-cancellable-function/) (Hard)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
