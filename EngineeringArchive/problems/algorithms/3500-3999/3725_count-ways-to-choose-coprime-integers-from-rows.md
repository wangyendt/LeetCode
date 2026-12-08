---
id: "3725"
slug: "count-ways-to-choose-coprime-integers-from-rows"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","math","dynamic-programming","combinatorics","matrix","number-theory"]
ac_rate: 58.01403130059363
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-ways-to-choose-coprime-integers-from-rows/"
leetcode_com_url: "https://leetcode.com/problems/count-ways-to-choose-coprime-integers-from-rows/"
---

# 3725. 统计每一行选择互质整数的方案数 / Count Ways to Choose Coprime Integers from Rows

## 中文题目

给你一个由正整数组成的 `m x n` 矩阵 `mat`。

返回一个整数，表示从 `mat` 的每一行中 **恰好** 选择一个整数，使得所有被选整数的 **最大公约数** 为 1 的选择方案数量。

由于答案可能非常大，请将其 **模** `109 + 7` 后返回。

**示例 1:**

**输入:** mat = \[\[1,2\],\[3,4\]\]

**输出:** 3

**解释:**

| 第一行中选择的整数 | 第二行中选择的整数 | 被选整数的最大公约数 |
| --- | --- | --- |
| 1 | 3 | 1 |
| 1 | 4 | 1 |
| 2 | 3 | 1 |
| 2 | 4 | 2 |

其中 3 种组合的最大公约数为 1。因此，答案是 3。

**示例 2:**

**输入:** mat = \[\[2,2\],\[2,2\]\]

**输出:** 0

**解释:**

所有组合的最大公约数都是 2。因此，答案是 0。

**提示:**

- `1 <= m == mat.length <= 150`
- `1 <= n == mat[i].length <= 150`
- `1 <= mat[i][j] <= 150`

## English Statement

You are given a `m x n` matrix `mat` of positive integers.

Return an integer denoting the number of ways to choose **exactly one** integer from each row of `mat` such that the **greatest common divisor** of all chosen integers is 1.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** mat = \[\[1,2\],\[3,4\]\]

**Output:** 3

**Explanation:**

| Chosen integer in the first row | Chosen integer in the second row | Greatest common divisor of chosen integers |
| --- | --- | --- |
| 1 | 3 | 1 |
| 1 | 4 | 1 |
| 2 | 3 | 1 |
| 2 | 4 | 2 |

3 of these combinations have a greatest common divisor of 1. Therefore, the answer is 3.

**Example 2:**

**Input:** mat = \[\[2,2\],\[2,2\]\]

**Output:** 0

**Explanation:**

Every combination has a greatest common divisor of 2. Therefore, the answer is 0.

**Constraints:**

- `1 <= m == mat.length <= 150`
- `1 <= n == mat[i].length <= 150`
- `1 <= mat[i][j] <= 150`

## Hints

- Use dynamic programming.
- Use `dp[row][g]`, where `row` is the current row and `g` is the current gcd value.
- Initialize the first row: for each value `v` in row 0 do `dp[0][v] += 1`.
- For a row `i`, use the values from the previous row `i - 1` to build the values: for each previous gcd `g` and each value `v` in row `i`.
- The final answer is `dp[n-1][1]` (number of ways with gcd 1).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countCoprime(self, mat: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countCoprime(vector<vector<int>>& mat) {
        
    }
};
```
