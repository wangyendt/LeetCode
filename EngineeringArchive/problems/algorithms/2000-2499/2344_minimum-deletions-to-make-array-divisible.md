---
id: "2344"
slug: "minimum-deletions-to-make-array-divisible"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","greatest-common-divisor","number-theory","sorting","heap-priority-queue","euclidean-algorithm"]
ac_rate: 55.50002449899554
likes: 28
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletions-to-make-array-divisible/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletions-to-make-array-divisible/"
---

# 2344. 使数组可以被整除的最少删除次数 / Minimum Deletions to Make Array Divisible

## 中文题目

给你两个正整数数组 `nums` 和 `numsDivide` 。你可以从 `nums` 中删除任意数目的元素。

请你返回使 `nums` 中 **最小** 元素可以整除 `numsDivide` 中所有元素的 **最少** 删除次数。如果无法得到这样的元素，返回 `-1` 。

如果 `y % x == 0` ，那么我们说整数 `x` 整除 `y` 。

**示例 1：**

```
输入：nums = [2,3,2,4,3], numsDivide = [9,6,9,3,15]
输出：2
解释：
[2,3,2,4,3] 中最小元素是 2 ，它无法整除 numsDivide 中所有元素。
我们从 nums 中删除 2 个大小为 2 的元素，得到 nums = [3,4,3] 。
[3,4,3] 中最小元素为 3 ，它可以整除 numsDivide 中所有元素。
可以证明 2 是最少删除次数。
```

**示例 2：**

```
输入：nums = [4,3,6], numsDivide = [8,2,6,10]
输出：-1
解释：
我们想 nums 中的最小元素可以整除 numsDivide 中的所有元素。
没有任何办法可以达到这一目的。
```

**提示：**

- `1 <= nums.length, numsDivide.length <= 105`
- `1 <= nums[i], numsDivide[i] <= 109`

## English Statement

You are given two positive integer arrays `nums` and `numsDivide`. You can delete any number of elements from `nums`.

Return *the **minimum** number of deletions such that the **smallest** element in* `nums` ***divides** all the elements of* `numsDivide`. If this is not possible, return `-1`.

Note that an integer `x` divides `y` if `y % x == 0`.

**Example 1:**

```
Input: nums = [2,3,2,4,3], numsDivide = [9,6,9,3,15]
Output: 2
Explanation: 
The smallest element in [2,3,2,4,3] is 2, which does not divide all the elements of numsDivide.
We use 2 deletions to delete the elements in nums that are equal to 2 which makes nums = [3,4,3].
The smallest element in [3,4,3] is 3, which divides all the elements of numsDivide.
It can be shown that 2 is the minimum number of deletions needed.
```

**Example 2:**

```
Input: nums = [4,3,6], numsDivide = [8,2,6,10]
Output: -1
Explanation: 
We want the smallest element in nums to divide all the elements of numsDivide.
There is no way to delete elements from nums to allow this.
```

**Constraints:**

- `1 <= nums.length, numsDivide.length <= 105`
- `1 <= nums[i], numsDivide[i] <= 109`

## Hints

- How can we find an integer x that divides all the elements of numsDivide?
- Will finding GCD (Greatest Common Divisor) help here?

## Similar Questions

- [检查数组对是否可以被 k 整除](https://leetcode.cn/problems/check-if-array-pairs-are-divisible-by-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], numsDivide: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, vector<int>& numsDivide) {
        
    }
};
```
