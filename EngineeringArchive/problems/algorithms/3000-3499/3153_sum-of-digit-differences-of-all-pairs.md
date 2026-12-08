---
id: "3153"
slug: "sum-of-digit-differences-of-all-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 54.28871967254351
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-digit-differences-of-all-pairs/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-digit-differences-of-all-pairs/"
---

# 3153. 所有数对中数位差之和 / Sum of Digit Differences of All Pairs

## 中文题目

你有一个数组 `nums` ，它只包含 **正** 整数，所有正整数的数位长度都 **相同** 。

两个整数的 **数位差** 指的是两个整数 **相同** 位置上不同数字的数目。

请你返回 `nums` 中 **所有** 整数对里，**数位差之和。**

**示例 1：**

**输入：**nums = \[13,23,12\]

**输出：**4

**解释：**  
 计算过程如下：  
 - **1**3 和 **2**3 的数位差为 1 。  
 - 1**3** 和 1**2** 的数位差为 1 。  
 - **23** 和 **12** 的数位差为 2 。  
 所以所有整数数对的数位差之和为 `1 + 1 + 2 = 4` 。

**示例 2：**

**输入：**nums = \[10,10,10,10\]

**输出：**0

**解释：**  
 数组中所有整数都相同，所以所有整数数对的数位不同之和为 0 。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] < 109`
- `nums` 中的整数都有相同的数位长度。

## English Statement

You are given an array `nums` consisting of **positive** integers where all integers have the **same** number of digits.

The **digit difference** between two integers is the *count* of different digits that are in the **same** position in the two integers.

Return the **sum** of the **digit differences** between **all** pairs of integers in `nums`.

**Example 1:**

**Input:** nums = \[13,23,12\]

**Output:** 4

**Explanation:**  
 We have the following:  
 - The digit difference between **1**3 and **2**3 is 1.  
 - The digit difference between 1**3** and 1**2** is 1.  
 - The digit difference between **23** and **12** is 2.  
 So the total sum of digit differences between all pairs of integers is `1 + 1 + 2 = 4`.

**Example 2:**

**Input:** nums = \[10,10,10,10\]

**Output:** 0

**Explanation:**  
 All the integers in the array are the same. So the total sum of digit differences between all pairs of integers will be 0.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] < 109`
- All integers in `nums` have the same number of digits.

## Hints

- You can solve the problem for digits that are on the same position separately, and then sum up all the answers.
- For each position, count the number of occurences of each digit from 0 to 9 that appear on that position.
- Let `c` be the number of occurences of a digit on a position, that will contribute with `c * (n - c)` to the final answer, where `n` is the number of integers in `nums`.

## Similar Questions

- [汉明距离总和](https://leetcode.cn/problems/total-hamming-distance/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sumDigitDifferences(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long sumDigitDifferences(vector<int>& nums) {
        
    }
};
```
