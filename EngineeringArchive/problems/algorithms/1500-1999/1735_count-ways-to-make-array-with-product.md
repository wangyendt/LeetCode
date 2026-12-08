---
id: "1735"
slug: "count-ways-to-make-array-with-product"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","dynamic-programming","combinatorics","number-theory","prime-factorization","fermats-little-theorem"]
ac_rate: 57.18534541030147
likes: 57
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-ways-to-make-array-with-product/"
leetcode_com_url: "https://leetcode.com/problems/count-ways-to-make-array-with-product/"
---

# 1735. 生成乘积数组的方案数 / Count Ways to Make Array With Product

## 中文题目

给你一个二维整数数组 `queries` ，其中 `queries[i] = [ni, ki]` 。第 `i` 个查询 `queries[i]` 要求构造长度为 `ni` 、每个元素都是正整数的数组，且满足所有元素的乘积为 `ki`<sub> </sub>，请你找出有多少种可行的方案。由于答案可能会很大，方案数需要对 `109 + 7` **取余** 。

请你返回一个整数数组 `answer`，满足 `answer.length == queries.length` ，其中 `answer[i]`是第 `i` 个查询的结果。

**示例 1：**

```
输入：queries = [[2,6],[5,1],[73,660]]
输出：[4,1,50734910]
解释：每个查询之间彼此独立。
[2,6]：总共有 4 种方案得到长度为 2 且乘积为 6 的数组：[1,6]，[2,3]，[3,2]，[6,1]。
[5,1]：总共有 1 种方案得到长度为 5 且乘积为 1 的数组：[1,1,1,1,1]。
[73,660]：总共有 1050734917 种方案得到长度为 73 且乘积为 660 的数组。1050734917 对 109 + 7 取余得到 50734910 。
```

**示例 2 ：**

```
输入：queries = [[1,1],[2,2],[3,3],[4,4],[5,5]]
输出：[1,2,3,10,5]
```

**提示：**

- ` 1 <= queries.length <= 104  `
- `1 <= ni, ki <= 104`

## English Statement

You are given a 2D integer array, `queries`. For each `queries[i]`, where `queries[i] = [ni, ki]`, find the number of different ways you can place positive integers into an array of size `ni` such that the product of the integers is `ki`. As the number of ways may be too large, the answer to the `ith` query is the number of ways **modulo** `109 + 7`.

Return *an integer array* `answer` *where* `answer.length == queries.length`*, and* `answer[i]` *is the answer to the* `ith` *query.*

**Example 1:**

```
Input: queries = [[2,6],[5,1],[73,660]]
Output: [4,1,50734910]
Explanation: Each query is independent.
[2,6]: There are 4 ways to fill an array of size 2 that multiply to 6: [1,6], [2,3], [3,2], [6,1].
[5,1]: There is 1 way to fill an array of size 5 that multiply to 1: [1,1,1,1,1].
[73,660]: There are 1050734917 ways to fill an array of size 73 that multiply to 660. 1050734917 modulo 109 + 7 = 50734910.
```

**Example 2:**

```
Input: queries = [[1,1],[2,2],[3,3],[4,4],[5,5]]
Output: [1,2,3,10,5]
```

**Constraints:**

- ` 1 <= queries.length <= 104  `
- `1 <= ni, ki <= 104`

## Hints

- Prime-factorize ki and count how many ways you can distribute the primes among the ni positions.
- After prime factorizing ki, suppose there are x amount of prime factor. There are (x + n - 1) choose (n - 1) ways to distribute the x prime factors into n positions, allowing repetitions.

## Similar Questions

- [统计理想数组的数目](https://leetcode.cn/problems/count-the-number-of-ideal-arrays/) (Hard)
- [使用质因数之和替换后可以取到的最小值](https://leetcode.cn/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) (Medium)
- [范围内最接近的两个质数](https://leetcode.cn/problems/closest-prime-numbers-in-range/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def waysToFillArray(self, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> waysToFillArray(vector<vector<int>>& queries) {
        
    }
};
```
