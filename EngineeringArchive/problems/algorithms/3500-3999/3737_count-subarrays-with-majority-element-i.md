---
id: "3737"
slug: "count-subarrays-with-majority-element-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["segment-tree","array","hash-table","divide-and-conquer","counting","prefix-sum","merge-sort"]
ac_rate: 78.58823529411765
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-majority-element-i/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-majority-element-i/"
---

# 3737. 统计主要元素子数组数目 I / Count Subarrays With Majority Element I

## 中文题目

给你一个整数数组 `nums` 和一个整数 `target`。

返回数组 `nums` 中满足 `target` 是 **主要元素** 的 **子数组** 的数目。

一个子数组的 **主要元素** 是指该元素在该子数组中出现的次数 **严格大于** 其长度的 **一半** 。

**子数组** 是数组中的一段连续且 **非空** 的元素序列。

**示例 1:**

**输入:** nums = \[1,2,2,3\], target = 2

**输出:** 5

**解释:**

以 `target = 2` 为主要元素的子数组有:

- `nums[1..1] = [2]`
- `nums[2..2] = [2]`
- `nums[1..2] = [2,2]`
- `nums[0..2] = [1,2,2]`
- `nums[1..3] = [2,2,3]`

因此共有 5 个这样的子数组。

**示例 2:**

**输入:** nums = \[1,1,1,1\], target = 1

**输出:** 10

**解释:**

所有 10 个子数组都以 1 为主要元素。

**示例 3:**

**输入:** nums = \[1,2,3\], target = 4

**输出:** 0

**解释:**

`target = 4` 完全没有出现在 `nums` 中。因此，不可能有任何以 4 为主要元素的子数组。故答案为 0。

**提示:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- `1 <= target <= 109`

## English Statement

You are given an integer array `nums` and an integer `target`.

Return the number of **subarrays** of `nums` in which `target` is the **majority element**.

The **majority element** of a subarray is the element that appears **strictly** **more than half** of the times in that subarray.

**Example 1:**

**Input:** nums = \[1,2,2,3\], target = 2

**Output:** 5

**Explanation:**

Valid subarrays with `target = 2` as the majority element:

- `nums[1..1] = [2]`
- `nums[2..2] = [2]`
- `nums[1..2] = [2,2]`
- `nums[0..2] = [1,2,2]`
- `nums[1..3] = [2,2,3]`

So there are 5 such subarrays.

**Example 2:**

**Input:** nums = \[1,1,1,1\], target = 1

**Output:** 10

**Explanation:**

**​​​​​​​**All 10 subarrays have 1 as the majority element.

**Example 3:**

**Input:** nums = \[1,2,3\], target = 4

**Output:** 0

**Explanation:**

`target = 4` does not appear in `nums` at all. Therefore, there cannot be any subarray where 4 is the majority element. Hence the answer is 0.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 10​​​​​​​9`
- `1 <= target <= 109`

## Hints

- Use brute force
- Count all subarrays where `2 * count(target) > length`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countMajoritySubarrays(vector<int>& nums, int target) {
        
    }
};
```
