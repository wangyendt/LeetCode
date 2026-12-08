---
id: "3192"
slug: "minimum-operations-to-make-binary-array-elements-equal-to-one-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming"]
ac_rate: 76.17465122400631
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/"
---

# 3192. 使二进制数组全部等于 1 的最少操作次数 II / Minimum Operations to Make Binary Array Elements Equal to One II

## 中文题目

给你一个二进制数组 `nums` 。

你可以对数组执行以下操作 **任意** 次（也可以 0 次）：

- 选择数组中 **任意** 一个下标 `i` ，并将从下标 `i` 开始一直到数组末尾 **所有** 元素 **反转** 。

**反转** 一个元素指的是将它的值从 0 变 1 ，或者从 1 变 0 。

请你返回将 `nums` 中所有元素变为 1 的 **最少** 操作次数。

**示例 1：**

**输入：**nums = \[0,1,1,0,1\]

**输出：**4

**解释：**  
 我们可以执行以下操作：

- 选择下标 `i = 1` 执行操作，得到 `nums = [0,0,0,1,0]` 。
- 选择下标 `i = 0` 执行操作，得到 `nums = [1,1,1,0,1]` 。
- 选择下标 `i = 4` 执行操作，得到 `nums = [1,1,1,0,0]` 。
- 选择下标 `i = 3` 执行操作，得到 `nums = [1,1,1,1,1]` 。

**示例 2：**

**输入：**nums = \[1,0,0,0\]

**输出：**1

**解释：**  
 我们可以执行以下操作：

- 选择下标 `i = 1` 执行操作，得到 `nums = [1,1,1,1]` 。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## English Statement

You are given a binary array `nums`.

You can do the following operation on the array **any** number of times (possibly zero):

- Choose **any** index `i` from the array and **flip** **all** the elements from index `i` to the end of the array.

**Flipping** an element means changing its value from 0 to 1, and from 1 to 0.

Return the **minimum** number of operations required to make all elements in `nums` equal to 1.

**Example 1:**

**Input:** nums = \[0,1,1,0,1\]

**Output:** 4

**Explanation:**  
 We can do the following operations:

- Choose the index `i = 1`. The resulting array will be `nums = [0,0,0,1,0]`.
- Choose the index `i = 0`. The resulting array will be `nums = [1,1,1,0,1]`.
- Choose the index `i = 4`. The resulting array will be `nums = [1,1,1,0,0]`.
- Choose the index `i = 3`. The resulting array will be `nums = [1,1,1,1,1]`.

**Example 2:**

**Input:** nums = \[1,0,0,0\]

**Output:** 1

**Explanation:**  
 We can do the following operation:

- Choose the index `i = 1`. The resulting array will be `nums = [1,1,1,1]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## Hints

- The only way to change `nums[0]` to 1 is by performing an operation with index `i = 0`.
- Iterate from left to right and perform an operation at each index i where nums\[i\] is 0, and keep track of how many operations are currently performed on the suffix.

## Similar Questions

- [最少的后缀翻转次数](https://leetcode.cn/problems/minimum-suffix-flips/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
