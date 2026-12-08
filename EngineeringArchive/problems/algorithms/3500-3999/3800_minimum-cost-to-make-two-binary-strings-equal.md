---
id: "3800"
slug: "minimum-cost-to-make-two-binary-strings-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 48.62996158770807
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-two-binary-strings-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-two-binary-strings-equal/"
---

# 3800. 使二进制字符串相等的最小成本 / Minimum Cost to Make Two Binary Strings Equal

## 中文题目

给你两个长度为 `n` 的二进制字符串 `s` 和 `t`，以及三个 **正整数** `flipCost`、`swapCost` 和 `crossCost`。

你可以对字符串 `s` 和 `t` 应用以下操作任意次（顺序不限）：

- 选择任意下标 `i`，翻转 `s[i]` 或 `t[i]`（将 `'0'` 变为 `'1'` 或将 `'1'` 变为 `'0'`）。此操作的成本为 `flipCost`。
- 选择两个 **不同** 下标 `i` 和 `j`，交换 `s[i]` 和 `s[j]` 或 `t[i]` 和 `t[j]`。此操作的成本为 `swapCost`。
- 选择一个下标 `i`，交换 `s[i]` 和 `t[i]`。此操作的成本为 `crossCost`。

返回使字符串 `s` 和 `t` 相等所需的 **最小总成本**。

**示例 1：**

**输入:** s = "01000", t = "10111", flipCost = 10, swapCost = 2, crossCost = 2

**输出:** 16

**解释:**

我们可以执行以下操作：

- 交换 `s[0]` 和 `s[1]`（`swapCost = 2`）。操作后，`s = "10000"`，`t = "10111"`。
- 交换 `s[2]` 和 `t[2]`（`crossCost = 2`）。操作后，`s = "10100"`，`t = "10011"`。
- 交换 `s[2]` 和 `s[3]`（`swapCost = 2`）。操作后，`s = "10010"`，`t = "10011"`。
- 翻转 `s[4]`（`flipCost = 10`）。操作后，`s = t = "10011"`。

总成本为 `2 + 2 + 2 + 10 = 16`。

**示例 2：**

**输入:** s = "001", t = "110", flipCost = 2, swapCost = 100, crossCost = 100

**输出:** 6

**解释:**

翻转 `s` 的所有位即可使两个字符串相等，总成本为 `3 * flipCost = 3 * 2 = 6`。

**示例 3：**

**输入:** s = "1010", t = "1010", flipCost = 5, swapCost = 5, crossCost = 5

**输出:** 0

**解释:**

字符串已经相等，因此不需要任何操作。

**提示：**

- `n == s.length == t.length`
- `1 <= n <= 105`​​​​​​​
- `1 <= flipCost, swapCost, crossCost <= 109`
- `s` 和 `t` 仅由字符 `'0'` 和 `'1'` 组成。

## English Statement

You are given two binary strings `s` and `t`, both of length `n`, and three **positive** integers `flipCost`, `swapCost`, and `crossCost`.

You are allowed to apply the following operations any number of times (in any order) to the strings `s` and `t`:

- Choose any index `i` and flip `s[i]` or `t[i]` (change `'0'` to `'1'` or `'1'` to `'0'`). The cost of this operation is `flipCost`.
- Choose two **distinct** indices `i` and `j`, and swap either `s[i]` and `s[j]` or `t[i]` and `t[j]`. The cost of this operation is `swapCost`.
- Choose an index `i` and swap `s[i]` with `t[i]`. The cost of this operation is `crossCost`.

Return an integer denoting the **minimum** total cost needed to make the strings `s` and `t` equal.

**Example 1:**

**Input:** s = "01000", t = "10111", flipCost = 10, swapCost = 2, crossCost = 2

**Output:** 16

**Explanation:**

We can perform the following operations:

- Swap `s[0]` and `s[1]` (`swapCost = 2`). After this operation, `s = "10000"` and `t = "10111"`.
- Cross swap `s[2]` and `t[2]` (`crossCost = 2`). After this operation, `s = "10100"` and `t = "10011"`.
- Swap `s[2]` and `s[3]` (`swapCost = 2`). After this operation, `s = "10010"` and `t = "10011"`.
- Flip `s[4]` (`flipCost = 10`). After this operation, `s = t = "10011"`.

The total cost is `2 + 2 + 2 + 10 = 16`.

**Example 2:**

**Input:** s = "001", t = "110", flipCost = 2, swapCost = 100, crossCost = 100

**Output:** 6

**Explanation:**

Flipping all the bits of `s` makes the strings equal, and the total cost is `3 * flipCost = 3 * 2 = 6`.

**Example 3:**

**Input:** s = "1010", t = "1010", flipCost = 5, swapCost = 5, crossCost = 5

**Output:** 0

**Explanation:**

The strings are already equal, so no operations are required.

**Constraints:**

- `n == s.length == t.length`
- `1 <= n <= 105`​​​​​​​
- `1 <= flipCost, swapCost, crossCost <= 109`
- `s` and `t` consist only of the characters `'0'` and `'1'`.

## Hints

- Count mismatches: `a` = #(s = '0' , t = '1' ) `, b` = #(s = '1' , t = '0').
- Pair opposite mismatches: `p = min( a , b)`. Fix each pair with cost `min(swapCost , 2 * flipCost)`.
- Update counts: `a = a - p`, `b = b - p`. Let `r = abs( a - b)`.
- Fix remaining mismatches in pairs: each pair costs `min(crossCost + swapCost , 2 * flipCost)`.
- If one mismatch remains (`r % 2 == 1`), pay `flipCost`.
- Sum all costs for the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumCost(self, s: str, t: str, flipCost: int, swapCost: int, crossCost: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumCost(string s, string t, int flipCost, int swapCost, int crossCost) {
        
    }
};
```
