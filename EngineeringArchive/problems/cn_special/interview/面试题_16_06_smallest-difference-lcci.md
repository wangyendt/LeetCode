---
id: "面试题 16.06"
slug: "smallest-difference-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 43.37158632635938
likes: 100
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-difference-lcci/"
leetcode_com_url: "https://leetcode.com/problems/smallest-difference-lcci/"
---

# 面试题 16.06. 最小差 / Smallest Difference LCCI

## 中文题目

给定两个整数数组`a`和`b`，计算具有最小差绝对值的一对数值（每个数组中取一个值），并返回该对数值的差

**示例：**

```
输入：{1, 3, 15, 11, 2}, {23, 127, 235, 19, 8}
输出：3，即数值对(11, 8)
```

**提示：**

- `1 <= a.length, b.length <= 100000`
- `-2147483648 <= a[i], b[i] <= 2147483647`
- 正确结果在区间 `[0, 2147483647]` 内

## English Statement

Given two arrays of integers, compute the pair of values (one value in each array) with the smallest (non-negative) difference. Return the difference.

**Example:**

```
Input: {1, 3, 15, 11, 2}, {23, 127, 235, 19, 8}
Output:  3, the pair (11, 8)
```

**Note:**

- `1 <= a.length, b.length <= 100000`
- `-2147483648 <= a[i], b[i] <= 2147483647`
- The result is in the range \[0, 2147483647\]

## Hints

- 如果你对数组排序呢?
- 考虑如何合并两个有序数组。
- 假设你把两个数组排序，然后遍历它们。如果第一个数组中的指针指向3，第二个数组中的指针指向9，那么移动第二个指针会对这一对数字的差产生什么影响?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestDifference(self, a: List[int], b: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestDifference(vector<int>& a, vector<int>& b) {
        
    }
};
```
