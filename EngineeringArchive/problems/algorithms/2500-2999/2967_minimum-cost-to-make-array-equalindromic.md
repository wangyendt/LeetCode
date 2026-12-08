---
id: "2967"
slug: "minimum-cost-to-make-array-equalindromic"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","binary-search","sorting"]
ac_rate: 25.36835687430139
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-array-equalindromic/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-array-equalindromic/"
---

# 2967. 使数组成为等数数组的最小代价 / Minimum Cost to Make Array Equalindromic

## 中文题目

给你一个整数数组 `nums`。

在一次 **操作** 中，你可以选择一个下标 `i`，并将 `nums[i]` 加 `1` 或减 `1`。

返回将 `nums` 中每个元素都变为 **相同** 的 正回文整数 所需的 **最小** 操作数。

**示例 1：**

```
输入：nums = [1,2,3,4,5]
输出：6
解释：增加 nums[0] 两次和 nums[1] 一次，然后减少 nums[3] 一次和 nums[4] 两次。经过 6 次操作，nums 变为 [3,3,3,3,3]，3 是一个正回文整数。
可以证明这是所需的最小操作次数。
```

**示例 2：**

```
输入：nums = [10,12,13,14,15]
输出：11
解释：增加 nums[0] 一次，然后分别减少 nums[1]、nums[2]、nums[3] 和 nums[4] 1、2、3 和 4 次。经过 11 次操作后，nums 变为 [11,11,11,11,11]，11 是一个正回文整数。
可以证明这是所需的最小操作次数。
```

**示例 3 ：**

```
输入：nums = [22,33,22,33,22]
输出：22
解释：减少 nums[1] 和 nums[3] 各 11 次。经过 22 次操作，nums 变为 [22,22,22,22,22]，22 是一个正回文整数。
可以证明这是所需的最小操作次数。
```

**提示：**

- `1 <= n <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

In one **operation**, you may choose an index `i` and either increment or decrement `nums[i]` by 1.

Return the **minimum** number of operations required to make every element in `nums` **equal** to the **same** positive palindromic integer.

**Example 1:**

```
Input: nums = [1,2,3,4,5]
Output: 6
Explanation: Increment nums[0] twice and nums[1] once, then decrement nums[3] once and nums[4] twice. After 6 operations, nums becomes [3,3,3,3,3], and 3 is a positive palindromic integer.
It can be shown that this is the minimum number of operations required.
```

**Example 2:**

```
Input: nums = [10,12,13,14,15]
Output: 11
Explanation: Increment nums[0] once, then decrement nums[1], nums[2], nums[3], and nums[4] by 1, 2, 3, and 4, respectively. After 11 operations, nums becomes [11,11,11,11,11], and 11 is a positive palindromic integer.
It can be shown that this is the minimum number of operations required.
```

**Example 3:**

```
Input: nums = [22,33,22,33,22]
Output: 22
Explanation: Decrement nums[1] and nums[3] by 11 each. After 22 operations, nums becomes [22,22,22,22,22], and 22 is a positive palindromic integer.
It can be shown that this is the minimum number of operations required.
```

**Constraints:**

- `1 <= n <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Find the median of `nums` after sorting it (if the length is even, we can select any number from the two in the middle). Let’s call it `m`.
- Try the smallest palindromic number that is larger than or equal to `m` (if any) and the largest palindromic number that is smaller than or equal to `m` (if any). These two values are the candidate palindromic numbers for values of all indices.
- We can use math constructions to construct the two palindromic numbers in `O(log(m) / 2)` time or we can do it using brute-force by starting from m and checking smaller and larger values in `O(sqrt(10log(m)))`.
- It is also possible to just generate all palindromic numbers using recursion in `O(sqrt(109log(109))`.

## Similar Questions

- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)
- [使数组相等的最小开销](https://leetcode.cn/problems/minimum-cost-to-make-array-equal/) (Hard)
- [使每个元素变为回文数的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-make-every-element-palindromic/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumCost(vector<int>& nums) {
        
    }
};
```
