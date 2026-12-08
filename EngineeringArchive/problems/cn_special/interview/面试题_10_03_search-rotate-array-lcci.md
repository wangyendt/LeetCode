---
id: "面试题 10.03"
slug: "search-rotate-array-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","binary-search"]
ac_rate: 37.76391711128256
likes: 142
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/search-rotate-array-lcci/"
leetcode_com_url: "https://leetcode.com/problems/search-rotate-array-lcci/"
---

# 面试题 10.03. 搜索旋转数组 / Search Rotate Array LCCI

## 中文题目

搜索旋转数组。给定一个排序后的数组，包含n个整数，但这个数组已被旋转过很多次了，次数不详。请编写代码找出数组中的某个元素，假设数组元素原先是按升序排列的。若有多个相同元素，返回索引值最小的一个。

**示例 1：**

```
 输入：arr = [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14], target = 5
 输出：8（元素5在该数组中的索引）
```

**示例 2：**

```
 输入：arr = [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14], target = 11
 输出：-1 （没有找到）
```

**提示:**

1. arr 长度范围在\[1, 1000000\]之间

## English Statement

Given a sorted array of n integers that has been rotated an unknown number of times, write code to find an element in the array. You may assume that the array was originally sorted in increasing order. If there are more than one target elements in the array, return the smallest index.

**Example1:**

```
 Input: arr = [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14], target = 5
 Output: 8 (the index of 5 in the array)
```

**Example2:**

```
 Input: arr = [15, 16, 19, 20, 25, 1, 3, 4, 5, 7, 10, 14], target = 11
 Output: -1 (not found)
```

**Note:**

1. `1 <= arr.length <= 1000000`

## Hints

- 你能为此改进二分查找吗？
- 该算法的运行时间是什么？如果数组有重复，会发生什么？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def search(self, arr: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int search(vector<int>& arr, int target) {
        
    }
};
```
