---
id: "3669"
slug: "balanced-k-factor-decomposition"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","backtracking","number-theory"]
ac_rate: 42.51696155381136
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/balanced-k-factor-decomposition/"
leetcode_com_url: "https://leetcode.com/problems/balanced-k-factor-decomposition/"
---

# 3669. K 因数分解 / Balanced K-Factor Decomposition

## 中文题目

给你两个整数 `n` 和 `k`。

将数字 `n` **恰好** 分割成 `k` 个正整数，使得这些整数的 **乘积 等于** `n`。

返回 **任一** 分割方案，使得这些数字中 **最大值** 和 **最小值** 之间的差值 **最小化**。结果可以以任意顺序返回。

**示例 1：**

**输入：**n = 100, k = 2

**输出：**\[10,10\]

**解释：**

分割方案 `[10, 10]` 的结果是 `10 * 10 = 100`，且最大值与最小值的差值为 0，这是最小可能值。

**示例 2：**

**输入：**n = 44, k = 3

**输出：**\[2,2,11\]

**解释：**

- 分割方案 `[1, 1, 44]` 的差值为 43
- 分割方案 `[1, 2, 22]` 的差值为 21
- 分割方案 `[1, 4, 11]` 的差值为 10
- 分割方案 `[2, 2, 11]` 的差值为 9

因此，`[2, 2, 11]` 是最优分割方案，其差值最小，为 9。

**提示：**

- `4 <= n <= 105`
- `2 <= k <= 5`
- `k` 严格小于 `n` 的正因数的总数。

## English Statement

You are given two integers `n` and `k`.

Split the number `n` into **exactly** `k` positive integers such that the **product** of these integers is **equal** to `n`.

Return **any one** split in which the **maximum** difference between any two numbers is **minimized**. You may return the result in any order.

**Example 1:**

**Input:** n = 100, k = 2

**Output:** \[10,10\]

**Explanation:**

The split `[10, 10]` yields `10 * 10 = 100` and a max-min difference of 0, which is minimal.

**Example 2:**

**Input:** n = 44, k = 3

**Output:** \[2,2,11\]

**Explanation:**

- Split `[1, 1, 44]` yields a difference of 43
- Split `[1, 2, 22]` yields a difference of 21
- Split `[1, 4, 11]` yields a difference of 10
- Split `[2, 2, 11]` yields a difference of 9

Therefore, `[2, 2, 11]` is the optimal split with the smallest difference 9.

**Constraints:**

- `4 <= n <= 105`
- `2 <= k <= 5`
- `k` is strictly less than the total number of positive divisors of `n`.

## Hints

- First, compute all positive divisors of `n` and sort them into a list `divs`.
- Use a recursive search `dfs(start, picked, prod, path)` that picks the next divisor from `divs[start...]`, multiplies it into `prod`, and appends to `path` until you have `k` factors whose product is `n`.
- During the search, keep track of the best `path` that minimizes max(path) – min(path) and return it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDifference(self, n: int, k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minDifference(int n, int k) {
        
    }
};
```
