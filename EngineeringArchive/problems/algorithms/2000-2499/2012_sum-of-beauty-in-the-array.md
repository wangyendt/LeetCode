---
id: "2012"
slug: "sum-of-beauty-in-the-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 54.50447549745637
likes: 56
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-beauty-in-the-array/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-beauty-in-the-array/"
---

# 2012. 数组美丽值求和 / Sum of Beauty in the Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。对于每个下标 `i`（`1 <= i <= nums.length - 2`），`nums[i]` 的 **美丽值** 等于：

- `2`，对于所有 `0 <= j < i` 且 `i < k <= nums.length - 1` ，满足 `nums[j] < nums[i] < nums[k]`
- `1`，如果满足 `nums[i - 1] < nums[i] < nums[i + 1]` ，且不满足前面的条件
- `0`，如果上述条件全部不满足

返回符合 `1 <= i <= nums.length - 2` 的所有 `nums[i]` 的 **美丽值的总和** 。

**示例 1：**

```
输入：nums = [1,2,3]
输出：2
解释：对于每个符合范围 1 <= i <= 1 的下标 i :
- nums[1] 的美丽值等于 2
```

**示例 2：**

```
输入：nums = [2,4,6,4]
输出：1
解释：对于每个符合范围 1 <= i <= 2 的下标 i :
- nums[1] 的美丽值等于 1
- nums[2] 的美丽值等于 0
```

**示例 3：**

```
输入：nums = [3,2,1]
输出：0
解释：对于每个符合范围 1 <= i <= 1 的下标 i :
- nums[1] 的美丽值等于 0
```

**提示：**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given a **0-indexed** integer array `nums`. For each index `i` (`1 <= i <= nums.length - 2`) the **beauty** of `nums[i]` equals:

- `2`, if `nums[j] < nums[i] < nums[k]`, for **all** `0 <= j < i` and for **all** `i < k <= nums.length - 1`.
- `1`, if `nums[i - 1] < nums[i] < nums[i + 1]`, and the previous condition is not satisfied.
- `0`, if none of the previous conditions holds.

Return *the **sum of beauty** of all* `nums[i]` *where* `1 <= i <= nums.length - 2`.

**Example 1:**

```
Input: nums = [1,2,3]
Output: 2
Explanation: For each index i in the range 1 <= i <= 1:
- The beauty of nums[1] equals 2.
```

**Example 2:**

```
Input: nums = [2,4,6,4]
Output: 1
Explanation: For each index i in the range 1 <= i <= 2:
- The beauty of nums[1] equals 1.
- The beauty of nums[2] equals 0.
```

**Example 3:**

```
Input: nums = [3,2,1]
Output: 0
Explanation: For each index i in the range 1 <= i <= 1:
- The beauty of nums[1] equals 0.
```

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Use suffix/prefix arrays.
- prefix\[i\] records the maximum value in range (0, i - 1) inclusive.
- suffix\[i\] records the minimum value in range (i + 1, n - 1) inclusive.

## Similar Questions

- [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) (Easy)
- [分割数组](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/) (Medium)
- [有序三元组中的最大值 II](https://leetcode.cn/problems/maximum-value-of-an-ordered-triplet-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sumOfBeauties(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfBeauties(vector<int>& nums) {
        
    }
};
```
