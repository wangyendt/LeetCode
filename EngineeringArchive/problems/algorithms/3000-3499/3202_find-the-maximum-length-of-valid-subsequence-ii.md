---
id: "3202"
slug: "find-the-maximum-length-of-valid-subsequence-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 59.36209901837864
likes: 50
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/"
---

# 3202. 找出有效子序列的最大长度 II / Find the Maximum Length of Valid Subsequence II

## 中文题目

给你一个整数数组 `nums` 和一个 **正** 整数 `k` 。

`nums` 的一个 子序列 `sub` 的长度为 `x` ，如果其满足以下条件，则称其为 **有效子序列** ：

- `(sub[0] + sub[1]) % k == (sub[1] + sub[2]) % k == ... == (sub[x - 2] + sub[x - 1]) % k`

返回 `nums` 的 **最长****有效子序列** 的长度。

**示例 1：**

**输入：**nums = \[1,2,3,4,5\], k = 2

**输出：**5

**解释：**

最长有效子序列是 `[1, 2, 3, 4, 5]` 。

**示例 2：**

**输入：**nums = \[1,4,2,3,1,4\], k = 3

**输出：**4

**解释：**

最长有效子序列是 `[1, 4, 1, 4]` 。

**提示：**

- `2 <= nums.length <= 103`
- `1 <= nums[i] <= 107`
- `1 <= k <= 103`

## English Statement

You are given an integer array `nums` and a **positive** integer `k`.

A subsequence `sub` of `nums` with length `x` is called **valid** if it satisfies:

- `(sub[0] + sub[1]) % k == (sub[1] + sub[2]) % k == ... == (sub[x - 2] + sub[x - 1]) % k.`

Return the length of the **longest** **valid** subsequence of `nums`.

**Example 1:**

**Input:** nums = \[1,2,3,4,5\], k = 2

**Output:** 5

**Explanation:**

The longest valid subsequence is `[1, 2, 3, 4, 5]`.

**Example 2:**

**Input:** nums = \[1,4,2,3,1,4\], k = 3

**Output:** 4

**Explanation:**

The longest valid subsequence is `[1, 4, 1, 4]`.

**Constraints:**

- `2 <= nums.length <= 103`
- `1 <= nums[i] <= 107`
- `1 <= k <= 103`

## Hints

- Fix the value of `(subs[0] + subs[1]) % k` from the `k` possible values. Let it be `val`.
- Let `dp[i]` store the maximum length of a subsequence with its last element `x` such that `x % k == i`.
- Answer for a subsequence ending at index `y` is `dp[(k + val - (y % k)) % k] + 1`.

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target/) (Medium)
- [找出有效子序列的最大长度 III](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumLength(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumLength(vector<int>& nums, int k) {
        
    }
};
```
