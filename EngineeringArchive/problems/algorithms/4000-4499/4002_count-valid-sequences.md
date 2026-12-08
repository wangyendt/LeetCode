---
id: "4002"
slug: "count-valid-sequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","combinatorics"]
ac_rate: 49.39862542955326
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-sequences/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-sequences/"
---

# 4002. 统计有效序列数目 / Count Valid Sequences

## 中文题目

给你两个**正**整数 `n` 和 `k`。

一个 **有效序列** 是一个由 `k` 个正整数组成的序列，满足以下条件：

- 序列中所有整数的 **和** 等于 `n`。
- 序列中所有整数的 **乘积** 是 **偶数** 。

返回有效序列的数量。由于答案可能很大，请将其对 `109 + 7` **取余** 后返回。

如果两个序列在任何下标处不同，则认为它们是 **不同** 的序列。例如，`[1, 1, 2]` 和 `[1, 2, 1]` 被认为是不同的序列。

**示例 1：**

**输入：** n = 5, k = 3

**输出：** 3

**解释：**

长度为 `k = 3` 且和为 5 的序列有：

| 序列 | 乘积 | 奇偶性 |
| --- | --- | --- |
| `[1, 1, 3]` | `1 * 1 * 3 = 3` | 奇数 |
| `[1, 2, 2]` | `1 * 2 * 2 = 4` | 偶数 |
| `[2, 1, 2]` | `2 * 1 * 2 = 4` | 偶数 |
| `[2, 2, 1]` | `2 * 2 * 1 = 4` | 偶数 |
| `[1, 3, 1]` | `1 * 3 * 1 = 3` | 奇数 |
| `[3, 1, 1]` | `3 * 1 * 1 = 3` | 奇数 |

有 3 个序列的乘积是偶数，因此答案是 3。

**示例 2：**

**输入：** n = 3, k = 2

**输出：** 2

**解释：**

长度为 `k = 2` 且和为 3 的序列有：

| 序列 | 乘积 | 奇偶性 |
| --- | --- | --- |
| `[1, 2]` | `1 * 2 = 2` | 偶数 |
| `[2, 1]` | `2 * 1 = 2` | 偶数 |

有 2 个序列的乘积是偶数，因此答案是 2。

**示例 3：**

**输入：** n = 5, k = 5

**输出：** 0

**解释：**

长度为 `k = 5` 且和为 5 的唯一可能序列是 `[1, 1, 1, 1, 1]`，它的乘积是奇数。因此，答案是 0。

**提示：**

- `1 <= n <= 5 * 105`
- `1 <= k <= n`

## English Statement

You are given two **positive** integers `n` and `k`.

A **valid sequence** is a sequence of `k` positive integers such that:

- The **sum** of all integers in the sequence is equal to `n`.
- The **product** of all integers in the sequence is **even**.

Return the number of valid sequences. Since the answer may be very large, return it **modulo** `109​​​​​​​ + 7`.

Two sequences are considered **different** if they differ at any index. For example, `[1, 1, 2]` and `[1, 2, 1]` are considered different sequences.

**Example 1:**

**Input:** n = 5, k = 3

**Output:** 3

**Explanation:**

The sequences of length `k = 3` whose sum is 5 are:

| Sequence | Product | Parity |
| --- | --- | --- |
| `[1, 1, 3]` | `1 * 1 * 3 = 3` | Odd |
| `[1, 2, 2]` | `1 * 2 * 2 = 4` | Even |
| `[2, 1, 2]` | `2 * 1 * 2 = 4` | Even |
| `[2, 2, 1]` | `2 * 2 * 1 = 4` | Even |
| `[1, 3, 1]` | `1 * 3 * 1 = 3` | Odd |
| `[3, 1, 1]` | `3 * 1 * 1 = 3` | Odd |

There are 3 sequences with an even product, thus the answer is 3.

**Example 2:**

**Input:** n = 3, k = 2

**Output:** 2

**Explanation:**

The sequences of length `k = 2` whose sum is 3 are:

| Sequence | Product | Parity |
| --- | --- | --- |
| `[1, 2]` | `1 * 2 = 2` | Even |
| `[2, 1]` | `2 * 1 = 2` | Even |

There are 2 sequences with an even product, thus the answer is 2.

**Example 3:**

**Input:** n = 5, k = 5

**Output:** 0

**Explanation:**

The only possible sequence of length `k = 5` whose sum is 5 is `[1, 1, 1, 1, 1]`, which has an odd product. Thus, the answer is 0.

**Constraints:**

- `1 <= n <= 5 * 105`
- `1 <= k <= n`

## Hints

- Count all sequences of `k` positive integers with sum `n`, then subtract those whose product is odd.
- Using stars and bars, the total number of such sequences is `C(n - 1, k - 1)`.
- The product is odd exactly when every element is odd. Write each element as `2 * x + 1` and count the resulting non-negative solutions.
- If `n - k` is odd, no sequence consisting entirely of odd integers exists. Otherwise, subtract `C((n + k) / 2 - 1, k - 1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countValidSequences(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidSequences(int n, int k) {
        
    }
};
```
