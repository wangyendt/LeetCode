---
id: "2771"
slug: "longest-non-decreasing-subarray-from-two-arrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 39.192523969416236
likes: 50
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-non-decreasing-subarray-from-two-arrays/"
leetcode_com_url: "https://leetcode.com/problems/longest-non-decreasing-subarray-from-two-arrays/"
---

# 2771. 构造最长非递减子数组 / Longest Non-decreasing Subarray From Two Arrays

## 中文题目

给你两个下标从 **0** 开始的整数数组 `nums1` 和 `nums2` ，长度均为 `n` 。

让我们定义另一个下标从 **0** 开始、长度为 `n` 的整数数组，`nums3` 。对于范围 `[0, n - 1]` 的每个下标 `i` ，你可以将 `nums1[i]` 或 `nums2[i]` 的值赋给 `nums3[i]` 。

你的任务是使用最优策略为 `nums3` 赋值，以最大化 `nums3` 中 **最长非递减子数组** 的长度。

以整数形式表示并返回 `nums3` 中 **最长非递减** 子数组的长度。

**注意：子数组** 是数组中的一个连续非空元素序列。

**示例 1：**

```
输入：nums1 = [2,3,1], nums2 = [1,2,1]
输出：2
解释：构造 nums3 的方法之一是： 
nums3 = [nums1[0], nums2[1], nums2[2]] => [2,2,1]
从下标 0 开始到下标 1 结束，形成了一个长度为 2 的非递减子数组 [2,2] 。 
可以证明 2 是可达到的最大长度。
```

**示例 2：**

```
输入：nums1 = [1,3,2,1], nums2 = [2,2,3,4]
输出：4
解释：构造 nums3 的方法之一是： 
nums3 = [nums1[0], nums2[1], nums2[2], nums2[3]] => [1,2,3,4]
整个数组形成了一个长度为 4 的非递减子数组，并且是可达到的最大长度。
```

**示例 3：**

```
输入：nums1 = [1,1], nums2 = [2,2]
输出：2
解释：构造 nums3 的方法之一是： 
nums3 = [nums1[0], nums1[1]] => [1,1] 
整个数组形成了一个长度为 2 的非递减子数组，并且是可达到的最大长度。
```

**提示：**

- `1 <= nums1.length == nums2.length == n <= 105`
- `1 <= nums1[i], nums2[i] <= 109`

## English Statement

You are given two **0-indexed** integer arrays `nums1` and `nums2` of length `n`.

Let's define another **0-indexed** integer array, `nums3`, of length `n`. For each index `i` in the range `[0, n - 1]`, you can assign either `nums1[i]` or `nums2[i]` to `nums3[i]`.

Your task is to maximize the length of the **longest non-decreasing subarray** in `nums3` by choosing its values optimally.

Return *an integer representing the length of the **longest non-decreasing** subarray in* `nums3`.

**Note:** A **subarray** is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums1 = [2,3,1], nums2 = [1,2,1]
Output: 2
Explanation: One way to construct nums3 is: 
nums3 = [nums1[0], nums2[1], nums2[2]] => [2,2,1]. 
The subarray starting from index 0 and ending at index 1, [2,2], forms a non-decreasing subarray of length 2. 
We can show that 2 is the maximum achievable length.
```

**Example 2:**

```
Input: nums1 = [1,3,2,1], nums2 = [2,2,3,4]
Output: 4
Explanation: One way to construct nums3 is: 
nums3 = [nums1[0], nums2[1], nums2[2], nums2[3]] => [1,2,3,4]. 
The entire array forms a non-decreasing subarray of length 4, making it the maximum achievable length.
```

**Example 3:**

```
Input: nums1 = [1,1], nums2 = [2,2]
Output: 2
Explanation: One way to construct nums3 is: 
nums3 = [nums1[0], nums1[1]] => [1,1]. 
The entire array forms a non-decreasing subarray of length 2, making it the maximum achievable length.
```

**Constraints:**

- `1 <= nums1.length == nums2.length == n <= 105`
- `1 <= nums1[i], nums2[i] <= 109`

## Hints

- Consider using dynamic programming.
- Let dp\[i\]\[0\] (dp\[i\]\[1\]) be the length of the longest non-decreasing ending with nums1\[i\] (nums2\[i\]).
- Initialize dp\[i\]\[0\] to 1. If nums1\[i\] >= nums1\[i - 1\] then dp\[i\]\[0\] may be dp\[i - 1\]\[0\] + 1. If nums1\[i\] >= nums2\[i - 1\] then dp\[i\]\[0\] may be dp\[i - 1\]\[1\] + 1. Perform a similar calculation for nums2\[i\] and dp\[i\]\[1\].

## Similar Questions

- [俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes/) (Hard)
- [最长数对链](https://leetcode.cn/problems/maximum-length-of-pair-chain/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxNonDecreasingLength(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxNonDecreasingLength(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
