---
id: "2104"
slug: "sum-of-subarray-ranges"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 64.02116402116403
likes: 348
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-subarray-ranges/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-subarray-ranges/"
---

# 2104. 子数组范围和 / Sum of Subarray Ranges

## 中文题目

给你一个整数数组 `nums` 。`nums` 中，子数组的 **范围** 是子数组中最大元素和最小元素的差值。

返回 `nums` 中 **所有** 子数组范围的 **和** *。*

子数组是数组中一个连续 **非空** 的元素序列。

**示例 1：**

```
输入：nums = [1,2,3]
输出：4
解释：nums 的 6 个子数组如下所示：
[1]，范围 = 最大 - 最小 = 1 - 1 = 0 
[2]，范围 = 2 - 2 = 0
[3]，范围 = 3 - 3 = 0
[1,2]，范围 = 2 - 1 = 1
[2,3]，范围 = 3 - 2 = 1
[1,2,3]，范围 = 3 - 1 = 2
所有范围的和是 0 + 0 + 0 + 1 + 1 + 2 = 4
```

**示例 2：**

```
输入：nums = [1,3,3]
输出：4
解释：nums 的 6 个子数组如下所示：
[1]，范围 = 最大 - 最小 = 1 - 1 = 0
[3]，范围 = 3 - 3 = 0
[3]，范围 = 3 - 3 = 0
[1,3]，范围 = 3 - 1 = 2
[3,3]，范围 = 3 - 3 = 0
[1,3,3]，范围 = 3 - 1 = 2
所有范围的和是 0 + 0 + 0 + 2 + 0 + 2 = 4
```

**示例 3：**

```
输入：nums = [4,-2,-3,4,1]
输出：59
解释：nums 中所有子数组范围的和是 59
```

**提示：**

- `1 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

**进阶：**你可以设计一种时间复杂度为 `O(n)` 的解决方案吗？

## English Statement

You are given an integer array `nums`. The **range** of a subarray of `nums` is the difference between the largest and smallest element in the subarray.

Return *the **sum of all** subarray ranges of* `nums`*.*

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.
```

**Example 2:**

```
Input: nums = [1,3,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0
[3], range = 3 - 3 = 0
[3], range = 3 - 3 = 0
[1,3], range = 3 - 1 = 2
[3,3], range = 3 - 3 = 0
[1,3,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 2 + 0 + 2 = 4.
```

**Example 3:**

```
Input: nums = [4,-2,-3,4,1]
Output: 59
Explanation: The sum of all subarray ranges of nums is 59.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-109 <= nums[i] <= 109`

**Follow-up:** Could you find a solution with `O(n)` time complexity?

## Hints

- Can you get the max/min of a certain subarray by using the max/min of a smaller subarray within it?
- Notice that the max of the subarray from index i to j is equal to max of (max of the subarray from index i to j-1) and nums\[j\].

## Similar Questions

- [下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/) (Easy)
- [子数组的最小值之和](https://leetcode.cn/problems/sum-of-subarray-minimums/) (Medium)
- [队列中可以看到的人数](https://leetcode.cn/problems/number-of-visible-people-in-a-queue/) (Hard)
- [统计同质子字符串的数目](https://leetcode.cn/problems/count-number-of-homogenous-substrings/) (Medium)
- [巫师的总力量和](https://leetcode.cn/problems/sum-of-total-strength-of-wizards/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long subArrayRanges(vector<int>& nums) {
        
    }
};
```
