---
id: "3700"
slug: "number-of-zigzag-arrays-ii"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 65.39549760118096
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-zigzag-arrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/number-of-zigzag-arrays-ii/"
---

# 3700. 锯齿形数组的总数 II / Number of ZigZag Arrays II

## 中文题目

给你三个整数 `n`、`l` 和 `r`。

长度为 `n` 的锯齿形数组定义如下：

- 每个元素的取值范围为 `[l, r]`。
- 任意 **两个** 相邻的元素都不相等。
- 任意 **三个** 连续的元素不能构成一个 **严格递增** 或 **严格递减** 的序列。

返回满足条件的锯齿形数组的总数。

由于答案可能很大，请将结果对 `109 + 7` 取余数。

**序列** 被称为 **严格递增** 需要满足：当且仅当每个元素都严格大于它的前一个元素（如果存在）。

**序列** 被称为 **严格递减** 需要满足，当且仅当每个元素都严格小于它的前一个元素（如果存在）。

**示例 1：**

**输入：**n = 3, l = 4, r = 5

**输出：**2

**解释：**

在取值范围 `[4, 5]` 内，长度为 `n = 3` 的锯齿形数组只有 2 种：

- `[4, 5, 4]`
- `[5, 4, 5]`

**示例 2：**

**输入：**n = 3, l = 1, r = 3

**输出：**10

**解释：**

在取值范围 `[1, 3]` 内，长度为 `n = 3` 的锯齿形数组共有 10 种：

- `[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`
- `[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[2, 3, 2]`
- `[3, 1, 2]`, `[3, 1, 3]`, `[3, 2, 3]`

所有数组均符合锯齿形条件。

**提示：**

- `3 <= n <= 109`
- `1 <= l < r <= 75`

## English Statement

You are given three integers `n`, `l`, and `r`.

A **ZigZag** array of length `n` is defined as follows:

- Each element lies in the range `[l, r]`.
- No **two** adjacent elements are equal.
- No **three** consecutive elements form a **strictly increasing** or **strictly decreasing** sequence.

Return the total number of valid **ZigZag** arrays.

Since the answer may be large, return it **modulo** `109 + 7`.

A **sequence** is said to be **strictly increasing** if each element is strictly greater than its previous one (if exists).

A **sequence** is said to be **strictly decreasing** if each element is strictly smaller than its previous one (if exists).

**Example 1:**

**Input:** n = 3, l = 4, r = 5

**Output:** 2

**Explanation:**

There are only 2 valid ZigZag arrays of length `n = 3` using values in the range `[4, 5]`:

- `[4, 5, 4]`
- `[5, 4, 5]`

**Example 2:**

**Input:** n = 3, l = 1, r = 3

**Output:** 10

**Explanation:**

​​​​​​​There are 10 valid ZigZag arrays of length `n = 3` using values in the range `[1, 3]`:

- `[1, 2, 1]`, `[1, 3, 1]`, `[1, 3, 2]`
- `[2, 1, 2]`, `[2, 1, 3]`, `[2, 3, 1]`, `[2, 3, 2]`
- `[3, 1, 2]`, `[3, 1, 3]`, `[3, 2, 3]`

All arrays meet the ZigZag conditions.

**Constraints:**

- `3 <= n <= 109`
- `1 <= l < r <= 75`​​​​​​​

## Hints

- Use matrix exponentiation
- Encode states in a vector of length `2*m` where `m = r - l + 1`: first `m` entries = "next compare = down" for values, next `m` = "next compare = up".
- Build a transition matrix `T` (size `2*m × 2*m`): from an `up,x` state go to `down,y` for every `y > x`, and from `down,x` go to `up,y` for every `y < x`.
- Use fast matrix exponentiation to compute `T^(n-1)`, apply it to the initial vector (ones in the block for starting `up` and separately for starting `down`), sum final entries, and add both results (for `n=1` return `m`).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def zigZagArrays(self, n: int, l: int, r: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int zigZagArrays(int n, int l, int r) {
        
    }
};
```
