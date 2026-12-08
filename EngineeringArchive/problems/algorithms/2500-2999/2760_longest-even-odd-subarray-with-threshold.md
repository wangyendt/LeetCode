---
id: "2760"
slug: "longest-even-odd-subarray-with-threshold"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 46.43174595443642
likes: 112
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-even-odd-subarray-with-threshold/"
leetcode_com_url: "https://leetcode.com/problems/longest-even-odd-subarray-with-threshold/"
---

# 2760. 最长奇偶子数组 / Longest Even Odd Subarray With Threshold

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `threshold` 。

请你从 `nums` 的子数组中找出以下标 `l` 开头、下标 `r` 结尾 `(0 <= l <= r < nums.length)` 且满足以下条件的 **最长子数组** ：

- `nums[l] % 2 == 0`
- 对于范围 `[l, r - 1]` 内的所有下标 `i` ，`nums[i] % 2 != nums[i + 1] % 2`
- 对于范围 `[l, r]` 内的所有下标 `i` ，`nums[i] <= threshold`

以整数形式返回满足题目要求的最长子数组的长度。

**注意：子数组** 是数组中的一个连续非空元素序列。

**示例 1：**

```
输入：nums = [3,2,5,4], threshold = 5
输出：3
解释：在这个示例中，我们选择从 l = 1 开始、到 r = 3 结束的子数组 => [2,5,4] ，满足上述条件。
因此，答案就是这个子数组的长度 3 。可以证明 3 是满足题目要求的最大长度。
```

**示例 2：**

```
输入：nums = [1,2], threshold = 2
输出：1
解释：
在这个示例中，我们选择从 l = 1 开始、到 r = 1 结束的子数组 => [2] 。
该子数组满足上述全部条件。可以证明 1 是满足题目要求的最大长度。
```

**示例 3：**

```
输入：nums = [2,3,4,5], threshold = 4
输出：3
解释：
在这个示例中，我们选择从 l = 0 开始、到 r = 2 结束的子数组 => [2,3,4] 。 
该子数组满足上述全部条件。
因此，答案就是这个子数组的长度 3 。可以证明 3 是满足题目要求的最大长度。
```

**提示：**

- ` 1 <= nums.length <= 100  `
- ` 1 <= nums[i] <= 100  `
- `1 <= threshold <= 100`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `threshold`.

Find the length of the **longest subarray** of `nums` starting at index `l` and ending at index `r` `(0 <= l <= r < nums.length)` that satisfies the following conditions:

- `nums[l] % 2 == 0`
- For all indices `i` in the range `[l, r - 1]`, `nums[i] % 2 != nums[i + 1] % 2`
- For all indices `i` in the range `[l, r]`, `nums[i] <= threshold`

Return *an integer denoting the length of the longest such subarray.*

**Note:** A **subarray** is a contiguous non-empty sequence of elements within an array.

**Example 1:**

```
Input: nums = [3,2,5,4], threshold = 5
Output: 3
Explanation: In this example, we can select the subarray that starts at l = 1 and ends at r = 3 => [2,5,4]. This subarray satisfies the conditions.
Hence, the answer is the length of the subarray, 3. We can show that 3 is the maximum possible achievable length.
```

**Example 2:**

```
Input: nums = [1,2], threshold = 2
Output: 1
Explanation: In this example, we can select the subarray that starts at l = 1 and ends at r = 1 => [2]. 
It satisfies all the conditions and we can show that 1 is the maximum possible achievable length.
```

**Example 3:**

```
Input: nums = [2,3,4,5], threshold = 4
Output: 3
Explanation: In this example, we can select the subarray that starts at l = 0 and ends at r = 2 => [2,3,4]. 
It satisfies all the conditions.
Hence, the answer is the length of the subarray, 3. We can show that 3 is the maximum possible achievable length.
```

**Constraints:**

- ` 1 <= nums.length <= 100  `
- ` 1 <= nums[i] <= 100  `
- `1 <= threshold <= 100`

## Hints

- Brute force all the possible subarrays and find the longest that satisfies the conditions.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestAlternatingSubarray(self, nums: List[int], threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestAlternatingSubarray(vector<int>& nums, int threshold) {
        
    }
};
```
