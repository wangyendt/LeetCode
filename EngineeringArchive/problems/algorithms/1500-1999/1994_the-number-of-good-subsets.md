---
id: "1994"
slug: "the-number-of-good-subsets"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","math","dynamic-programming","bitmask","counting","number-theory","sieve-theory"]
ac_rate: 55.06757713994276
likes: 161
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-number-of-good-subsets/"
leetcode_com_url: "https://leetcode.com/problems/the-number-of-good-subsets/"
---

# 1994. 好子集的数目 / The Number of Good Subsets

## 中文题目

给你一个整数数组 `nums` 。如果 `nums` 的一个子集中，所有元素的乘积可以表示为一个或多个 **互不相同的质数** 的乘积，那么我们称它为 **好子集** 。

- 比方说，如果 `nums = [1, 2, 3, 4]` ：

  - `[2, 3]` ，`[1, 2, 3]` 和 `[1, 3]` 是 **好** 子集，乘积分别为 `6 = 2*3` ，`6 = 2*3` 和 `3 = 3` 。
  - `[1, 4]` 和 `[4]` 不是 **好** 子集，因为乘积分别为 `4 = 2*2` 和 `4 = 2*2` 。

请你返回 `nums` 中不同的 **好** 子集的数目对 `109 + 7` **取余** 的结果。

`nums` 中的 **子集** 是通过删除 `nums` 中一些（可能一个都不删除，也可能全部都删除）元素后剩余元素组成的数组。如果两个子集删除的下标不同，那么它们被视为不同的子集。

**示例 1：**

```
输入：nums = [1,2,3,4]
输出：6
解释：好子集为：
- [1,2]：乘积为 2 ，可以表示为质数 2 的乘积。
- [1,2,3]：乘积为 6 ，可以表示为互不相同的质数 2 和 3 的乘积。
- [1,3]：乘积为 3 ，可以表示为质数 3 的乘积。
- [2]：乘积为 2 ，可以表示为质数 2 的乘积。
- [2,3]：乘积为 6 ，可以表示为互不相同的质数 2 和 3 的乘积。
- [3]：乘积为 3 ，可以表示为质数 3 的乘积。
```

**示例 2：**

```
输入：nums = [4,2,3,15]
输出：5
解释：好子集为：
- [2]：乘积为 2 ，可以表示为质数 2 的乘积。
- [2,3]：乘积为 6 ，可以表示为互不相同质数 2 和 3 的乘积。
- [2,15]：乘积为 30 ，可以表示为互不相同质数 2，3 和 5 的乘积。
- [3]：乘积为 3 ，可以表示为质数 3 的乘积。
- [15]：乘积为 15 ，可以表示为互不相同质数 3 和 5 的乘积。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 30`

## English Statement

You are given an integer array `nums`. We call a subset of `nums` **good** if its product can be represented as a product of one or more **distinct prime** numbers.

- For example, if `nums = [1, 2, 3, 4]`:

  - `[2, 3]`, `[1, 2, 3]`, and `[1, 3]` are **good** subsets with products `6 = 2*3`, `6 = 2*3`, and `3 = 3` respectively.
  - `[1, 4]` and `[4]` are not **good** subsets with products `4 = 2*2` and `4 = 2*2` respectively.

Return *the number of different **good** subsets in* `nums` ***modulo*** `109 + 7`.

A **subset** of `nums` is any array that can be obtained by deleting some (possibly none or all) elements from `nums`. Two subsets are different if and only if the chosen indices to delete are different.

**Example 1:**

```
Input: nums = [1,2,3,4]
Output: 6
Explanation: The good subsets are:
- [1,2]: product is 2, which is the product of distinct prime 2.
- [1,2,3]: product is 6, which is the product of distinct primes 2 and 3.
- [1,3]: product is 3, which is the product of distinct prime 3.
- [2]: product is 2, which is the product of distinct prime 2.
- [2,3]: product is 6, which is the product of distinct primes 2 and 3.
- [3]: product is 3, which is the product of distinct prime 3.
```

**Example 2:**

```
Input: nums = [4,2,3,15]
Output: 5
Explanation: The good subsets are:
- [2]: product is 2, which is the product of distinct prime 2.
- [2,3]: product is 6, which is the product of distinct primes 2 and 3.
- [2,15]: product is 30, which is the product of distinct primes 2, 3, and 5.
- [3]: product is 3, which is the product of distinct prime 3.
- [15]: product is 15, which is the product of distinct primes 3 and 5.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 30`

## Hints

- Consider only the numbers which have a good prime factorization.
- Use brute force to find all possible good subsets and then calculate its frequency in nums.

## Similar Questions

- [最小的必要团队](https://leetcode.cn/problems/smallest-sufficient-team/) (Hard)
- [公平分发饼干](https://leetcode.cn/problems/fair-distribution-of-cookies/) (Medium)
- [每个人戴不同帽子的方案数](https://leetcode.cn/problems/number-of-ways-to-wear-different-hats-to-each-other/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfGoodSubsets(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfGoodSubsets(vector<int>& nums) {
        
    }
};
```
