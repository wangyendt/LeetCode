---
id: "1819"
slug: "number-of-different-subsequences-gcds"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","counting","greatest-common-divisor","number-theory","euclidean-algorithm"]
ac_rate: 62.95494856332033
likes: 176
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-different-subsequences-gcds/"
leetcode_com_url: "https://leetcode.com/problems/number-of-different-subsequences-gcds/"
---

# 1819. 序列中不同最大公约数的数目 / Number of Different Subsequences GCDs

## 中文题目

给你一个由正整数组成的数组 `nums` 。

数字序列的 **最大公约数** 定义为序列中所有整数的共有约数中的最大整数。

- 例如，序列 `[4,6,16]` 的最大公约数是 `2` 。

数组的一个 **子序列** 本质是一个序列，可以通过删除数组中的某些元素（或者不删除）得到。

- 例如，`[2,5,10]` 是 `[1,2,1,2,4,1,5,10]` 的一个子序列。

计算并返回 `nums` 的所有 **非空** 子序列中 **不同** 最大公约数的 **数目** 。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2021/04/03/image-1.png)

```
输入：nums = [6,10,3]
输出：5
解释：上图显示了所有的非空子序列与各自的最大公约数。
不同的最大公约数为 6 、10 、3 、2 和 1 。
```

**示例 2：**

```
输入：nums = [5,15,40,5,6]
输出：7
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 2 * 105`

## English Statement

You are given an array `nums` that consists of positive integers.

The **GCD** of a sequence of numbers is defined as the greatest integer that divides **all** the numbers in the sequence evenly.

- For example, the GCD of the sequence `[4,6,16]` is `2`.

A **subsequence** of an array is a sequence that can be formed by removing some elements (possibly none) of the array.

- For example, `[2,5,10]` is a subsequence of `[1,2,1,2,4,1,5,10]`.

Return *the **number** of **different** GCDs among all **non-empty** subsequences of* `nums`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/03/17/image-1.png)

```
Input: nums = [6,10,3]
Output: 5
Explanation: The figure shows all the non-empty subsequences and their GCDs.
The different GCDs are 6, 10, 3, 2, and 1.
```

**Example 2:**

```
Input: nums = [5,15,40,5,6]
Output: 7
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 2 * 105`

## Hints

- Think of how to check if a number x is a gcd of a subsequence.
- If there is such subsequence, then all of it will be divisible by x. Moreover, if you divide each number in the subsequence by x , then the gcd of the resulting numbers will be 1.
- Adding a number to a subsequence cannot increase its gcd. So, if there is a valid subsequence for x , then the subsequence that contains all multiples of x is a valid one too.
- Iterate on all possiblex from 1 to 10^5, and check if there is a valid subsequence for x.

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countDifferentSubsequenceGCDs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDifferentSubsequenceGCDs(vector<int>& nums) {
        
    }
};
```
