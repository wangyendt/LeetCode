---
id: "3430"
slug: "maximum-and-minimum-sums-of-at-most-size-k-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","math","monotonic-stack"]
ac_rate: 41.27951256664128
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-and-minimum-sums-of-at-most-size-k-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/maximum-and-minimum-sums-of-at-most-size-k-subarrays/"
---

# 3430. 最多 K 个元素的子数组的最值之和 / Maximum and Minimum Sums of at Most Size K Subarrays

## 中文题目

给你一个整数数组 `nums` 和一个 **正** 整数 `k` 。 返回 **最多** 有 `k` 个元素的所有子数组的 **最大** 和 **最小** 元素之和。

**子数组** 是数组中的一个连续、**非空** 的元素序列。

**示例 1：**

**输入：**nums = \[1,2,3\], k = 2

**输出：**20

**解释：**

最多 2 个元素的 `nums` 的子数组：

| 子数组 | 最小 | 最大 | 和 |
| --- | --- | --- | --- |
| `[1]` | 1 | 1 | 2 |
| `[2]` | 2 | 2 | 4 |
| `[3]` | 3 | 3 | 6 |
| `[1, 2]` | 1 | 2 | 3 |
| `[2, 3]` | 2 | 3 | 5 |
| **总和** |  |  | 20 |

输出为 20 。

**示例 2：**

**输入：**nums = \[1,-3,1\], k = 2

**输出：**-6

**解释：**

最多 2 个元素的 `nums` 的子数组：

| 子数组 | 最小 | 最大 | 和 |
| --- | --- | --- | --- |
| `[1]` | 1 | 1 | 2 |
| `[-3]` | -3 | -3 | -6 |
| `[1]` | 1 | 1 | 2 |
| `[1, -3]` | -3 | 1 | -2 |
| `[-3, 1]` | -3 | 1 | -2 |
| **总和** |  |  | -6 |

输出为 -6 。

**提示：**

- `1 <= nums.length <= 80000`
- `1 <= k <= nums.length`
- `-106 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums` and a **positive** integer `k`. Return the sum of the **maximum** and **minimum** elements of all subarrays with **at most** `k` elements.

**Example 1:**

**Input:** nums = \[1,2,3\], k = 2

**Output:** 20

**Explanation:**

The subarrays of `nums` with at most 2 elements are:

| **Subarray** | Minimum | Maximum | Sum |
| --- | --- | --- | --- |
| `[1]` | 1 | 1 | 2 |
| `[2]` | 2 | 2 | 4 |
| `[3]` | 3 | 3 | 6 |
| `[1, 2]` | 1 | 2 | 3 |
| `[2, 3]` | 2 | 3 | 5 |
| **Final Total** |  |  | 20 |

The output would be 20.

**Example 2:**

**Input:** nums = \[1,-3,1\], k = 2

**Output:** -6

**Explanation:**

The subarrays of `nums` with at most 2 elements are:

| **Subarray** | Minimum | Maximum | Sum |
| --- | --- | --- | --- |
| `[1]` | 1 | 1 | 2 |
| `[-3]` | -3 | -3 | -6 |
| `[1]` | 1 | 1 | 2 |
| `[1, -3]` | -3 | 1 | -2 |
| `[-3, 1]` | -3 | 1 | -2 |
| **Final Total** |  |  | -6 |

The output would be -6.

**Constraints:**

- `1 <= nums.length <= 80000`
- `1 <= k <= nums.length`
- `-106 <= nums[i] <= 106`

## Hints

- Use a monotonic stack.
- How can we calculate the number of subarrays where an element is the largest?
- Enforce the condition on size too.

## Similar Questions

- [下一个更大元素 II](https://leetcode.cn/problems/next-greater-element-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMaxSubarraySum(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minMaxSubarraySum(vector<int>& nums, int k) {
        
    }
};
```
