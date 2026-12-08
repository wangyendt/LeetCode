---
id: "2695"
slug: "array-wrapper"
difficulty: "Easy"
category: "JavaScript"
tags: []
ac_rate: 83.17189870463298
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/array-wrapper/"
leetcode_com_url: "https://leetcode.com/problems/array-wrapper/"
---

# 2695. 包装数组 / Array Wrapper

## 中文题目

创建一个名为 `ArrayWrapper` 的类，它在其构造函数中接受一个整数数组作为参数。该类应具有以下两个特性：

- 当使用 `+` 运算符将两个该类的实例相加时，结果值为两个数组中所有元素的总和。
- 当在实例上调用 `String()` 函数时，它将返回一个由逗号分隔的括在方括号中的字符串。例如，`[1,2,3]` 。

**示例 1：**

```
输入：nums = [[1,2],[3,4]], operation = "Add"
输出：10
解释：
const obj1 = new ArrayWrapper([1,2]);
const obj2 = new ArrayWrapper([3,4]);
obj1 + obj2; // 10
```

**示例 2：**

```
输入：nums = [[23,98,42,70]], operation = "String"
输出："[23,98,42,70]"
解释：
const obj = new ArrayWrapper([23,98,42,70]);
String(obj); // "[23,98,42,70]"
```

**示例 3：**

```
输入：nums = [[],[]], operation = "Add"
输出：0
解释：
const obj1 = new ArrayWrapper([]);
const obj2 = new ArrayWrapper([]);
obj1 + obj2; // 0
```

**提示：**

- `0 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`
- `注意：nums 是传递给构造函数的数组。`

## English Statement

Create a class `ArrayWrapper` that accepts an array of integers in its constructor. This class should have two features:

- When two instances of this class are added together with the `+` operator, the resulting value is the sum of all the elements in both arrays.
- When the `String()` function is called on the instance, it will return a comma separated string surrounded by brackets. For example, `[1,2,3]`.

**Example 1:**

```
Input: nums = [[1,2],[3,4]], operation = "Add"
Output: 10
Explanation:
const obj1 = new ArrayWrapper([1,2]);
const obj2 = new ArrayWrapper([3,4]);
obj1 + obj2; // 10
```

**Example 2:**

```
Input: nums = [[23,98,42,70]], operation = "String"
Output: "[23,98,42,70]"
Explanation:
const obj = new ArrayWrapper([23,98,42,70]);
String(obj); // "[23,98,42,70]"
```

**Example 3:**

```
Input: nums = [[],[]], operation = "Add"
Output: 0
Explanation:
const obj1 = new ArrayWrapper([]);
const obj2 = new ArrayWrapper([]);
obj1 + obj2; // 0
```

**Constraints:**

- `0 <= nums.length <= 1000`
- `0 <= nums[i] <= 1000`
- `Note: nums is the array passed to the constructor`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
