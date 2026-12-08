---
id: "1287"
slug: "element-appearing-more-than-25-in-sorted-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 58.996738076346645
likes: 142
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/element-appearing-more-than-25-in-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/element-appearing-more-than-25-in-sorted-array/"
---

# 1287. 有序数组中出现次数超过25%的元素 / Element Appearing More Than 25% In Sorted Array

## 中文题目

给你一个非递减的 **有序** 整数数组，已知这个数组中恰好有一个整数，它的出现次数超过数组元素总数的 25%。

请你找到并返回这个整数

**示例：**

```
输入：arr = [1,2,2,6,6,6,6,7,10]
输出：6
```

**提示：**

- `1 <= arr.length <= 10^4`
- `0 <= arr[i] <= 10^5`

## English Statement

Given an integer array **sorted** in non-decreasing order, there is exactly one integer in the array that occurs more than 25% of the time, return that integer.

**Example 1:**

```
Input: arr = [1,2,2,6,6,6,6,7,10]
Output: 6
```

**Example 2:**

```
Input: arr = [1,1]
Output: 1
```

**Constraints:**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 105`

## Hints

- Divide the array in four parts \[1 - 25%\] \[25 - 50 %\] \[50 - 75 %\] \[75% - 100%\]
- The answer should be in one of the ends of the intervals.
- In order to check which is element is the answer we can count the frequency with binarySearch.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findSpecialInteger(vector<int>& arr) {
        
    }
};
```
