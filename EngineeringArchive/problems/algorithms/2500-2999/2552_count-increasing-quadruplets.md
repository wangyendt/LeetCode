---
id: "2552"
slug: "count-increasing-quadruplets"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","array","dynamic-programming","enumeration","prefix-sum"]
ac_rate: 50.37203989008614
likes: 91
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-increasing-quadruplets/"
leetcode_com_url: "https://leetcode.com/problems/count-increasing-quadruplets/"
---

# 2552. 统计上升四元组 / Count Increasing Quadruplets

## 中文题目

给你一个长度为 `n` 下标从 **0** 开始的整数数组 `nums` ，它包含 `1` 到 `n` 的所有数字，请你返回上升四元组的数目。

如果一个四元组 `(i, j, k, l)` 满足以下条件，我们称它是上升的：

- `0 <= i < j < k < l < n` 且
- `nums[i] < nums[k] < nums[j] < nums[l]` 。

**示例 1：**

```
输入：nums = [1,3,2,4,5]
输出：2
解释：
- 当 i = 0 ，j = 1 ，k = 2 且 l = 3 时，有 nums[i] < nums[k] < nums[j] < nums[l] 。
- 当 i = 0 ，j = 1 ，k = 2 且 l = 4 时，有 nums[i] < nums[k] < nums[j] < nums[l] 。
没有其他的四元组，所以我们返回 2 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：0
解释：只存在一个四元组 i = 0 ，j = 1 ，k = 2 ，l = 3 ，但是 nums[j] < nums[k] ，所以我们返回 0 。
```

**提示：**

- `4 <= nums.length <= 4000`
- `1 <= nums[i] <= nums.length`
- `nums` 中所有数字 **互不相同** ，`nums` 是一个排列。

## English Statement

Given a **0-indexed** integer array `nums` of size `n` containing all numbers from `1` to `n`, return *the number of increasing quadruplets*.

A quadruplet `(i, j, k, l)` is increasing if:

- `0 <= i < j < k < l < n`, and
- `nums[i] < nums[k] < nums[j] < nums[l]`.

**Example 1:**

```
Input: nums = [1,3,2,4,5]
Output: 2
Explanation: 
- When i = 0, j = 1, k = 2, and l = 3, nums[i] < nums[k] < nums[j] < nums[l].
- When i = 0, j = 1, k = 2, and l = 4, nums[i] < nums[k] < nums[j] < nums[l]. 
There are no other quadruplets, so we return 2.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: 0
Explanation: There exists only one quadruplet with i = 0, j = 1, k = 2, l = 3, but since nums[j] < nums[k], we return 0.
```

**Constraints:**

- `4 <= nums.length <= 4000`
- `1 <= nums[i] <= nums.length`
- All the integers of `nums` are **unique**. `nums` is a permutation.

## Hints

- Can you loop over all possible (j, k) and find the answer?
- We can pre-compute all possible (i, j) and (k, l) and store them in 2 matrices.
- The answer will the sum of prefix\[j\]\[k\] \* suffix\[k\]\[j\].

## Similar Questions

- [递增的三元子序列](https://leetcode.cn/problems/increasing-triplet-subsequence/) (Medium)
- [统计特殊四元组](https://leetcode.cn/problems/count-special-quadruplets/) (Easy)
- [统计数组中好三元组数目](https://leetcode.cn/problems/count-good-triplets-in-an-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countQuadruplets(vector<int>& nums) {
        
    }
};
```
