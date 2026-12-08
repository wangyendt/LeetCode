---
id: "3097"
slug: "shortest-subarray-with-or-at-least-k-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","sliding-window"]
ac_rate: 51.81748661738465
likes: 55
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-subarray-with-or-at-least-k-ii/"
leetcode_com_url: "https://leetcode.com/problems/shortest-subarray-with-or-at-least-k-ii/"
---

# 3097. 或值至少为 K 的最短子数组 II / Shortest Subarray With OR at Least K II

## 中文题目

给你一个 **非负** 整数数组 `nums` 和一个整数 `k` 。

如果一个数组中所有元素的按位或运算 `OR` 的值 **至少** 为 `k` ，那么我们称这个数组是 **特别的** 。

请你返回 `nums` 中 **最短特别非空** 子数组的长度，如果特别子数组不存在，那么返回 `-1` 。

**示例 1：**

**输入：**nums = \[1,2,3\], k = 2

**输出：**1

**解释：**

子数组 `[3]` 的按位 `OR` 值为 `3` ，所以我们返回 `1` 。

**示例 2：**

**输入：**nums = \[2,1,8\], k = 10

**输出：**3

**解释：**

子数组 `[2,1,8]` 的按位 `OR` 值为 `11` ，所以我们返回 `3` 。

**示例 3：**

**输入：**nums = \[1,2\], k = 0

**输出：**1

**解释：**

子数组 `[1]` 的按位 `OR` 值为 `1` ，所以我们返回 `1` 。

**提示：**

- `1 <= nums.length <= 2 * 105`
- `0 <= nums[i] <= 109`
- `0 <= k <= 109`

## English Statement

You are given an array `nums` of **non-negative** integers and an integer `k`.

An array is called **special** if the bitwise `OR` of all of its elements is **at least** `k`.

Return *the length of the **shortest** **special** **non-empty** subarray of* `nums`, *or return* `-1` *if no special subarray exists*.

**Example 1:**

**Input:** nums = \[1,2,3\], k = 2

**Output:** 1

**Explanation:**

The subarray `[3]` has `OR` value of `3`. Hence, we return `1`.

**Example 2:**

**Input:** nums = \[2,1,8\], k = 10

**Output:** 3

**Explanation:**

The subarray `[2,1,8]` has `OR` value of `11`. Hence, we return `3`.

**Example 3:**

**Input:** nums = \[1,2\], k = 0

**Output:** 1

**Explanation:**

The subarray `[1]` has `OR` value of `1`. Hence, we return `1`.

**Constraints:**

- `1 <= nums.length <= 2 * 105`
- `0 <= nums[i] <= 109`
- `0 <= k <= 109`

## Hints

- For each `nums[i]`, we can maintain each subarray’s bitwise `OR` result ending with it.
- The property of bitwise `OR` is that it never unsets any bits and only sets new bits
- So the number of different results for each `nums[i]` is at most the number of bits 32.

## Similar Questions

- [和等于 k 的最长子数组长度](https://leetcode.cn/problems/maximum-size-subarray-sum-equals-k/) (Medium)
- [和至少为 K 的最短子数组](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumSubarrayLength(vector<int>& nums, int k) {
        
    }
};
```
