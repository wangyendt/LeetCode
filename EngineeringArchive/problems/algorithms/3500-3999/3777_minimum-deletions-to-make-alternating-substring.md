---
id: "3777"
slug: "minimum-deletions-to-make-alternating-substring"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","string"]
ac_rate: 55.44104274022431
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-deletions-to-make-alternating-substring/"
leetcode_com_url: "https://leetcode.com/problems/minimum-deletions-to-make-alternating-substring/"
---

# 3777. 使子字符串变交替的最少删除次数 / Minimum Deletions to Make Alternating Substring

## 中文题目

给你一个长度为 `n` 的字符串 `s`，其中仅包含字符 `'A'` 和 `'B'`。

你还获得了一个长度为 `q` 的二维整数数组 `queries`，其中每个 `queries[i]` 是以下形式之一：

- `[1, j]`：**反转** `s` 中下标为 `j` 的字符，即 `'A'` 变为 `'B'`（反之亦然）。此操作会修改 `s` 并影响后续查询。
- `[2, l, r]`：**计算** 使 **子字符串** `s[l..r]` 变成 **交替字符串** 所需的 **最小** 字符删除数。此操作不会修改 `s`；`s` 的长度保持为 `n`。

如果 **子字符串** 中不存在两个 **相邻** 字符 **相等** 的情况，则该子字符串是 **交替字符串**。长度为 1 的子字符串始终是交替字符串。

返回一个整数数组 `answer`，其中 `answer[i]` 是第 `i` 个类型为 `[2, l, r]` 的查询的结果。

**子字符串** 是字符串中一段连续的 **非空** 字符序列。

**示例 1：**

**输入：**s = "ABA", queries = \[\[2,1,2\],\[1,1\],\[2,0,2\]\]

**输出：**\[0,2\]

**解释：**

| `i` | `queries[i]` | `j` | `l` | `r` | **查询前的 `s`** | `s[l..r]` | **结果** | **答案** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 1, 2\] | - | 1 | 2 | `"ABA"` | `"BA"` | 已经是交替字符串 | 0 |
| 1 | \[1, 1\] | 1 | - | - | `"ABA"` | - | 将 `s[1]` 从 `'B'` 反转为 `'A'` | - |
| 2 | \[2, 0, 2\] | - | 0 | 2 | `"AAA"` | `"AAA"` | 删除任意两个 `'A'` 以得到 `"A"` | 2 |

因此，答案是 `[0, 2]`。

**示例 2：**

**输入：**s = "ABB", queries = \[\[2,0,2\],\[1,2\],\[2,0,2\]\]

**输出：**\[1,0\]

**解释：**

| `i` | `queries[i]` | `j` | `l` | `r` | **查询前的 `s`** | `s[l..r]` | **结果** | **答案** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 0, 2\] | - | 0 | 2 | `"ABB"` | `"ABB"` | 删除一个 `'B'` 以得到 `"AB"` | 1 |
| 1 | \[1, 2\] | 2 | - | - | `"ABB"` | - | 将 `s[2]` 从 `'B'` 反转为 `'A'` | - |
| 2 | \[2, 0, 2\] | - | 0 | 2 | `"ABA"` | `"ABA"` | 已经是交替字符串 | 0 |

因此，答案是 `[1, 0]`。

**示例 3：**

**输入：**s = "BABA", queries = \[\[2,0,3\],\[1,1\],\[2,1,3\]\]

**输出：**\[0,1\]

**解释：**

| `i` | `queries[i]` | `j` | `l` | `r` | **查询前的 `s`** | `s[l..r]` | **结果** | **答案** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 0, 3\] | - | 0 | 3 | `"BABA"` | `"BABA"` | 已经是交替字符串 | 0 |
| 1 | \[1, 1\] | 1 | - | - | `"BABA"` | - | 将 `s[1]` 从 `'A'` 反转为 `'B'` | - |
| 2 | \[2, 1, 3\] | - | 1 | 3 | `"BBBA"` | `"BBA"` | 删除一个 `'B'` 以得到 `"BA"` | 1 |

因此，答案是 `[0, 1]`。

**提示：**

- `1 <= n == s.length <= 105`
- `s[i]` 要么是 `'A'`，要么是 `'B'`。
- `1 <= q == queries.length <= 105`
- `queries[i].length == 2` 或 `3`

  - `queries[i] == [1, j]` 或
  - `queries[i] == [2, l, r]`
  - `0 <= j <= n - 1`
  - `0 <= l <= r <= n - 1`

