---
id: "3955"
slug: "valid-binary-strings-with-cost-limit"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","string","backtracking","enumeration"]
ac_rate: 78.53085952290799
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-binary-strings-with-cost-limit/"
leetcode_com_url: "https://leetcode.com/problems/valid-binary-strings-with-cost-limit/"
---

# 3955. 成本限制的有效二进制字符串 / Valid Binary Strings With Cost Limit

## 中文题目

给你两个整数 `n` 和 `k`。

二进制字符串 `s` 的 **成本** 定义为所有满足 `s[i] == '1'` 的下标 `i`（从 0 开始）的总和。

如果一个二进制字符串满足以下条件，则认为它是 **有效** 的：

- 不包含两个连续的 `'1'` 字符。
- 它的 **成本 小于等于** `k`。

返回所有长度为 `n` 的有效二进制字符串列表，顺序不限。

**示例 1：**

**输入：** n = 3, k = 1

**输出：** \["000","010","100"\]

**解释：**

长度为 3 且不含连续 `'1'` 的二进制字符串有：

- `"000"`：`cost = 0`
- `"100"`：`cost = 0`
- `"010"`：`cost = 1`
- `"001"`：`cost = 2`
- `"101"`：`cost = 0 + 2 = 2`

其中，成本小于等于 `k = 1` 的字符串为 `"000"`、`"010"` 和 `"100"`。

因此，有效字符串为 `["000", "010", "100"]`。

**示例 2：**

**输入：** n = 1, k = 0

**输出：** \["0","1"\]

**解释：**

长度为 1 的有效二进制字符串为 `"0"` 和 `"1"`。

因此，答案为 `["0", "1"]`。

**提示：**

- `1 <= n <= 12`
- `0 <= k <= n * (n - 1) / 2`

## English Statement

You are given two integers `n` and `k`.

The **cost** of a binary string `s` is defined as the sum of all indices `i` (0-based) such that `s[i] == '1'`.

A binary string is considered **valid** if:

- It does not contain two consecutive `'1'` characters.
- Its cost is **less than or equal** to `k`.

Return a list of all valid binary strings of length `n` in any order.

**Example 1:**

**Input:** n = 3, k = 1

**Output:** \["000","010","100"\]

**Explanation:**

The binary strings of length 3 without consecutive `'1'` characters are:

- `"000"` : `cost = 0`
- "`100"` : `cost = 0`
- `"010"` : `cost = 1`
- `"001"` : `cost = 2`
- `"101"` : `cost = 0 + 2 = 2`

Among these, the strings with cost less than or equal to `k = 1` are `"000"`, `"010"` and `"100"`.

Thus, the valid strings are `["000", "010", "100"]`.

**Example 2:**

**Input:** n = 1, k = 0

**Output:** \["0","1"\]

**Explanation:**

The valid binary strings of length 1 are `"0"` and `"1"`.

Thus the answer is `["0", "1"]`.

**Constraints:**

- `1 <= n <= 12`
- `0 <= k <= n * (n - 1) / 2`

## Hints

- Build the string from left to right using backtracking.
- At index `i`, you can place `'1'` only if the previous character is not `'1'` and the new cost does not exceed `k`.
- Whenever the string reaches length `n`, add it to the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> generateValidStrings(int n, int k) {
        
    }
};
```
