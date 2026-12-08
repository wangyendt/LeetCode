---
id: "1131"
slug: "maximum-of-absolute-value-expression"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 51.018720396962635
likes: 90
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-of-absolute-value-expression/"
leetcode_com_url: "https://leetcode.com/problems/maximum-of-absolute-value-expression/"
---

# 1131. 绝对值表达式的最大值 / Maximum of Absolute Value Expression

## 中文题目

给你两个长度相等的整数数组，返回下面表达式的最大值：

`|arr1[i] - arr1[j]| + |arr2[i] - arr2[j]| + |i - j|`

其中下标 `i`，`j` 满足 `0 <= i, j < arr1.length`。

**示例 1：**

```
输入：arr1 = [1,2,3,4], arr2 = [-1,4,5,6]
输出：13
```

**示例 2：**

```
输入：arr1 = [1,-2,-5,0,10], arr2 = [0,-2,-1,-7,-4]
输出：20
```

**提示：**

- `2 <= arr1.length == arr2.length <= 40000`
- `-10^6 <= arr1[i], arr2[i] <= 10^6`

## English Statement

Given two arrays of integers with equal lengths, return the maximum value of:

`|arr1[i] - arr1[j]| + |arr2[i] - arr2[j]| + |i - j|`

where the maximum is taken over all `0 <= i, j < arr1.length`.

**Example 1:**

```
Input: arr1 = [1,2,3,4], arr2 = [-1,4,5,6]
Output: 13
```

**Example 2:**

```
Input: arr1 = [1,-2,-5,0,10], arr2 = [0,-2,-1,-7,-4]
Output: 20
```

**Constraints:**

- `2 <= arr1.length == arr2.length <= 40000`
- `-10^6 <= arr1[i], arr2[i] <= 10^6`

## Hints

- Use the idea that abs(A) + abs(B) = max(A+B, A-B, -A+B, -A-B).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxAbsValExpr(self, arr1: list[int], arr2: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxAbsValExpr(vector<int>& arr1, vector<int>& arr2) {
        
    }
};
```
