---
id: "3209"
slug: "number-of-subarrays-with-and-value-of-k"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","segment-tree","array","binary-search"]
ac_rate: 36.25666638449166
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-subarrays-with-and-value-of-k/"
leetcode_com_url: "https://leetcode.com/problems/number-of-subarrays-with-and-value-of-k/"
---

# 3209. 子数组按位与值为 K 的数目 / Number of Subarrays With AND Value of K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你返回 `nums` 中有多少个子数组满足：子数组中所有元素按位 `AND` 的结果为 `k` 。

**示例 1：**

**输入：**nums = \[1,1,1\], k = 1

**输出：**6

**解释：**

所有子数组都只含有元素 1 。

**示例 2：**

**输入：**nums = \[1,1,2\], k = 1

**输出：**3

**解释：**

按位 `AND` 值为 1 的子数组包括：`[1,1,2]`, `[1,1,2]`, `[1,1,2]` 。

**示例 3：**

**输入：**nums = \[1,2,3\], k = 2

**输出：**2

**解释：**

按位 `AND` 值为 2 的子数组包括：`[1,2,3]`, `[1,2,3]` 。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i], k <= 109`

## English Statement

Given an array of integers `nums` and an integer `k`, return the number of subarrays of `nums` where the bitwise `AND` of the elements of the subarray equals `k`.

**Example 1:**

**Input:** nums = \[1,1,1\], k = 1

**Output:** 6

**Explanation:**

All subarrays contain only 1's.

**Example 2:**

**Input:** nums = \[1,1,2\], k = 1

**Output:** 3

**Explanation:**

Subarrays having an `AND` value of 1 are: `[1,1,2]`, `[1,1,2]`, `[1,1,2]`.

**Example 3:**

**Input:** nums = \[1,2,3\], k = 2

**Output:** 2

**Explanation:**

Subarrays having an `AND` value of 2 are: `[1,2,3]`, `[1,2,3]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i], k <= 109`

## Hints

- Let’s say we want to count the number of pairs `(l, r)` such that `nums[l] & nums[l + 1] & … & nums[r] == k`.
- Fix the left index `l`.
- Note that if you increase `r` for a fixed `l`, then the AND value of the subarray either decreases or remains unchanged.
- Therefore, consider using binary search.
- To calculate the AND value of a subarray, use sparse tables.

## Similar Questions

_No similar questions listed._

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
