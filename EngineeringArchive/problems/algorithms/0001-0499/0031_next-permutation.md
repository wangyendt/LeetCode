---
id: "31"
slug: "next-permutation"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 43.48467132309001
likes: 2951
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/next-permutation/"
leetcode_com_url: "https://leetcode.com/problems/next-permutation/"
---

# 31. 下一个排列 / Next Permutation

## 中文题目

整数数组的一个 **排列** 就是将其所有成员以序列或线性顺序排列。

- 例如，`arr = [1, 2, 3]` ，以下这些都可以视作 `arr` 的排列：`[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]` 。

整数数组的 **下一个排列** 是指其整数的下一个字典序更大的排列。更正式地，如果数组的所有排列根据其字典顺序从小到大排列在一个容器中，那么数组的 **下一个排列** 就是在这个有序容器中排在它后面的那个排列。如果不存在下一个更大的排列，那么这个数组必须重排为字典序最小的排列（即，其元素按升序排列）。

- `arr = [1, 2, 3]` 的下一个排列是 `[1, 3, 2]` 。
- `arr = [2, 3, 1]` 的下一个排列是 `[3, 1, 2]` 。
- `arr = [3, 2, 1]` 的下一个排列是 `[1, 2, 3]` ，因为 `[3, 2, 1]` 不存在一个字典序更大的排列。

给你一个整数数组 `nums` ，找出 `nums` 的下一个排列。

必须**[原地](https://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95)**修改，只允许使用额外常数空间。

**示例 1：**

```
输入：nums = [1,2,3]
输出：[1,3,2]
```

**示例 2：**

```
输入：nums = [3,2,1]
输出：[1,2,3]
```

**示例 3：**

```
输入：nums = [1,1,5]
输出：[1,5,1]
```

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## English Statement

A **permutation** of an array of integers is an arrangement of its members into a sequence or linear order.

- For example, for `arr = [1, 2, 3]`, the following are all the permutations of `arr`: `[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]`.

The **next permutation** of an array of integers is the next lexicographically greater permutation of its integer. More formally, if all the permutations of the array are sorted in one container according to their lexicographical order, then the **next permutation** of that array is the permutation that follows it in the sorted container. If such arrangement is not possible, the array must be rearranged as the lowest possible order (i.e., sorted in ascending order).

Examples:

- The next permutation of `arr = [1, 2, 3]` is `[1, 3, 2]`.
- The next permutation of `arr = [2, 3, 1]` is `[3, 1, 2]`.
- The next permutation of `arr = [3, 2, 1]` is `[1, 2, 3]` because `[3, 2, 1]` does not have a lexicographical larger rearrangement.

Given an array of integers `nums`, *find the next permutation of* `nums`.

The replacement must be **[in place](http://en.wikipedia.org/wiki/In-place_algorithm)** and use only constant extra memory.

**Example 1:**

```
Input: nums = [1,2,3]
Output: [1,3,2]
```

**Example 2:**

```
Input: nums = [3,2,1]
Output: [1,2,3]
```

**Example 3:**

```
Input: nums = [1,1,5]
Output: [1,5,1]
```

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Hints

_No hints available._

## Similar Questions

- [全排列](https://leetcode.cn/problems/permutations/) (Medium)
- [全排列 II](https://leetcode.cn/problems/permutations-ii/) (Medium)
- [排列序列](https://leetcode.cn/problems/permutation-sequence/) (Hard)
- [回文排列 II](https://leetcode.cn/problems/palindrome-permutation-ii/) (Medium)
- [邻位交换的最小次数](https://leetcode.cn/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void nextPermutation(vector<int>& nums) {
        
    }
};
```
