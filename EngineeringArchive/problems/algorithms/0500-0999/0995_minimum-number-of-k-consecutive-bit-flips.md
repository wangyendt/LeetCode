---
id: "995"
slug: "minimum-number-of-k-consecutive-bit-flips"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","queue","array","prefix-sum","sliding-window","brute-force-search"]
ac_rate: 55.92618515167552
likes: 317
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-k-consecutive-bit-flips/"
---

# 995. K 连续位的最小翻转次数 / Minimum Number of K Consecutive Bit Flips

## 中文题目

给定一个二进制数组 `nums` 和一个整数 `k` 。

**k位翻转** 就是从 `nums` 中选择一个长度为 `k` 的 **子数组** ，同时把子数组中的每一个 `0` 都改成 `1` ，把子数组中的每一个 `1` 都改成 `0` 。

返回数组中不存在 `0` 所需的最小 **k位翻转** 次数。如果不可能，则返回 `-1` 。

**子数组** 是数组的 **连续** 部分。

**示例 1：**

```
输入：nums = [0,1,0], K = 1
输出：2
解释：先翻转 A[0]，然后翻转 A[2]。
```

**示例 2：**

```
输入：nums = [1,1,0], K = 2
输出：-1
解释：无论我们怎样翻转大小为 2 的子数组，我们都不能使数组变为 [1,1,1]。
```

**示例 3：**

```
输入：nums = [0,0,0,1,0,1,1,0], K = 3
输出：3
解释：
翻转 A[0],A[1],A[2]: A变成 [1,1,1,1,0,1,1,0]
翻转 A[4],A[5],A[6]: A变成 [1,1,1,1,1,0,0,0]
翻转 A[5],A[6],A[7]: A变成 [1,1,1,1,1,1,1,1]
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= k <= nums.length`

## English Statement

You are given a binary array `nums` and an integer `k`.

A **k-bit flip** is choosing a **subarray** of length `k` from `nums` and simultaneously changing every `0` in the subarray to `1`, and every `1` in the subarray to `0`.

Return *the minimum number of **k-bit flips** required so that there is no* `0` *in the array*. If it is not possible, return `-1`.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [0,1,0], k = 1
Output: 2
Explanation: Flip nums[0], then flip nums[2].
```

**Example 2:**

```
Input: nums = [1,1,0], k = 2
Output: -1
Explanation: No matter how we flip subarrays of size 2, we cannot make the array become [1,1,1].
```

**Example 3:**

```
Input: nums = [0,0,0,1,0,1,1,0], k = 3
Output: 3
Explanation: 
Flip nums[0],nums[1],nums[2]: nums becomes [1,1,1,1,0,1,1,0]
Flip nums[4],nums[5],nums[6]: nums becomes [1,1,1,1,1,0,0,0]
Flip nums[5],nums[6],nums[7]: nums becomes [1,1,1,1,1,1,1,1]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= k <= nums.length`

## Hints

_No hints available._

## Similar Questions

- [灯泡开关](https://leetcode.cn/problems/bulb-switcher/) (Medium)
- [移除所有载有违禁货物车厢所需的最少时间](https://leetcode.cn/problems/minimum-time-to-remove-all-cars-containing-illegal-goods/) (Hard)
- [应用操作后不同二进制字符串的数量](https://leetcode.cn/problems/number-of-distinct-binary-strings-after-applying-operations/) (Medium)
- [使二进制数组全部等于 1 的最少操作次数 I](https://leetcode.cn/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/) (Medium)
- [仅含置位位的最小整数](https://leetcode.cn/problems/smallest-number-with-all-set-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minKBitFlips(vector<int>& nums, int k) {
        
    }
};
```