## English Statement

You are given a string `s` of length `n` consisting only of the characters `'A'` and `'B'`.

You are also given a 2D integer array `queries` of length `q`, where each `queries[i]` is one of the following:

- `[1, j]`: **Flip** the character at index `j` of `s` i.e. `'A'` changes to `'B'` (and vice versa). This operation mutates `s` and affects subsequent queries.
- `[2, l, r]`: **Compute** the **minimum** number of character deletions required to make the **substring** `s[l..r]` **alternating**. This operation does not modify `s`; the length of `s` remains `n`.

A **substring** is **alternating** if no two **adjacent** characters are **equal**. A substring of length 1 is always alternating.

Return an integer array `answer`, where `answer[i]` is the result of the `ith` query of type `[2, l, r]`.

**Example 1:**

**Input:** s = "ABA", queries = \[\[2,1,2\],\[1,1\],\[2,0,2\]\]

**Output:** \[0,2\]

**Explanation:**

| `i` | `queries[i]` | `j` | `l` | `r` | **`s` before query** | `s[l..r]` | **Result** | **Answer** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 1, 2\] | - | 1 | 2 | `"ABA"` | `"BA"` | Already alternating | 0 |
| 1 | \[1, 1\] | 1 | - | - | `"ABA"` | - | Flip `s[1]` from `'B'` to `'A'` | - |
| 2 | \[2, 0, 2\] | - | 0 | 2 | `"AAA"` | `"AAA"` | Delete any two `'A'`s to get `"A"` | 2 |

Thus, the answer is `[0, 2]`.

**Example 2:**

**Input:** s = "ABB", queries = \[\[2,0,2\],\[1,2\],\[2,0,2\]\]

**Output:** \[1,0\]

**Explanation:**

| `i` | `queries[i]` | `j` | `l` | `r` | **`s` before query** | `s[l..r]` | **Result** | **Answer** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 0, 2\] | - | 0 | 2 | `"ABB"` | `"ABB"` | Delete one `'B'` to get `"AB"` | 1 |
| 1 | \[1, 2\] | 2 | - | - | `"ABB"` | - | Flip `s[2]` from `'B'` to `'A'` | - |
| 2 | \[2, 0, 2\] | - | 0 | 2 | `"ABA"` | `"ABA"` | Already alternating | 0 |

Thus, the answer is `[1, 0]`.

**Example 3:**

**Input:** s = "BABA", queries = \[\[2,0,3\],\[1,1\],\[2,1,3\]\]

**Output:** \[0,1\]

**Explanation:**

| `i` | `queries[i]` | `j` | `l` | `r` | **`s` before query** | `s[l..r]` | **Result** | **Answer** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[2, 0, 3\] | - | 0 | 3 | `"BABA"` | `"BABA"` | Already alternating | 0 |
| 1 | \[1, 1\] | 1 | - | - | `"BABA"` | - | Flip `s[1]` from `'A'` to `'B'` | - |
| 2 | \[2, 1, 3\] | - | 1 | 3 | `"BBBA"` | `"BBA"` | Delete one `'B'` to get `"BA"` | 1 |

Thus, the answer is `[0, 1]`.

**Constraints:**

- `1 <= n == s.length <= 105`
- `s[i]` is either `'A'` or `'B'`.
- `1 <= q == queries.length <= 105`
- `queries[i].length == 2` or `3`

  - `queries[i] == [1, j]` or,
  - `queries[i] == [2, l, r]`
  - `0 <= j <= n - 1`
  - `0 <= l <= r <= n - 1`

## Hints

- Use a Fenwick tree (BIT) over an auxiliary array `eq`.
- Define `eq[i] = 1` if `i >= 1` and `s[i] == s[i - 1]`, otherwise `eq[i] = 0`.
- For a type-2 query `[2, l, r]` the answer is `sum(eq[l+1..r])` (count of equal adjacent pairs in the substring).
- For a flip `[1, j]`, recompute and update `eq[j]` and `eq[j + 1]`; each flip changes at most two `eq` values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDeletions(self, s: str, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minDeletions(string s, vector<vector<int>>& queries) {
        
    }
};
```
