---
id: "2631"
slug: "group-by"
difficulty: "Medium"
category: "JavaScript"
tags: []
ac_rate: 79.84136196556393
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/group-by/"
leetcode_com_url: "https://leetcode.com/problems/group-by/"
---

# 2631. 分组 / Group By

## 中文题目

请你编写一段可应用于所有数组的代码，使任何数组调用 `array. groupBy(fn)` 方法时，它返回对该数组 **分组后** 的结果。

数组 **分组** 是一个对象，其中的每个键都是 `fn(arr[i])` 的输出的一个数组，该数组中含有原数组中具有该键的所有项。

提供的回调函数 `fn` 将接受数组中的项并返回一个字符串类型的键。

每个值列表的顺序应该与元素在数组中出现的顺序相同。任何顺序的键都是可以接受的。

请在不使用 lodash 的 `_.groupBy` 函数的前提下解决这个问题。

**示例 1：**

```
输入：
array = [
  {"id":"1"},
  {"id":"1"},
  {"id":"2"}
], 
fn = function (item) { 
  return item.id; 
}
输出：
{ 
  "1": [{"id": "1"}, {"id": "1"}],   
  "2": [{"id": "2"}] 
}
解释：
输出来自函数 array.groupBy(fn)。
分组选择方法是从数组中的每个项中获取 "id" 。
有两个 "id" 为 1 的对象。所以将这两个对象都放在第一个数组中。
有一个 "id" 为 2 的对象。所以该对象被放到第二个数组中。
```

**示例 2：**

```
输入：
array = [
  [1, 2, 3],
  [1, 3, 5],
  [1, 5, 9]
]
fn = function (list) { 
  return String(list[0]); 
}
输出：
{ 
  "1": [[1, 2, 3], [1, 3, 5], [1, 5, 9]] 
}
解释：
数组可以是任何类型的。在本例中，分组选择方法是将键定义为数组中的第一个元素。
所有数组的第一个元素都是1，所以它们被组合在一起。
{
  "1": [[1, 2, 3], [1, 3, 5], [1, 5, 9]]
}
```

**示例 3：**

```
输出：
array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
fn = function (n) { 
  return String(n > 5);
}
输入：
{
  "true": [6, 7, 8, 9, 10],
  "false": [1, 2, 3, 4, 5]
}
解释：
分组选择方法是根据每个数字是否大于 5 来分割数组。
```

**提示：**

- `0 <= array.length <= 105`
- `fn 返回一个字符串`

## English Statement

Write code that enhances all arrays such that you can call the `array.groupBy(fn)` method on any array and it will return a **grouped** version of the array.

A **grouped** array is an object where each key is the output of `fn(arr[i])` and each value is an array containing all items in the original array which generate that key.

The provided callback `fn` will accept an item in the array and return a string key.

The order of each value list should be the order the items appear in the array. Any order of keys is acceptable.

Please solve it without lodash's `_.groupBy` function.

**Example 1:**

```
Input: 
array = [
  {"id":"1"},
  {"id":"1"},
  {"id":"2"}
], 
fn = function (item) { 
  return item.id; 
}
Output: 
{ 
  "1": [{"id": "1"}, {"id": "1"}],   
  "2": [{"id": "2"}] 
}
Explanation:
Output is from array.groupBy(fn).
The selector function gets the "id" out of each item in the array.
There are two objects with an "id" of 1. Both of those objects are put in the first array.
There is one object with an "id" of 2. That object is put in the second array.
```

**Example 2:**

```
Input: 
array = [
  [1, 2, 3],
  [1, 3, 5],
  [1, 5, 9]
]
fn = function (list) { 
  return String(list[0]); 
}
Output: 
{ 
  "1": [[1, 2, 3], [1, 3, 5], [1, 5, 9]] 
}
Explanation:
The array can be of any type. In this case, the selector function defines the key as being the first element in the array. 
All the arrays have 1 as their first element so they are grouped together.
{
  "1": [[1, 2, 3], [1, 3, 5], [1, 5, 9]]
}
```

**Example 3:**

```
Input: 
array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
fn = function (n) { 
  return String(n > 5);
}
Output:
{
  "true": [6, 7, 8, 9, 10],
  "false": [1, 2, 3, 4, 5]
}
Explanation:
The selector function splits the array by whether each number is greater than 5.
```

**Constraints:**

- `0 <= array.length <= 105`
- `fn` returns a string

## Hints

- First declare an object that will eventually be returned.
- Iterate of each element in the array. You can access the array with the "this" keyword.
- The key is fn(arr\[i\]). If the key already exists on the object, set the value to be an empty array. Then push the value onto the array at the key.

## Similar Questions

- [过滤数组中的元素](https://leetcode.cn/problems/filter-elements-from-array/) (Easy)
- [转换数组中的每个元素](https://leetcode.cn/problems/apply-transform-over-each-element-in-array/) (Easy)
- [蜗牛排序](https://leetcode.cn/problems/snail-traversal/) (Medium)
- [数组归约运算](https://leetcode.cn/problems/array-reduce-transformation/) (Easy)
- [数组的上界](https://leetcode.cn/problems/array-upper-bound/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
