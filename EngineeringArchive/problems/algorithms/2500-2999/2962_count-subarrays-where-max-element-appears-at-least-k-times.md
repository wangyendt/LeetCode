---
id: "2962"
slug: "count-subarrays-where-max-element-appears-at-least-k-times"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 60.64527046082689
likes: 127
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-where-max-element-appears-at-least-k-times/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/"
---

# 2962. 统计最大元素出现至少 K 次的子数组 / Count Subarrays Where Max Element Appears at Least K Times

## 中文题目

给你一个整数数组 `nums` 和一个 **正整数** `k` 。

请你统计有多少满足 「 `nums` 中的 **最大** 元素」至少出现 `k` 次的子数组，并返回满足这一条件的子数组的数目。

子数组是数组中的一个连续元素序列。

**示例 1：**

```
输入：nums = [1,3,2,3,3], k = 2
输出：6
解释：包含元素 3 至少 2 次的子数组为：[1,3,2,3]、[1,3,2,3,3]、[3,2,3]、[3,2,3,3]、[2,3,3] 和 [3,3] 。
```

**示例 2：**

```
输入：nums = [1,4,2,1], k = 3
输出：0
解释：没有子数组包含元素 4 至少 3 次。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= 105`

## English Statement

You are given an integer array `nums` and a **positive** integer `k`.

Return *the number of subarrays where the **maximum** element of* `nums` *appears **at least*** `k` *times in that subarray.*

A **subarray** is a contiguous sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,3,2,3,3], k = 2
Output: 6
Explanation: The subarrays that contain the element 3 at least 2 times are: [1,3,2,3], [1,3,2,3,3], [3,2,3], [3,2,3,3], [2,3,3] and [3,3].
```

**Example 2:**

```
Input: nums = [1,4,2,1], k = 3
Output: 0
Explanation: No subarray contains the element 4 at least 3 times.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `1 <= k <= 105`

## Hints

_No hints available._

## Similar Questions

- [边界元素是最大值的子数组数目](https://leetcode.cn/problems/find-the-number-of-subarrays-where-boundary-elements-are-maximum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubarrays(vector<int>& nums, int k) {
        
    }
};
```
