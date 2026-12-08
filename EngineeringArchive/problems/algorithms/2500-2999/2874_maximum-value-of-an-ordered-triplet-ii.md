---
id: "2874"
slug: "maximum-value-of-an-ordered-triplet-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 58.82716958891999
likes: 85
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-of-an-ordered-triplet-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-of-an-ordered-triplet-ii/"
---

# 2874. 有序三元组中的最大值 II / Maximum Value of an Ordered Triplet II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。

请你从所有满足 `i < j < k` 的下标三元组 `(i, j, k)` 中，找出并返回下标三元组的最大值。如果所有满足条件的三元组的值都是负数，则返回 `0` 。

**下标三元组** `(i, j, k)` 的值等于 `(nums[i] - nums[j]) * nums[k]` 。

**示例 1：**

```
输入：nums = [12,6,1,2,7]
输出：77
解释：下标三元组 (0, 2, 4) 的值是 (nums[0] - nums[2]) * nums[4] = 77 。
可以证明不存在值大于 77 的有序下标三元组。
```

**示例 2：**

```
输入：nums = [1,10,3,4,19]
输出：133
解释：下标三元组 (1, 2, 4) 的值是 (nums[1] - nums[2]) * nums[4] = 133 。
可以证明不存在值大于 133 的有序下标三元组。 
```

**示例 3：**

```
输入：nums = [1,2,3]
输出：0
解释：唯一的下标三元组 (0, 1, 2) 的值是一个负数，(nums[0] - nums[1]) * nums[2] = -3 。因此，答案是 0 。
```

**提示：**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** integer array `nums`.

Return ***the maximum value over all triplets of indices*** `(i, j, k)` *such that* `i < j < k`*.* If all such triplets have a negative value, return `0`.

The **value of a triplet of indices** `(i, j, k)` is equal to `(nums[i] - nums[j]) * nums[k]`.

**Example 1:**

```
Input: nums = [12,6,1,2,7]
Output: 77
Explanation: The value of the triplet (0, 2, 4) is (nums[0] - nums[2]) * nums[4] = 77.
It can be shown that there are no ordered triplets of indices with a value greater than 77. 
```

**Example 2:**

```
Input: nums = [1,10,3,4,19]
Output: 133
Explanation: The value of the triplet (1, 2, 4) is (nums[1] - nums[2]) * nums[4] = 133.
It can be shown that there are no ordered triplets of indices with a value greater than 133.
```

**Example 3:**

```
Input: nums = [1,2,3]
Output: 0
Explanation: The only ordered triplet of indices (0, 1, 2) has a negative value of (nums[0] - nums[1]) * nums[2] = -3. Hence, the answer would be 0.
```

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Preprocess the prefix maximum array, `prefix_max[i] = max(nums[0], nums[1], …, nums[i])` and the suffix maximum array, `suffix_max[i] = max(nums[i], nums[i + 1], …, nums[n - 1])`.
- For each index `j`, find two indices `i` and `k` such that `i < j < k` and `(nums[i] - nums[j]) * nums[k]` is the maximum, using the prefix and suffix maximum arrays.
- For index `j`, the maximum triplet value is `(prefix_max[j - 1] - nums[j]) * suffix_max[j + 1]`.

## Similar Questions

- [接雨水](https://leetcode.cn/problems/trapping-rain-water/) (Hard)
- [数组美丽值求和](https://leetcode.cn/problems/sum-of-beauty-in-the-array/) (Medium)
- [元素和最小的山形三元组 II](https://leetcode.cn/problems/minimum-sum-of-mountain-triplets-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumTripletValue(vector<int>& nums) {
        
    }
};
```
