---
id: "2455"
slug: "average-value-of-even-numbers-that-are-divisible-by-three"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 64.2466290506793
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/average-value-of-even-numbers-that-are-divisible-by-three/"
leetcode_com_url: "https://leetcode.com/problems/average-value-of-even-numbers-that-are-divisible-by-three/"
---

# 2455. 可被三整除的偶数的平均值 / Average Value of Even Numbers That Are Divisible by Three

## 中文题目

给你一个由正整数组成的整数数组 `nums` ，返回其中可被 `3` 整除的所有偶数的平均值。

注意：`n` 个元素的平均值等于 `n` 个元素 **求和** 再除以 `n` ，结果 **向下取整** 到最接近的整数。

**示例 1：**

```
输入：nums = [1,3,6,10,12,15]
输出：9
解释：6 和 12 是可以被 3 整除的偶数。(6 + 12) / 2 = 9 。
```

**示例 2：**

```
输入：nums = [1,2,4,7,10]
输出：0
解释：不存在满足题目要求的整数，所以返回 0 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## English Statement

Given an integer array `nums` of **positive** integers, return *the average value of all even integers that are divisible by* `3`*.*

Note that the **average** of `n` elements is the **sum** of the `n` elements divided by `n` and **rounded down** to the nearest integer.

**Example 1:**

```
Input: nums = [1,3,6,10,12,15]
Output: 9
Explanation: 6 and 12 are even numbers that are divisible by 3. (6 + 12) / 2 = 9.
```

**Example 2:**

```
Input: nums = [1,2,4,7,10]
Output: 0
Explanation: There is no single number that satisfies the requirement, so return 0.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 1000`

## Hints

- What is the property of a number if it is divisible by both 2 and 3 at the same time?
- It is equivalent to finding all the numbers that are divisible by 6.

## Similar Questions

- [可被 5 整除的二进制前缀](https://leetcode.cn/problems/binary-prefix-divisible-by-5/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def averageValue(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int averageValue(vector<int>& nums) {
        
    }
};
```
