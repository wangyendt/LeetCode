---
id: "3932"
slug: "count-k-th-roots-in-a-range"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 29.964701268139628
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-k-th-roots-in-a-range/"
leetcode_com_url: "https://leetcode.com/problems/count-k-th-roots-in-a-range/"
---

# 3932. 统计区间内的完全 K 次幂数量 / Count K-th Roots in a Range

## 中文题目

给你三个整数 `l`、`r` 和 `k`。

如果存在一个整数 `x`，使得 `y = xk`，则称整数 `y` 为一个 **完全 k 次幂**。

返回区间 `[l, r]`（包含两端）内是**完全 k 次幂**的整数 `y` 的数量。

**示例 1：**

**输入：** l = 1, r = 9, k = 3

**输出：** 2

**解释：**

区间 `[1, 9]` 内的完全立方数有：

- `1 = 13`
- `8 = 23`

因此，答案为 2。

**示例 2：**

**输入：** l = 8, r = 30, k = 2

**输出：** 3

**解释：**

区间 `[8, 30]` 内的完全平方数有：

- `9 = 32`
- `16 = 42`
- `25 = 52`

因此，答案为 3。

**提示：**

- `0 <= l <= r <= 109`
- `1 <= k <= 30`

## English Statement

You are given three integers `l`, `r`, and `k`.

An integer `y` is said to be a **perfect k<sup>th</sup> power** if there exists an integer `x` such that `y = xk`.

Return the number of integers `y` in the range `[l, r]` (inclusive) that are **perfect k<sup>th</sup> powers**.

**Example 1:**

**Input:** l = 1, r = 9, k = 3

**Output:** 2

**Explanation:**

The perfect cubes in the range `[1, 9]` are:

- `1 = 13`
- `8 = 23`

Hence, the answer is 2.

**Example 2:**

**Input:** l = 8, r = 30, k = 2

**Output:** 3

**Explanation:**

The perfect squares in the range `[8, 30]` are:

- `9 = 32`
- `16 = 42`
- `25 = 52`

Hence, the answer is 3.

**Constraints:**

- `0 <= l <= r <= 109`
- `1 <= k <= 30`

## Hints

- Count how many perfect `kth` powers are at most `r`, then subtract how many are less than `l`.
- For `k >= 2`, we can bruteforce the largest `x` such that `xk <= r` .
- Be careful of edge case: `k == 1`.
- Be careful of this edge case: `l == 0`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countKthRoots(self, l: int, r: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countKthRoots(int l, int r, int k) {
        
    }
};
```
