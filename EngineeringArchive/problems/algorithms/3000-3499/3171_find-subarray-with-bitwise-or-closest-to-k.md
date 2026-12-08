---
id: "3171"
slug: "find-subarray-with-bitwise-or-closest-to-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","segment-tree","array","binary-search"]
ac_rate: 45.37202914128747
likes: 67
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-subarray-with-bitwise-or-closest-to-k/"
leetcode_com_url: "https://leetcode.com/problems/find-subarray-with-bitwise-or-closest-to-k/"
---

# 3171. 找到按位或最接近 K 的子数组 / Find Subarray With Bitwise OR Closest to K

## 中文题目

给你一个数组 `nums` 和一个整数 `k` 。你需要找到 `nums` 的一个 子数组 ，满足子数组中所有元素按位或运算 `OR` 的值与 `k` 的 **绝对差** 尽可能 **小** 。换言之，你需要选择一个子数组 `nums[l..r]` 满足 `|k - (nums[l] OR nums[l + 1] ... OR nums[r])|` 最小。

请你返回 **最小** 的绝对差值。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1：**

**输入：**nums = \[1,2,4,5\], k = 3

**输出：**0

**解释：**

子数组 `nums[0..1]` 的按位 `OR` 运算值为 3 ，得到最小差值 `|3 - 3| = 0` 。

**示例 2：**

**输入：**nums = \[1,3,1,3\], k = 2

**输出：**1

**解释：**

子数组 `nums[1..1]` 的按位 `OR` 运算值为 3 ，得到最小差值 `|3 - 2| = 1` 。

**示例 3：**

**输入：**nums = \[1\], k = 10

**输出：**9

**解释：**

只有一个子数组，按位 `OR` 运算值为 1 ，得到最小差值 `|10 - 1| = 9` 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## English Statement

You are given an array `nums` and an integer `k`. You need to find a subarray of `nums` such that the **absolute difference** between `k` and the bitwise `OR` of the subarray elements is as **small** as possible. In other words, select a subarray `nums[l..r]` such that `|k - (nums[l] OR nums[l + 1] ... OR nums[r])|` is minimum.

Return the **minimum** possible value of the absolute difference.

A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

**Input:** nums = \[1,2,4,5\], k = 3

**Output:** 0

**Explanation:**

The subarray `nums[0..1]` has `OR` value 3, which gives the minimum absolute difference `|3 - 3| = 0`.

**Example 2:**

**Input:** nums = \[1,3,1,3\], k = 2

**Output:** 1

**Explanation:**

The subarray `nums[1..1]` has `OR` value 3, which gives the minimum absolute difference `|3 - 2| = 1`.

**Example 3:**

**Input:** nums = \[1\], k = 10

**Output:** 9

**Explanation:**

There is a single subarray with `OR` value 1, which gives the minimum absolute difference `|10 - 1| = 9`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`

## Hints

- Let `dp[i]` be the set of all the bitwise `OR` of all the subarrays ending at index `i`.
- We start from `nums[i]`, taking the bitwise `OR` result by including elements one by one from `i` towards left. Notice that only unset bits can become set on adding an element, and set bits never become unset again.
- Hence `dp[i]` can contain at most 30 elements.

## Similar Questions

- [划分数组得到最小的值之和](https://leetcode.cn/problems/minimum-sum-of-values-by-dividing-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDifference(vector<int>& nums, int k) {
        
    }
};
```
