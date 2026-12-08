---
id: "2261"
slug: "k-divisible-elements-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["trie","array","hash-table","enumeration","hash-function","rolling-hash"]
ac_rate: 55.61372891215823
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/k-divisible-elements-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/k-divisible-elements-subarrays/"
---

# 2261. 含最多 K 个可整除元素的子数组 / K Divisible Elements Subarrays

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 和 `p` ，找出并返回满足要求的不同的子数组数，要求子数组中最多 `k` 个可被 `p` 整除的元素。

如果满足下述条件之一，则认为数组 `nums1` 和 `nums2` 是 **不同** 数组：

- 两数组长度 **不同** ，或者
- 存在 **至少** 一个下标 `i` 满足 `nums1[i] != nums2[i]` 。

**子数组** 定义为：数组中的连续元素组成的一个 **非空** 序列。

**示例 1：**

```
输入：nums = [2,3,3,2,2], k = 2, p = 2
输出：11
解释：
位于下标 0、3 和 4 的元素都可以被 p = 2 整除。
共计 11 个不同子数组都满足最多含 k = 2 个可以被 2 整除的元素：
[2]、[2,3]、[2,3,3]、[2,3,3,2]、[3]、[3,3]、[3,3,2]、[3,3,2,2]、[3,2]、[3,2,2] 和 [2,2] 。
注意，尽管子数组 [2] 和 [3] 在 nums 中出现不止一次，但统计时只计数一次。
子数组 [2,3,3,2,2] 不满足条件，因为其中有 3 个元素可以被 2 整除。
```

**示例 2：**

```
输入：nums = [1,2,3,4], k = 4, p = 1
输出：10
解释：
nums 中的所有元素都可以被 p = 1 整除。
此外，nums 中的每个子数组都满足最多 4 个元素可以被 1 整除。
因为所有子数组互不相同，因此满足所有限制条件的子数组总数为 10 。
```

**提示：**

- `1 <= nums.length <= 200`
- `1 <= nums[i], p <= 200`
- `1 <= k <= nums.length`

**进阶：**

你可以设计并实现时间复杂度为 `O(n2)` 的算法解决此问题吗？

## English Statement

Given an integer array `nums` and two integers `k` and `p`, return *the number of **distinct subarrays,** which have **at most*** `k` *elements* that are *divisible by* `p`.

Two arrays `nums1` and `nums2` are said to be **distinct** if:

- They are of **different** lengths, or
- There exists **at least** one index `i` where `nums1[i] != nums2[i]`.

A **subarray** is defined as a **non-empty** contiguous sequence of elements in an array.

**Example 1:**

```
Input: nums = [2,3,3,2,2], k = 2, p = 2
Output: 11
Explanation:
The elements at indices 0, 3, and 4 are divisible by p = 2.
The 11 distinct subarrays which have at most k = 2 elements divisible by 2 are:
[2], [2,3], [2,3,3], [2,3,3,2], [3], [3,3], [3,3,2], [3,3,2,2], [3,2], [3,2,2], and [2,2].
Note that the subarrays [2] and [3] occur more than once in nums, but they should each be counted only once.
The subarray [2,3,3,2,2] should not be counted because it has 3 elements that are divisible by 2.
```

**Example 2:**

```
Input: nums = [1,2,3,4], k = 4, p = 1
Output: 10
Explanation:
All element of nums are divisible by p = 1.
Also, every subarray of nums will have at most 4 elements that are divisible by 1.
Since all subarrays are distinct, the total number of subarrays satisfying all the constraints is 10.
```

**Constraints:**

- `1 <= nums.length <= 200`
- `1 <= nums[i], p <= 200`
- `1 <= k <= nums.length`

**Follow up:**

Can you solve this problem in O(n<sup>2</sup>) time complexity?

## Hints

- Enumerate all subarrays and find the ones that satisfy all the conditions.
- Use any suitable method to hash the subarrays to avoid duplicates.

## Similar Questions

- [K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers/) (Hard)
- [统计「优美子数组」](https://leetcode.cn/problems/count-number-of-nice-subarrays/) (Medium)
- [元素值大于变化阈值的子数组](https://leetcode.cn/problems/subarray-with-elements-greater-than-varying-threshold/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countDistinct(self, nums: List[int], k: int, p: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDistinct(vector<int>& nums, int k, int p) {
        
    }
};
```
