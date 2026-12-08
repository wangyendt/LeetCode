---
id: "1295"
slug: "find-numbers-with-even-number-of-digits"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 80.06979518969399
likes: 124
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-numbers-with-even-number-of-digits/"
leetcode_com_url: "https://leetcode.com/problems/find-numbers-with-even-number-of-digits/"
---

# 1295. 统计位数为偶数的数字 / Find Numbers with Even Number of Digits

## 中文题目

给你一个整数数组 `nums`，请你返回其中包含 **偶数** 个数位的数字的个数。

**示例 1：**

```
输入：nums = [12,345,2,6,7896]
输出：2
解释：
12 是 2 位数字（位数为偶数） 
345 是 3 位数字（位数为奇数）  
2 是 1 位数字（位数为奇数） 
6 是 1 位数字 位数为奇数） 
7896 是 4 位数字（位数为偶数）  
因此只有 12 和 7896 是位数为偶数的数字
```

**示例 2：**

```
输入：nums = [555,901,482,1771]
输出：1 
解释： 
只有 1771 是位数为偶数的数字。
```

**提示：**

- `1 <= nums.length <= 500`
- `1 <= nums[i] <= 105`

## English Statement

Given an array `nums` of integers, return how many of them contain an **even number** of digits.

**Example 1:**

```
Input: nums = [12,345,2,6,7896]
Output: 2
Explanation: 
12 contains 2 digits (even number of digits). 
345 contains 3 digits (odd number of digits). 
2 contains 1 digit (odd number of digits). 
6 contains 1 digit (odd number of digits). 
7896 contains 4 digits (even number of digits). 
Therefore only 12 and 7896 contain an even number of digits.
```

**Example 2:**

```
Input: nums = [555,901,482,1771]
Output: 1 
Explanation: 
Only 1771 contains an even number of digits.
```

**Constraints:**

- `1 <= nums.length <= 500`
- `1 <= nums[i] <= 105`

## Hints

- How to compute the number of digits of a number ?
- Divide the number by 10 again and again to get the number of digits.

## Similar Questions

- [找出 3 位偶数](https://leetcode.cn/problems/finding-3-digit-even-numbers/) (Easy)
- [奇偶位数](https://leetcode.cn/problems/number-of-even-and-odd-bits/) (Easy)
- [判断是否可以赢得数字游戏](https://leetcode.cn/problems/find-if-digit-game-can-be-won/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findNumbers(vector<int>& nums) {
        
    }
};
```
