---
id: "3349"
slug: "adjacent-increasing-subarrays-detection-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 45.799264319495535
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/adjacent-increasing-subarrays-detection-i/"
leetcode_com_url: "https://leetcode.com/problems/adjacent-increasing-subarrays-detection-i/"
---

# 3349. 检测相邻递增子数组 I / Adjacent Increasing Subarrays Detection I

## 中文题目

给你一个由 `n` 个整数组成的数组 `nums` 和一个整数 `k`，请你确定是否存在 **两个** **相邻** 且长度为 `k` 的 **严格递增** 子数组。具体来说，需要检查是否存在从下标 `a` 和 `b` (`a < b`) 开始的 **两个** 子数组，并满足下述全部条件：

- 这两个子数组 `nums[a..a + k - 1]` 和 `nums[b..b + k - 1]` 都是 **严格递增** 的。
- 这两个子数组必须是 **相邻的**，即 `b = a + k`。

如果可以找到这样的 **两个** 子数组，请返回 `true`；否则返回 `false`。

**子数组** 是数组中的一个连续 **非空** 的元素序列。

**示例 1：**

**输入：**nums = \[2,5,7,8,9,2,3,4,3,1\], k = 3

**输出：**true

**解释：**

- 从下标 `2` 开始的子数组为 `[7, 8, 9]`，它是严格递增的。
- 从下标 `5` 开始的子数组为 `[2, 3, 4]`，它也是严格递增的。
- 两个子数组是相邻的，因此结果为 `true`。

**示例 2：**

**输入：**nums = \[1,2,3,4,4,4,4,5,6,7\], k = 5

**输出：**false

**提示：**

- `2 <= nums.length <= 100`
- `1 <= 2 * k <= nums.length`
- `-1000 <= nums[i] <= 1000`

## English Statement

Given an array `nums` of `n` integers and an integer `k`, determine whether there exist **two** **adjacent** subarrays of length `k` such that both subarrays are **strictly** **increasing**. Specifically, check if there are **two** subarrays starting at indices `a` and `b` (`a < b`), where:

- Both subarrays `nums[a..a + k - 1]` and `nums[b..b + k - 1]` are **strictly increasing**.
- The subarrays must be **adjacent**, meaning `b = a + k`.

Return `true` if it is *possible* to find **two** such subarrays, and `false` otherwise.

**Example 1:**

**Input:** nums = \[2,5,7,8,9,2,3,4,3,1\], k = 3

**Output:** true

**Explanation:**

- The subarray starting at index `2` is `[7, 8, 9]`, which is strictly increasing.
- The subarray starting at index `5` is `[2, 3, 4]`, which is also strictly increasing.
- These two subarrays are adjacent, so the result is `true`.

**Example 2:**

**Input:** nums = \[1,2,3,4,4,4,4,5,6,7\], k = 5

**Output:** false

**Constraints:**

- `2 <= nums.length <= 100`
- `1 < 2 * k <= nums.length`
- `-1000 <= nums[i] <= 1000`

## Hints

- Store the longest increasing subarray starting and ending at an index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasIncreasingSubarrays(vector<int>& nums, int k) {
        
    }
};
```
