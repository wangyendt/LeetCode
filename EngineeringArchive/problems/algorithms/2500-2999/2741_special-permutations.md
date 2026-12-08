---
id: "2741"
slug: "special-permutations"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask"]
ac_rate: 52.38657344350616
likes: 102
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/special-permutations/"
leetcode_com_url: "https://leetcode.com/problems/special-permutations/"
---

# 2741. 特别的排列 / Special Permutations

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，它包含 `n` 个 **互不相同** 的正整数。如果 `nums` 的一个排列满足以下条件，我们称它是一个特别的排列：

- 对于 `0 <= i < n - 1` 的下标 `i` ，要么 `nums[i] % nums[i+1] == 0` ，要么 `nums[i+1] % nums[i] == 0` 。

请你返回特别排列的总数目，由于答案可能很大，请将它对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：nums = [2,3,6]
输出：2
解释：[3,6,2] 和 [2,6,3] 是 nums 两个特别的排列。
```

**示例 2：**

```
输入：nums = [1,4,3]
输出：2
解释：[3,1,4] 和 [4,1,3] 是 nums 两个特别的排列。
```

**提示：**

- `2 <= nums.length <= 14`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums` containing `n` **distinct** positive integers. A permutation of `nums` is called special if:

- For all indexes `0 <= i < n - 1`, either `nums[i] % nums[i+1] == 0` or `nums[i+1] % nums[i] == 0`.

Return *the total number of special permutations.* As the answer could be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: nums = [2,3,6]
Output: 2
Explanation: [3,6,2] and [2,6,3] are the two special permutations of nums.
```

**Example 2:**

```
Input: nums = [1,4,3]
Output: 2
Explanation: [3,1,4] and [4,1,3] are the two special permutations of nums.
```

**Constraints:**

- `2 <= nums.length <= 14`
- `1 <= nums[i] <= 109`

## Hints

- Can we solve this problem using DP with bit masking?
- You just need two states in DP which are last\_ind in the permutation and the mask of numbers already used.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def specialPerm(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int specialPerm(vector<int>& nums) {
        
    }
};
```
