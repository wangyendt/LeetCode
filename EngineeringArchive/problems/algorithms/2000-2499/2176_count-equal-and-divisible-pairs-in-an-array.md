---
id: "2176"
slug: "count-equal-and-divisible-pairs-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 81.00340056831416
likes: 50
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-equal-and-divisible-pairs-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/count-equal-and-divisible-pairs-in-an-array/"
---

# 2176. 统计数组中相等且可以被整除的数对 / Count Equal and Divisible Pairs in an Array

## 中文题目

给你一个下标从 **0** 开始长度为 `n` 的整数数组 `nums` 和一个整数 `k` ，请你返回满足 `0 <= i < j < n` ，`nums[i] == nums[j]` 且 `(i * j)` 能被 `k` 整除的数对 `(i, j)` 的 **数目** 。

**示例 1：**

```
输入：nums = [3,1,2,2,2,1,3], k = 2
输出：4
解释：
总共有 4 对数符合所有要求：
- nums[0] == nums[6] 且 0 * 6 == 0 ，能被 2 整除。
- nums[2] == nums[3] 且 2 * 3 == 6 ，能被 2 整除。
- nums[2] == nums[4] 且 2 * 4 == 8 ，能被 2 整除。
- nums[3] == nums[4] 且 3 * 4 == 12 ，能被 2 整除。
```

**示例 2：**

```
输入：nums = [1,2,3,4], k = 1
输出：0
解释：由于数组中没有重复数值，所以没有数对 (i,j) 符合所有要求。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i], k <= 100`

## English Statement

Given a **0-indexed** integer array `nums` of length `n` and an integer `k`, return *the **number of pairs*** `(i, j)` *where* `0 <= i < j < n`, *such that* `nums[i] == nums[j]` *and* `(i * j)` *is divisible by* `k`.

**Example 1:**

```
Input: nums = [3,1,2,2,2,1,3], k = 2
Output: 4
Explanation:
There are 4 pairs that meet all the requirements:
- nums[0] == nums[6], and 0 * 6 == 0, which is divisible by 2.
- nums[2] == nums[3], and 2 * 3 == 6, which is divisible by 2.
- nums[2] == nums[4], and 2 * 4 == 8, which is divisible by 2.
- nums[3] == nums[4], and 3 * 4 == 12, which is divisible by 2.
```

**Example 2:**

```
Input: nums = [1,2,3,4], k = 1
Output: 0
Explanation: Since no value in nums is repeated, there are no pairs (i,j) that meet all the requirements.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i], k <= 100`

## Hints

- For every possible pair of indices (i, j) where i < j, check if it satisfies the given conditions.

## Similar Questions

- [差的绝对值为 K 的数对数目](https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/) (Easy)
- [统计坏数对的数目](https://leetcode.cn/problems/count-number-of-bad-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPairs(vector<int>& nums, int k) {
        
    }
};
```
