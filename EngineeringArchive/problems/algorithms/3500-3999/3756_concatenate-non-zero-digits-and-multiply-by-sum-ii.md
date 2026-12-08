---
id: "3756"
slug: "concatenate-non-zero-digits-and-multiply-by-sum-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","prefix-sum"]
ac_rate: 41.84263812554238
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/"
leetcode_com_url: "https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/"
---

# 3756. 连接非零数字并乘以其数字和 II / Concatenate Non-Zero Digits and Multiply by Sum II

## 中文题目

给你一个长度为 `m` 的字符串 `s`，其中仅包含数字。另给你一个二维整数数组 `queries`，其中 `queries[i] = [li, ri]`。

对于每个 `queries[i]`，提取 **子串** `s[li..ri]`，然后执行以下操作：

- 将子串中所有 **非零数字** 按照原始顺序连接起来，形成一个新的整数 `x`。如果没有非零数字，则 `x = 0`。
- 令 `sum` 为 `x` 中所有数字的 **数字和** 。答案为 `x * sum`。

返回一个整数数组 `answer`，其中 `answer[i]` 是第 `i` 个查询的答案。

由于答案可能非常大，请返回其对 `109 + 7` 取余数的结果。

**子串** 是字符串中的一个连续、**非空** 字符序列。

**示例 1：**

**输入：** s = "10203004", queries = \[\[0,7\],\[1,3\],\[4,6\]\]

**输出：** \[12340, 4, 9\]

**解释：**

- `s[0..7] = "10203004"`

  - `x = 1234`
  - `sum = 1 + 2 + 3 + 4 = 10`
  - 因此，答案是 `1234 * 10 = 12340`。
- `s[1..3] = "020"`

  - `x = 2`
  - `sum = 2`
  - 因此，答案是 `2 * 2 = 4`。
- `s[4..6] = "300"`

  - `x = 3`
  - `sum = 3`
  - 因此，答案是 `3 * 3 = 9`。

**示例 2：**

**输入：** s = "1000", queries = \[\[0,3\],\[1,1\]\]

**输出：** \[1, 0\]

**解释：**

- `s[0..3] = "1000"`

  - `x = 1`
  - `sum = 1`
  - 因此，答案是 `1 * 1 = 1`。
- `s[1..1] = "0"`

  - `x = 0`
  - `sum = 0`
  - 因此，答案是 `0 * 0 = 0`。

**示例 3：**

**输入：** s = "9876543210", queries = \[\[0,9\]\]

**输出：** \[444444137\]

**解释：**

- `s[0..9] = "9876543210"`

  - `x = 987654321`
  - `sum = 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45`
  - 因此，答案是 `987654321 * 45 = 44444444445`。
  - 返回结果为 `44444444445 mod (109 + 7) = 444444137`。

**提示：**

- `1 <= m == s.length <= 105`
- `s` 仅由数字组成。
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`
- `0 <= li <= ri < m`

## English Statement

You are given a string `s` of length `m` consisting of digits. You are also given a 2D integer array `queries`, where `queries[i] = [li, ri]`.

For each `queries[i]`, extract the **substring** `s[li..ri]`. Then, perform the following:

- Form a new integer `x` by concatenating all the **non-zero digits** from the substring in their original order. If there are no non-zero digits, `x = 0`.
- Let `sum` be the **sum of digits** in `x`. The answer is `x * sum`.

Return an array of integers `answer` where `answer[i]` is the answer to the `ith` query.

Since the answers may be very large, return them **modulo** `109 + 7`.

**Example 1:**

**Input:** s = "10203004", queries = \[\[0,7\],\[1,3\],\[4,6\]\]

**Output:** \[12340, 4, 9\]

**Explanation:**

- `s[0..7] = "10203004"`

  - `x = 1234`
  - `sum = 1 + 2 + 3 + 4 = 10`
  - Therefore, answer is `1234 * 10 = 12340`.
- `s[1..3] = "020"`

  - `x = 2`
  - `sum = 2`
  - Therefore, the answer is `2 * 2 = 4`.
- `s[4..6] = "300"`

  - `x = 3`
  - `sum = 3`
  - Therefore, the answer is `3 * 3 = 9`.

**Example 2:**

**Input:** s = "1000", queries = \[\[0,3\],\[1,1\]\]

**Output:** \[1, 0\]

**Explanation:**

- `s[0..3] = "1000"`

  - `x = 1`
  - `sum = 1`
  - Therefore, the answer is `1 * 1 = 1`.
- `s[1..1] = "0"`

  - `x = 0`
  - `sum = 0`
  - Therefore, the answer is `0 * 0 = 0`.

**Example 3:**

**Input:** s = "9876543210", queries = \[\[0,9\]\]

**Output:** \[444444137\]

**Explanation:**

- `s[0..9] = "9876543210"`

  - `x = 987654321`
  - `sum = 9 + 8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 45`
  - Therefore, the answer is `987654321 * 45 = 44444444445`.
  - We return `44444444445 modulo (109 + 7) = 444444137`.

**Constraints:**

- `1 <= m == s.length <= 105`
- `s` consists of digits only.
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`
- `0 <= li <= ri < m`

## Hints

- Track only nonzero digits: store their values and positions and keep a prefix sum for digit sums.
- Also build prefix concatenation values `P`, `pow10`, and set `mod = 109+7` so any compressed substring number is obtainable from prefixes.
- Map each query `[l, r]` to the compressed list using precomputed mapping arrays (first nonzero at or after `i`
- If the mapped range is empty return `0`; otherwise get `x` from `P`, get `sum` from the digit-prefix, and return `(x * sum) % mod`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sumAndMultiply(string s, vector<vector<int>>& queries) {
        
    }
};
```
