---
id: "448"
slug: "find-all-numbers-disappeared-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 65.57176433095646
likes: 1447
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/"
---

# 448. 找到所有数组中消失的数字 / Find All Numbers Disappeared in an Array

## 中文题目

给你一个含 `n` 个整数的数组 `nums` ，其中 `nums[i]` 在区间 `[1, n]` 内。请你找出所有在 `[1, n]` 范围内但没有出现在 `nums` 中的数字，并以数组的形式返回结果。

**示例 1：**

```
输入：nums = [4,3,2,7,8,2,3,1]
输出：[5,6]
```

**示例 2：**

```
输入：nums = [1,1]
输出：[2]
```

**提示：**

- `n == nums.length`
- `1 <= n <= 105`
- `1 <= nums[i] <= n`

**进阶：**你能在不使用额外空间且时间复杂度为 `O(n)` 的情况下解决这个问题吗? 你可以假定返回的数组不算在额外空间内。

## English Statement

Given an array `nums` of `n` integers where `nums[i]` is in the range `[1, n]`, return *an array of all the integers in the range* `[1, n]` *that do not appear in* `nums`.

**Example 1:**

```
Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]
```

**Example 2:**

```
Input: nums = [1,1]
Output: [2]
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 105`
- `1 <= nums[i] <= n`

**Follow up:** Could you do it without extra space and in `O(n)` runtime? You may assume the returned list does not count as extra space.

## Hints

- This is a really easy problem if you decide to use additional memory. For those trying to write an initial solution using additional memory, think **counters!**
- However, the trick really is to not use any additional space than what is already available to use. Sometimes, multiple passes over the input array help find the solution. However, there's an interesting piece of information in this problem that makes it easy to re-use the input array itself for the solution.
- The problem specifies that the numbers in the array will be in the range \[1, n\] where n is the number of elements in the array. Can we use this information and modify the array in-place somehow to find what we need?

## Similar Questions

- [缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive/) (Hard)
- [数组中重复的数据](https://leetcode.cn/problems/find-all-duplicates-in-an-array/) (Medium)
- [找出不同的二进制字符串](https://leetcode.cn/problems/find-unique-binary-string/) (Medium)
- [向数组中追加 K 个整数](https://leetcode.cn/problems/append-k-integers-with-minimal-sum/) (Medium)
- [替换数组中的元素](https://leetcode.cn/problems/replace-elements-in-an-array/) (Medium)
- [从一个范围内选择最多整数 I](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-i/) (Medium)
- [从一个范围内选择最多整数 II](https://leetcode.cn/problems/maximum-number-of-integers-to-choose-from-a-range-ii/) (Medium)
- [找到所有数组中消失的数字 II](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array-ii/) (Medium)
- [找到所有数组中消失的数字 III](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findDisappearedNumbers(vector<int>& nums) {
        
    }
};
```
