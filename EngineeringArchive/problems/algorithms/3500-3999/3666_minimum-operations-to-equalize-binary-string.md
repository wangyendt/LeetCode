---
id: "3666"
slug: "minimum-operations-to-equalize-binary-string"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","union-find","math","string","ordered-set"]
ac_rate: 44.65156105914899
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-equalize-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-equalize-binary-string/"
---

# 3666. 使二进制字符串全为 1 的最少操作次数 / Minimum Operations to Equalize Binary String

## 中文题目

给你一个二进制字符串 `s` 和一个整数 `k`。

在一次操作中，你必须选择 **恰好** `k` 个 **不同的** 下标，并将每个 `'0'` **翻转** 为 `'1'`，每个 `'1'` 翻转为 `'0'`。

返回使字符串中所有字符都等于 `'1'` 所需的 **最少** 操作次数。如果不可能，则返回 -1。

**示例 1:**

**输入：** s = "110", k = 1

**输出：** 1

**解释：**

- `s` 中有一个 `'0'`。
- 由于 `k = 1`，我们可以直接在一次操作中翻转它。

**示例 2:**

**输入：** s = "0101", k = 3

**输出：** 2

**解释：**

每次操作选择 `k = 3` 个下标的一种最优操作方案是：

- **操作 1**：翻转下标 `[0, 1, 3]`。`s` 从 `"0101"` 变为 `"1000"`。
- **操作 2**：翻转下标 `[1, 2, 3]`。`s` 从 `"1000"` 变为 `"1111"`。

因此，最少操作次数为 2。

**示例 3:**

**输入：** s = "101", k = 2

**输出：** -1

**解释：**

由于 `k = 2` 且 `s` 中只有一个 `'0'`，因此不可能通过翻转恰好 `k` 个位来使所有字符变为 `'1'`。因此，答案是 -1。

**提示:**

- `1 <= s.length <= 105`
- `s[i]` 的值为 `'0'` 或 `'1'`。
- `1 <= k <= s.length`

## English Statement

You are given a binary string `s`, and an integer `k`.

In one operation, you must choose **exactly** `k` **different** indices and **flip** each `'0'` to `'1'` and each `'1'` to `'0'`.

Return the **minimum** number of operations required to make all characters in the string equal to `'1'`. If it is not possible, return -1.

**Example 1:**

**Input:** s = "110", k = 1

**Output:** 1

**Explanation:**

- There is one `'0'` in `s`.
- Since `k = 1`, we can flip it directly in one operation.

**Example 2:**

**Input:** s = "0101", k = 3

**Output:** 2

**Explanation:**

One optimal set of operations choosing `k = 3` indices in each operation is:

- **Operation 1**: Flip indices `[0, 1, 3]`. `s` changes from `"0101"` to `"1000"`.
- **Operation 2**: Flip indices `[1, 2, 3]`. `s` changes from `"1000"` to `"1111"`.

Thus, the minimum number of operations is 2.

**Example 3:**

**Input:** s = "101", k = 2

**Output:** -1

**Explanation:**

Since `k = 2` and `s` has only one `'0'`, it is impossible to flip exactly `k` indices to make all `'1'`. Hence, the answer is -1.

**Constraints:**

- `1 <= s.length <= 10​​​​​​​5`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= k <= s.length`

## Hints

- Model state as `z` = number of zeros; flipping `k` picks `i` zeros (`i` between `max(0, k - (n - z))` and `min(k, z)`) and transforms `z` to `z'` = `z + k - 2 * i`, so `z'` lies in a contiguous range and has parity `(z + k) % 2`.
- Build a graph on states `0..n` and run `BFS` from initial `z` to reach `0`; each edge from `z` goes to all `z'` in that computed interval.
- For speed, keep two ordered sets of unvisited states by parity and erase ranges with `lower_bound` while `BFSing` to achieve near `O(n log n)` time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(string s, int k) {
        
    }
};
```
