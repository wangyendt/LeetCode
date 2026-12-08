---
id: "3191"
slug: "minimum-operations-to-make-binary-array-elements-equal-to-one-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","queue","array","prefix-sum","sliding-window"]
ac_rate: 79.75558573015677
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/"
---

# 3191. 使二进制数组全部等于 1 的最少操作次数 I / Minimum Operations to Make Binary Array Elements Equal to One I

## 中文题目

给你一个二进制数组 `nums` 。

你可以对数组执行以下操作 **任意** 次（也可以 0 次）：

- 选择数组中 **任意连续** 3 个元素，并将它们 **全部反转** 。

**反转** 一个元素指的是将它的值从 0 变 1 ，或者从 1 变 0 。

请你返回将 `nums` 中所有元素变为 1 的 **最少** 操作次数。如果无法全部变成 1 ，返回 -1 。

**示例 1：**

**输入：**nums = \[0,1,1,1,0,0\]

**输出：**3

**解释：**  
 我们可以执行以下操作：

- 选择下标为 0 ，1 和 2 的元素并反转，得到 `nums = [1,0,0,1,0,0]` 。
- 选择下标为 1 ，2 和 3 的元素并反转，得到 `nums = [1,1,1,0,0,0]` 。
- 选择下标为 3 ，4 和 5 的元素并反转，得到 `nums = [1,1,1,1,1,1]` 。

**示例 2：**

**输入：**nums = \[0,1,1,1\]

**输出：**-1

**解释：**  
 无法将所有元素都变为 1 。

**提示：**

- `3 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## English Statement

You are given a binary array `nums`.

You can do the following operation on the array **any** number of times (possibly zero):

- Choose **any** 3 **consecutive** elements from the array and **flip** **all** of them.

**Flipping** an element means changing its value from 0 to 1, and from 1 to 0.

Return the **minimum** number of operations required to make all elements in `nums` equal to 1. If it is impossible, return -1.

**Example 1:**

**Input:** nums = \[0,1,1,1,0,0\]

**Output:** 3

**Explanation:**  
 We can do the following operations:

- Choose the elements at indices 0, 1 and 2. The resulting array is `nums = [1,0,0,1,0,0]`.
- Choose the elements at indices 1, 2 and 3. The resulting array is `nums = [1,1,1,0,0,0]`.
- Choose the elements at indices 3, 4 and 5. The resulting array is `nums = [1,1,1,1,1,1]`.

**Example 2:**

**Input:** nums = \[0,1,1,1\]

**Output:** -1

**Explanation:**  
 It is impossible to make all elements equal to 1.

**Constraints:**

- `3 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## Hints

- If `nums[0]` is 0, then the only way to change it to 1 is by doing an operation on the first 3 elements of the array.
- After Changing `nums[0]` to 1, use the same logic on the remaining array.

## Similar Questions

- [K 连续位的最小翻转次数](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/) (Hard)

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
