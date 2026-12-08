---
id: "2369"
slug: "check-if-there-is-a-valid-partition-for-the-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 49.859885976173715
likes: 125
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-there-is-a-valid-partition-for-the-array/"
leetcode_com_url: "https://leetcode.com/problems/check-if-there-is-a-valid-partition-for-the-array/"
---

# 2369. 检查数组是否存在有效划分 / Check if There is a Valid Partition For The Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，你必须将数组划分为一个或多个 **连续** 子数组。

如果获得的这些子数组中每个都能满足下述条件 **之一** ，则可以称其为数组的一种 **有效** 划分：

1. 子数组 **恰** 由 `2` 个相等元素组成，例如，子数组 `[2,2]` 。
2. 子数组 **恰** 由 `3` 个相等元素组成，例如，子数组 `[4,4,4]` 。
3. 子数组 **恰** 由 `3` 个连续递增元素组成，并且相邻元素之间的差值为 `1` 。例如，子数组 `[3,4,5]` ，但是子数组 `[1,3,5]` 不符合要求。

如果数组 **至少** 存在一种有效划分，返回 `true` ，否则，返回 `false` 。

**示例 1：**

```
输入：nums = [4,4,4,5,6]
输出：true
解释：数组可以划分成子数组 [4,4] 和 [4,5,6] 。
这是一种有效划分，所以返回 true 。
```

**示例 2：**

```
输入：nums = [1,1,1,2]
输出：false
解释：该数组不存在有效划分。
```

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums`. You have to partition the array into one or more **contiguous** subarrays.

We call a partition of the array **valid** if each of the obtained subarrays satisfies **one** of the following conditions:

1. The subarray consists of **exactly** `2,` equal elements. For example, the subarray `[2,2]` is good.
2. The subarray consists of **exactly** `3,` equal elements. For example, the subarray `[4,4,4]` is good.
3. The subarray consists of **exactly** `3` consecutive increasing elements, that is, the difference between adjacent elements is `1`. For example, the subarray `[3,4,5]` is good, but the subarray `[1,3,5]` is not.

Return `true` *if the array has **at least** one valid partition*. Otherwise, return `false`.

**Example 1:**

```
Input: nums = [4,4,4,5,6]
Output: true
Explanation: The array can be partitioned into the subarrays [4,4] and [4,5,6].
This partition is valid, so we return true.
```

**Example 2:**

```
Input: nums = [1,1,1,2]
Output: false
Explanation: There is no valid partition for this array.
```

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- How can you reduce the problem to checking if there is a valid partition for a smaller array?
- Use dynamic programming to reduce the problem until you have an empty array.

## Similar Questions

- [统计好分割方案的数目](https://leetcode.cn/problems/count-the-number-of-good-partitions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def validPartition(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool validPartition(vector<int>& nums) {
        
    }
};
```
