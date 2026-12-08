---
id: "2654"
slug: "minimum-number-of-operations-to-make-all-array-elements-equal-to-1"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 52.20464025924777
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-make-all-array-elements-equal-to-1/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-make-all-array-elements-equal-to-1/"
---

# 2654. 使数组所有元素变成 1 的最少操作次数 / Minimum Number of Operations to Make All Array Elements Equal to 1

## 中文题目

给你一个下标从 **0** 开始的 **正** 整数数组 `nums` 。你可以对数组执行以下操作 **任意** 次：

- 选择一个满足 `0 <= i < n - 1` 的下标 `i` ，将 `nums[i]` 或者 `nums[i+1]` 两者之一替换成它们的最大公约数。

请你返回使数组 `nums` 中所有元素都等于 `1` 的 **最少** 操作次数。如果无法让数组全部变成 `1` ，请你返回 `-1` 。

两个正整数的最大公约数指的是能整除这两个数的最大正整数。

**示例 1：**

```
输入：nums = [2,6,3,4]
输出：4
解释：我们可以执行以下操作：
- 选择下标 i = 2 ，将 nums[2] 替换为 gcd(3,4) = 1 ，得到 nums = [2,6,1,4] 。
- 选择下标 i = 1 ，将 nums[1] 替换为 gcd(6,1) = 1 ，得到 nums = [2,1,1,4] 。
- 选择下标 i = 0 ，将 nums[0] 替换为 gcd(2,1) = 1 ，得到 nums = [1,1,1,4] 。
- 选择下标 i = 2 ，将 nums[3] 替换为 gcd(1,4) = 1 ，得到 nums = [1,1,1,1] 。
```

**示例 2：**

```
输入：nums = [2,10,6,14]
输出：-1
解释：无法将所有元素都变成 1 。
```

**提示：**

- `2 <= nums.length <= 50`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** array `nums` consisting of **positive** integers. You can do the following operation on the array **any** number of times:

- Select an index `i` such that `0 <= i < n - 1` and replace either of `nums[i]` or `nums[i+1]` with their gcd value.

Return *the **minimum** number of operations to make all elements of* `nums` *equal to* `1`. If it is impossible, return `-1`.

The gcd of two integers is the greatest common divisor of the two integers.

**Example 1:**

```
Input: nums = [2,6,3,4]
Output: 4
Explanation: We can do the following operations:
- Choose index i = 2 and replace nums[2] with gcd(3,4) = 1. Now we have nums = [2,6,1,4].
- Choose index i = 1 and replace nums[1] with gcd(6,1) = 1. Now we have nums = [2,1,1,4].
- Choose index i = 0 and replace nums[0] with gcd(2,1) = 1. Now we have nums = [1,1,1,4].
- Choose index i = 2 and replace nums[3] with gcd(1,4) = 1. Now we have nums = [1,1,1,1].
```

**Example 2:**

```
Input: nums = [2,10,6,14]
Output: -1
Explanation: It can be shown that it is impossible to make all the elements equal to 1.
```

**Constraints:**

- `2 <= nums.length <= 50`
- `1 <= nums[i] <= 106`

## Hints

- Note that if you have at least one occurrence of 1 in the array, then you can make all the other elements equal to 1 with one operation each.
- Try finding the shortest subarray with a gcd equal to 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
