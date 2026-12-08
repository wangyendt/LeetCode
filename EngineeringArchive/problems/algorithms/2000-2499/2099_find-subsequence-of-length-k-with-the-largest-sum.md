---
id: "2099"
slug: "find-subsequence-of-length-k-with-the-largest-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting","heap-priority-queue"]
ac_rate: 58.02961873752757
likes: 80
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-subsequence-of-length-k-with-the-largest-sum/"
leetcode_com_url: "https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/"
---

# 2099. 找到和最大的长度为 K 的子序列 / Find Subsequence of Length K With the Largest Sum

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。你需要找到 `nums` 中长度为 `k` 的 **子序列** ，且这个子序列的 **和最大** 。

请你返回 **任意** 一个长度为 `k` 的整数子序列。

**子序列** 定义为从一个数组里删除一些元素后，不改变剩下元素的顺序得到的数组。

**示例 1：**

```
输入：nums = [2,1,3,3], k = 2
输出：[3,3]
解释：
子序列有最大和：3 + 3 = 6 。
```

**示例 2：**

```
输入：nums = [-1,-2,3,4], k = 3
输出：[-1,3,4]
解释：
子序列有最大和：-1 + 3 + 4 = 6 。
```

**示例 3：**

```
输入：nums = [3,4,3,3], k = 2
输出：[3,4]
解释：
子序列有最大和：3 + 4 = 7 。
另一个可行的子序列为 [4, 3] 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `-105 <= nums[i] <= 105`
- `1 <= k <= nums.length`

## English Statement

You are given an integer array `nums` and an integer `k`. You want to find a **subsequence** of `nums` of length `k` that has the **largest** sum.

Return ***any** such subsequence as an integer array of length* `k`.

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: nums = [2,1,3,3], k = 2
Output: [3,3]
Explanation:
The subsequence has the largest sum of 3 + 3 = 6.
```

**Example 2:**

```
Input: nums = [-1,-2,3,4], k = 3
Output: [-1,3,4]
Explanation: 
The subsequence has the largest sum of -1 + 3 + 4 = 6.
```

**Example 3:**

```
Input: nums = [3,4,3,3], k = 2
Output: [3,4]
Explanation:
The subsequence has the largest sum of 3 + 4 = 7. 
Another possible subsequence is [4, 3].
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-105 <= nums[i] <= 105`
- `1 <= k <= nums.length`

## Hints

- From a greedy perspective, what k elements should you pick?
- Could you sort the array while maintaining the index?

## Similar Questions

- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)
- [K 次取反后最大化的数组和](https://leetcode.cn/problems/maximize-sum-of-array-after-k-negations/) (Easy)
- [根据数字二进制下 1 的数目排序](https://leetcode.cn/problems/sort-integers-by-the-number-of-1-bits/) (Easy)
- [删除元素后和的最小差值](https://leetcode.cn/problems/minimum-difference-in-sums-after-removal-of-elements/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxSubsequence(self, nums: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxSubsequence(vector<int>& nums, int k) {
        
    }
};
```
