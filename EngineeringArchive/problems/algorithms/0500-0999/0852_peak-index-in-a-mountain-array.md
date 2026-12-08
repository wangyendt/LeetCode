---
id: "852"
slug: "peak-index-in-a-mountain-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","ternary-search"]
ac_rate: 67.49021914987499
likes: 498
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/peak-index-in-a-mountain-array/"
leetcode_com_url: "https://leetcode.com/problems/peak-index-in-a-mountain-array/"
---

# 852. 山脉数组的峰顶索引 / Peak Index in a Mountain Array

## 中文题目

给定一个长度为 `n` 的整数 **山脉** 数组 `arr` ，其中的值递增到一个 **峰值元素** 然后递减。

返回峰值元素的下标。

你必须设计并实现时间复杂度为 `O(log(n))` 的解决方案。

**示例 1：**

```
输入：arr = [0,1,0]
输出：1
```

**示例 2：**

```
输入：arr = [0,2,1,0]
输出：1
```

**示例 3：**

```
输入：arr = [0,10,5,2]
输出：1
```

**提示：**

- `3 <= arr.length <= 105`
- `0 <= arr[i] <= 106`
- 题目数据 **保证** `arr` 是一个山脉数组

## English Statement

You are given an integer **mountain** array `arr` of length `n` where the values increase to a **peak element** and then decrease.

Return the index of the peak element.

Your task is to solve it in `O(log(n))` time complexity.

**Example 1:**

**Input:** arr = \[0,1,0\]

**Output:** 1

**Example 2:**

**Input:** arr = \[0,2,1,0\]

**Output:** 1

**Example 3:**

**Input:** arr = \[0,10,5,2\]

**Output:** 1

**Constraints:**

- `3 <= arr.length <= 105`
- `0 <= arr[i] <= 106`
- `arr` is **guaranteed** to be a mountain array.

## Hints

_No hints available._

## Similar Questions

- [寻找峰值](https://leetcode.cn/problems/find-peak-element/) (Medium)
- [山脉数组中查找目标值](https://leetcode.cn/problems/find-in-mountain-array/) (Hard)
- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int peakIndexInMountainArray(vector<int>& arr) {
        
    }
};
```
