---
id: "3900"
slug: "longest-balanced-substring-after-one-swap"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","prefix-sum"]
ac_rate: 26.592305205302296
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-balanced-substring-after-one-swap/"
leetcode_com_url: "https://leetcode.com/problems/longest-balanced-substring-after-one-swap/"
---

# 3900. 一次交换后的最长平衡子串 / Longest Balanced Substring After One Swap

## 中文题目

给你一个仅由字符 `'0'` 和 `'1'` 组成的二进制字符串 `s`。

如果一个字符串中 `0` 和 `1` 的数量 **相等**，则称该字符串是 **平衡** 字符串。

你最多可以让 `s` 中任意两个字符进行 **一次** 交换。之后，从 `s` 中选出一个 **平衡** 子串。

返回一个整数，表示你能够选取的 **平衡** 子串的 **最大** 长度。

**子串** 是字符串中的一个连续字符序列。

**示例 1：**

**输入：** s = "100001"

**输出：** 4

**解释：**

- 交换 `"100001"` 中标出的两个字符，字符串变为 `"101000"`。
- 选择子串 `"101000"`，它是平衡的，因为其中包含两个 `'0'` 和两个 `'1'`。

**示例 2：**

**输入：** s = "111"

**输出：** 0

**解释：**

- 可以选择不进行任何交换。
- 选择空子串。空子串也是平衡的，因为它包含 0 个 `'0'` 和 0 个 `'1'`。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由字符 `'0'` 和 `'1'` 组成。

## English Statement

You are given a binary string `s` consisting only of characters `'0'` and `'1'`.

A string is **balanced** if it contains an **equal** number of `'0'`s and `'1'`s.

You can perform **at most one** swap between any two characters in `s`. Then, you select a **balanced** substring from `s`.

Return an integer representing the **maximum** length of the **balanced** substring you can select.

**Example 1:**

**Input:** s = "100001"

**Output:** 4

**Explanation:**

- Swap `"100001"`. The string becomes `"101000"`.
- Select the substring `"101000"`, which is balanced because it has two `'0'`s and two `'1'`s.

**Example 2:**

**Input:** s = "111"

**Output:** 0

**Explanation:**

- Choose not to perform any swaps.
- Select the empty substring, which is balanced because it has zero `'0'`s and zero `'1'`s.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of the characters `'0'` and `'1'`.

## Hints

- A balanced substring has the same number of `0`s and `1`s.
- Even after one swap, the answer cannot exceed `2 * min(cnt0, cnt1)`.
- The swap is only useful if it can improve one chosen window.
- Look for a substring whose balance can be fixed by moving one mismatched character in or out.
- Track prefix balance and check how far a valid segment can extend after one swap.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestBalanced(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestBalanced(string s) {
        
    }
};
```
