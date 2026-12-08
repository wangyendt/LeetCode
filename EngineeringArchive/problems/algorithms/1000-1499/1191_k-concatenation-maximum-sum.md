---
id: "1191"
slug: "k-concatenation-maximum-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 29.56551255940258
likes: 181
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/k-concatenation-maximum-sum/"
leetcode_com_url: "https://leetcode.com/problems/k-concatenation-maximum-sum/"
---

# 1191. K 次串联后最大子数组之和 / K-Concatenation Maximum Sum

## 中文题目

给定一个整数数组 `arr` 和一个整数 `k` ，通过重复 `k` 次来修改数组。

例如，如果 `arr = [1, 2]` ， `k = 3` ，那么修改后的数组将是 `[1, 2, 1, 2, 1, 2]` 。

返回修改后的数组中的最大的子数组之和。注意，子数组长度可以是 `0`，在这种情况下它的总和也是 `0`。

由于 **结果可能会很大**，需要返回结果对 `109 + 7` 取 **模**。

**示例 1：**

```
输入：arr = [1,2], k = 3
输出：9
```

**示例 2：**

```
输入：arr = [1,-2,1], k = 5
输出：2
```

**示例 3：**

```
输入：arr = [-1,-2], k = 7
输出：0
```

**提示：**

- `1 <= arr.length <= 105`
- `1 <= k <= 105`
- `-104 <= arr[i] <= 104`

## English Statement

Given an integer array `arr` and an integer `k`, modify the array by repeating it `k` times.

For example, if `arr = [1, 2]` and ` k = 3  `then the modified array will be `[1, 2, 1, 2, 1, 2]`.

Return the maximum sub-array sum in the modified array. Note that the length of the sub-array can be `0` and its sum in that case is `0`.

As the answer can be very large, return the answer **modulo** `109 + 7`.

**Example 1:**

**Input:** arr = \[1, 2\], k = 3

**Output:** 9

**Explanation:**

The concatenated array is `[1, 2, 1, 2, 1, 2]`.

The maximum-sum subarray is the entire array, with sum 1 + 2 + 1 + 2 + 1 + 2 = 9.

**Example 2:**

**Input:** arr = \[1, -2, 1\], k = 5

**Output:** 2

**Explanation:**

The concatenated array is `[1, -2, 1, 1, -2, 1, 1, -2, 1, 1, -2, 1, 1, -2, 1]`.

The maximum-sum subarray is `[1, 1]`, formed by the last element of one copy and the first element of the next copy, with sum 1 + 1 = 2.

**Example 3:**

**Input:** arr = \[-1, -2\], k = 7

**Output:** 0

**Explanation:**

Every element in the concatenated array is negative, so no subarray has a positive sum. Therefore, the maximum possible sum is 0.

**Constraints:**

- `1 <= arr.length <= 105`
- `1 <= k <= 105`
- `-104 <= arr[i] <= 104`

## Hints

- How to solve the problem for k=1 ?
- Use Kadane's algorithm for k=1.
- What are the possible cases for the answer ?
- The answer is the maximum between, the answer for k=1, the sum of the whole array multiplied by k, or the maximum suffix sum plus the maximum prefix sum plus (k-2) multiplied by the whole array sum for k > 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int kConcatenationMaxSum(vector<int>& arr, int k) {
        
    }
};
```
