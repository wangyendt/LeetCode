---
id: "2717"
slug: "semi-ordered-permutation"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 79.37849634228807
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/semi-ordered-permutation/"
leetcode_com_url: "https://leetcode.com/problems/semi-ordered-permutation/"
---

# 2717. 半有序排列 / Semi-Ordered Permutation

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的整数排列 `nums` 。

如果排列的第一个数字等于 `1` 且最后一个数字等于 `n` ，则称其为 **半有序排列** 。你可以执行多次下述操作，直到将 `nums` 变成一个 **半有序排列** ：

- 选择 `nums` 中相邻的两个元素，然后交换它们。

返回使 `nums` 变成 **半有序排列** 所需的最小操作次数。

**排列** 是一个长度为 `n` 的整数序列，其中包含从 `1` 到 `n` 的每个数字恰好一次。

**示例 1：**

```
输入：nums = [2,1,4,3]
输出：2
解释：可以依次执行下述操作得到半有序排列：
1 - 交换下标 0 和下标 1 对应元素。排列变为 [1,2,4,3] 。
2 - 交换下标 2 和下标 3 对应元素。排列变为 [1,2,3,4] 。
可以证明，要让 nums 成为半有序排列，不存在执行操作少于 2 次的方案。
```

**示例 2：**

```
输入：nums = [2,4,1,3]
输出：3
解释：
可以依次执行下述操作得到半有序排列：
1 - 交换下标 1 和下标 2 对应元素。排列变为 [2,1,4,3] 。
2 - 交换下标 0 和下标 1 对应元素。排列变为 [1,2,4,3] 。
3 - 交换下标 2 和下标 3 对应元素。排列变为 [1,2,3,4] 。
可以证明，要让 nums 成为半有序排列，不存在执行操作少于 3 次的方案。
```

**示例 3：**

```
输入：nums = [1,3,4,2,5]
输出：0
解释：这个排列已经是一个半有序排列，无需执行任何操作。
```

**提示：**

- `2 <= nums.length == n <= 50`
- `1 <= nums[i] <= 50`
- `nums` 是一个 **排列**

## English Statement

You are given a **0-indexed** permutation of `n` integers `nums`.

A permutation is called **semi-ordered** if the first number equals `1` and the last number equals `n`. You can perform the below operation as many times as you want until you make `nums` a **semi-ordered** permutation:

- Pick two adjacent elements in `nums`, then swap them.

Return *the minimum number of operations to make* `nums` *a **semi-ordered permutation***.

A **permutation** is a sequence of integers from `1` to `n` of length `n` containing each number exactly once.

**Example 1:**

```
Input: nums = [2,1,4,3]
Output: 2
Explanation: We can make the permutation semi-ordered using these sequence of operations: 
1 - swap i = 0 and j = 1. The permutation becomes [1,2,4,3].
2 - swap i = 2 and j = 3. The permutation becomes [1,2,3,4].
It can be proved that there is no sequence of less than two operations that make nums a semi-ordered permutation. 
```

**Example 2:**

```
Input: nums = [2,4,1,3]
Output: 3
Explanation: We can make the permutation semi-ordered using these sequence of operations:
1 - swap i = 1 and j = 2. The permutation becomes [2,1,4,3].
2 - swap i = 0 and j = 1. The permutation becomes [1,2,4,3].
3 - swap i = 2 and j = 3. The permutation becomes [1,2,3,4].
It can be proved that there is no sequence of less than three operations that make nums a semi-ordered permutation.
```

**Example 3:**

```
Input: nums = [1,3,4,2,5]
Output: 0
Explanation: The permutation is already a semi-ordered permutation.
```

**Constraints:**

- `2 <= nums.length == n <= 50`
- `1 <= nums[i] <= 50`
- `nums is a permutation.`

## Hints

- Find the index of elements 1 and n.
- Let x be the position of 1 and y be the position of n. the answer is x + (n-y-1) if x < y and x + (n-y-1) - 1 if x > y.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int semiOrderedPermutation(vector<int>& nums) {
        
    }
};
```
