---
id: "493"
slug: "reverse-pairs"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","binary-search","divide-and-conquer","ordered-set","treap","merge-sort"]
ac_rate: 39.237050752504395
likes: 510
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-pairs/"
leetcode_com_url: "https://leetcode.com/problems/reverse-pairs/"
---

# 493. 翻转对 / Reverse Pairs

## 中文题目

给定一个数组 `nums` ，如果 `i < j` 且 `nums[i] > 2*nums[j]` 我们就将 `(i, j)` 称作一个***重要翻转对***。

你需要返回给定数组中的重要翻转对的数量。

**示例 1:**

```
输入: [1,3,2,3,1]
输出: 2
```

**示例 2:**

```
输入: [2,4,3,5,1]
输出: 3
```

**注意:**

1. 给定数组的长度不会超过`50000`。
2. 输入数组中的所有数字都在32位整数的表示范围内。

## English Statement

Given an integer array `nums`, return *the number of **reverse pairs** in the array*.

A **reverse pair** is a pair `(i, j)` where:

- `0 <= i < j < nums.length` and
- `nums[i] > 2 * nums[j]`.

**Example 1:**

```
Input: nums = [1,3,2,3,1]
Output: 2
Explanation: The reverse pairs are:
(1, 4) --> nums[1] = 3, nums[4] = 1, 3 > 2 * 1
(3, 4) --> nums[3] = 3, nums[4] = 1, 3 > 2 * 1
```

**Example 2:**

```
Input: nums = [2,4,3,5,1]
Output: 3
Explanation: The reverse pairs are:
(1, 4) --> nums[1] = 4, nums[4] = 1, 4 > 2 * 1
(2, 4) --> nums[2] = 3, nums[4] = 1, 3 > 2 * 1
(3, 4) --> nums[3] = 5, nums[4] = 1, 5 > 2 * 1
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `-231 <= nums[i] <= 231 - 1`

## Hints

- Use the merge-sort technique.
- Divide the array into two parts and sort them.
- For each integer in the first part, count the number of integers that satisfy the condition from the second part. Use the pointer to help you in the counting process.

## Similar Questions

- [计算右侧小于当前元素的个数](https://leetcode.cn/problems/count-of-smaller-numbers-after-self/) (Hard)
- [区间和的个数](https://leetcode.cn/problems/count-of-range-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int reversePairs(vector<int>& nums) {
        
    }
};
```
