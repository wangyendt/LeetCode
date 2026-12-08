---
id: "2966"
slug: "divide-array-into-arrays-with-max-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 81.40959350886962
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/divide-array-into-arrays-with-max-difference/"
leetcode_com_url: "https://leetcode.com/problems/divide-array-into-arrays-with-max-difference/"
---

# 2966. 划分数组并满足最大差限制 / Divide Array Into Arrays With Max Difference

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，以及一个正整数 `k` 。

将这个数组划分为 `n / 3` 个长度为 `3` 的子数组，并满足以下条件：

- 子数组中 **任意** 两个元素的差必须 **小于或等于** `k` 。

返回一个 **二维数组** ，包含所有的子数组。如果不可能满足条件，就返回一个空数组。如果有多个答案，返回 **任意一个** 即可。

**示例 1：**

**输入：**nums = \[1,3,4,8,7,9,3,5,1\], k = 2

**输出：**\[\[1,1,3\],\[3,4,5\],\[7,8,9\]\]

**解释：**

每个数组中任何两个元素之间的差小于或等于 2。

**示例 2：**

**输入：**nums = \[2,4,2,2,5,2\], k = 2

**输出：**\[\]

**解释：**

将 `nums` 划分为 2 个长度为 3 的数组的不同方式有：

- \[\[2,2,2\],\[2,4,5\]\] （及其排列）
- \[\[2,2,4\],\[2,2,5\]\] （及其排列）

因为有四个 2，所以无论我们如何划分，都会有一个包含元素 2 和 5 的数组。因为 `5 - 2 = 3 > k`，条件无法被满足，所以没有合法的划分。

**示例 3：**

**输入：**nums = \[4,2,9,8,2,12,7,12,10,5,8,5,5,7,9,2,5,11\], k = 14

**输出：**\[\[2,2,2\],\[4,5,5\],\[5,5,7\],\[7,8,8\],\[9,9,10\],\[11,12,12\]\]

**解释：**

每个数组中任何两个元素之间的差小于或等于 14。

**提示：**

- `n == nums.length`
- `1 <= n <= 105`
- `n` 是 `3` 的倍数
- `1 <= nums[i] <= 105`
- `1 <= k <= 105`

## English Statement

You are given an integer array `nums` of size `n` where `n` is a multiple of 3 and a positive integer `k`.

Divide the array `nums` into `n / 3` arrays of size **3** satisfying the following condition:

- The difference between **any** two elements in one array is **less than or equal** to `k`.

Return a **2D** array containing the arrays. If it is impossible to satisfy the conditions, return an empty array. And if there are multiple answers, return **any** of them.

**Example 1:**

**Input:** nums = \[1,3,4,8,7,9,3,5,1\], k = 2

**Output:** \[\[1,1,3\],\[3,4,5\],\[7,8,9\]\]

**Explanation:**

The difference between any two elements in each array is less than or equal to 2.

**Example 2:**

**Input:** nums = \[2,4,2,2,5,2\], k = 2

**Output:** \[\]

**Explanation:**

Different ways to divide `nums` into 2 arrays of size 3 are:

- \[\[2,2,2\],\[2,4,5\]\] (and its permutations)
- \[\[2,2,4\],\[2,2,5\]\] (and its permutations)

Because there are four 2s there will be an array with the elements 2 and 5 no matter how we divide it. since `5 - 2 = 3 > k`, the condition is not satisfied and so there is no valid division.

**Example 3:**

**Input:** nums = \[4,2,9,8,2,12,7,12,10,5,8,5,5,7,9,2,5,11\], k = 14

**Output:** \[\[2,2,2\],\[4,5,5\],\[5,5,7\],\[7,8,8\],\[9,9,10\],\[11,12,12\]\]

**Explanation:**

The difference between any two elements in each array is less than or equal to 14.

**Constraints:**

- `n == nums.length`
- `1 <= n <= 105`
- ` n  `is a multiple of 3
- `1 <= nums[i] <= 105`
- `1 <= k <= 105`

## Hints

- Try to use a greedy approach.
- Sort the array and try to group each `3` consecutive elements.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> divideArray(vector<int>& nums, int k) {
        
    }
};
```
