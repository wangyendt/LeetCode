---
id: "2438"
slug: "range-product-queries-of-powers"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","prefix-sum"]
ac_rate: 53.58779347158581
likes: 53
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/range-product-queries-of-powers/"
leetcode_com_url: "https://leetcode.com/problems/range-product-queries-of-powers/"
---

# 2438. 二的幂数组中查询范围内的乘积 / Range Product Queries of Powers

## 中文题目

给你一个正整数 `n` ，你需要找到一个下标从 **0** 开始的数组 `powers` ，它包含 **最少** 数目的 `2` 的幂，且它们的和为 `n` 。`powers` 数组是 **非递减** 顺序的。根据前面描述，构造 `powers` 数组的方法是唯一的。

同时给你一个下标从 **0** 开始的二维整数数组 `queries` ，其中 `queries[i] = [lefti, righti]` ，其中 `queries[i]` 表示请你求出满足 `lefti <= j <= righti` 的所有 `powers[j]` 的乘积。

请你返回一个数组 `answers` ，长度与 `queries` 的长度相同，其中 `answers[i]`是第 `i` 个查询的答案。由于查询的结果可能非常大，请你将每个 `answers[i]` 都对 `109 + 7` **取余** 。

**示例 1：**

```
输入：n = 15, queries = [[0,1],[2,2],[0,3]]
输出：[2,4,64]
解释：
对于 n = 15 ，得到 powers = [1,2,4,8] 。没法得到元素数目更少的数组。
第 1 个查询的答案：powers[0] * powers[1] = 1 * 2 = 2 。
第 2 个查询的答案：powers[2] = 4 。
第 3 个查询的答案：powers[0] * powers[1] * powers[2] * powers[3] = 1 * 2 * 4 * 8 = 64 。
每个答案对 109 + 7 取余得到的结果都相同，所以返回 [2,4,64] 。
```

**示例 2：**

```
输入：n = 2, queries = [[0,0]]
输出：[2]
解释：
对于 n = 2, powers = [2] 。
唯一一个查询的答案是 powers[0] = 2 。答案对 109 + 7 取余后结果相同，所以返回 [2] 。
```

**提示：**

- `1 <= n <= 109`
- `1 <= queries.length <= 105`
- `0 <= starti <= endi < powers.length`

## English Statement

Given a positive integer `n`, there exists a **0-indexed** array called `powers`, composed of the **minimum** number of powers of `2` that sum to `n`. The array is sorted in **non-decreasing** order, and there is **only one** way to form the array.

You are also given a **0-indexed** 2D integer array `queries`, where `queries[i] = [lefti, righti]`. Each `queries[i]` represents a query where you have to find the product of all `powers[j]` with `lefti <= j <= righti`.

Return *an array* `answers`*, equal in length to* `queries`*, where* `answers[i]` *is the answer to the* `ith` *query*. Since the answer to the `ith` query may be too large, each `answers[i]` should be returned **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 15, queries = [[0,1],[2,2],[0,3]]
Output: [2,4,64]
Explanation:
For n = 15, powers = [1,2,4,8]. It can be shown that powers cannot be a smaller size.
Answer to 1st query: powers[0] * powers[1] = 1 * 2 = 2.
Answer to 2nd query: powers[2] = 4.
Answer to 3rd query: powers[0] * powers[1] * powers[2] * powers[3] = 1 * 2 * 4 * 8 = 64.
Each answer modulo 109 + 7 yields the same answer, so [2,4,64] is returned.
```

**Example 2:**

```
Input: n = 2, queries = [[0,0]]
Output: [2]
Explanation:
For n = 2, powers = [2].
The answer to the only query is powers[0] = 2. The answer modulo 109 + 7 is the same, so [2] is returned.
```

**Constraints:**

- `1 <= n <= 109`
- `1 <= queries.length <= 105`
- `0 <= starti <= endi < powers.length`

## Hints

- The `powers` array can be created using the binary representation of `n`.
- Once `powers` is formed, the products can be taken using brute force.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def productQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> productQueries(int n, vector<vector<int>>& queries) {
        
    }
};
```
