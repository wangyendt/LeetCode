---
id: "1283"
slug: "find-the-smallest-divisor-given-a-threshold"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 58.13147383386365
likes: 166
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-smallest-divisor-given-a-threshold/"
leetcode_com_url: "https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/"
---

# 1283. 使结果不超过阈值的最小除数 / Find the Smallest Divisor Given a Threshold

## 中文题目

给你一个整数数组 `nums` 和一个正整数 `threshold` ，你需要选择一个正整数作为除数，然后将数组里每个数都除以它，并对除法结果求和。

请你找出能够使上述结果小于等于阈值 `threshold` 的除数中 **最小** 的那个。

每个数除以除数后都向上取整，比方说 7/3 = 3 ， 10/2 = 5 。

题目保证一定有解。

**示例 1：**

```
输入：nums = [1,2,5,9], threshold = 6
输出：5
解释：如果除数为 1 ，我们可以得到和为 17 （1+2+5+9）。
如果除数为 4 ，我们可以得到和为 7 (1+1+2+3) 。如果除数为 5 ，和为 5 (1+1+1+2)。
```

**示例 2：**

```
输入：nums = [2,3,5,7,11], threshold = 11
输出：3
```

**示例 3：**

```
输入：nums = [19], threshold = 5
输出：4
```

**提示：**

- `1 <= nums.length <= 5 * 10^4`
- `1 <= nums[i] <= 10^6`
- `nums.length <= threshold <= 10^6`

## English Statement

Given an array of integers `nums` and an integer `threshold`, we will choose a positive integer `divisor`, divide all the array by it, and sum the division's result. Find the **smallest** `divisor` such that the result mentioned above is less than or equal to `threshold`.

Each result of the division is rounded to the nearest integer greater than or equal to that element. (For example: `7/3 = 3` and `10/2 = 5`).

The test cases are generated so that there will be an answer.

**Example 1:**

```
Input: nums = [1,2,5,9], threshold = 6
Output: 5
Explanation: We can get a sum to 17 (1+2+5+9) if the divisor is 1. 
If the divisor is 4 we can get a sum of 7 (1+1+2+3) and if the divisor is 5 the sum will be 5 (1+1+1+2). 
```

**Example 2:**

```
Input: nums = [44,22,33,11,1], threshold = 5
Output: 44
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 106`
- `nums.length <= threshold <= 106`

## Hints

- Examine every possible number for solution. Choose the largest of them.
- Use binary search to reduce the time complexity.

## Similar Questions

- [分配给商店的最多商品的最小值](https://leetcode.cn/problems/minimized-maximum-of-products-distributed-to-any-store/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestDivisor(self, nums: list[int], threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestDivisor(vector<int>& nums, int threshold) {
        
    }
};
```
