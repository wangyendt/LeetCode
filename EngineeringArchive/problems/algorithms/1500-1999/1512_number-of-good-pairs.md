---
id: "1512"
slug: "number-of-good-pairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 80.75916281734803
likes: 291
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-good-pairs/"
leetcode_com_url: "https://leetcode.com/problems/number-of-good-pairs/"
---

# 1512. 好数对的数目 / Number of Good Pairs

## 中文题目

给你一个整数数组 `nums` 。

如果一组数字 `(i,j)` 满足 `nums[i]` == `nums[j]` 且 `i` < `j` ，就可以认为这是一组 **好数对** 。

返回好数对的数目。

**示例 1：**

```
输入：nums = [1,2,3,1,1,3]
输出：4
解释：有 4 组好数对，分别是 (0,3), (0,4), (3,4), (2,5) ，下标从 0 开始
```

**示例 2：**

```
输入：nums = [1,1,1,1]
输出：6
解释：数组中的每组数字都是好数对
```

**示例 3：**

```
输入：nums = [1,2,3]
输出：0
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

Given an array of integers `nums`, return *the number of **good pairs***.

A pair `(i, j)` is called *good* if `nums[i] == nums[j]` and `i` < `j`.

**Example 1:**

```
Input: nums = [1,2,3,1,1,3]
Output: 4
Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.
```

**Example 2:**

```
Input: nums = [1,1,1,1]
Output: 6
Explanation: Each pair in the array are good.
```

**Example 3:**

```
Input: nums = [1,2,3]
Output: 0
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Count how many times each number appears. If a number appears n times, then n \* (n – 1) // 2 good pairs can be made with this number.

## Similar Questions

- [可互换矩形的组数](https://leetcode.cn/problems/number-of-pairs-of-interchangeable-rectangles/) (Medium)
- [求以相同字母开头和结尾的子串总数](https://leetcode.cn/problems/substrings-that-begin-and-end-with-the-same-letter/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numIdenticalPairs(vector<int>& nums) {
        
    }
};
```
