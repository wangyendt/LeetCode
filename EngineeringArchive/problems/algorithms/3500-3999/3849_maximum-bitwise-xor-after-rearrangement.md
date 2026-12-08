---
id: "3849"
slug: "maximum-bitwise-xor-after-rearrangement"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","string"]
ac_rate: 77.58515815085158
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-bitwise-xor-after-rearrangement/"
leetcode_com_url: "https://leetcode.com/problems/maximum-bitwise-xor-after-rearrangement/"
---

# 3849. 重新排列后的最大按位异或值 / Maximum Bitwise XOR After Rearrangement

## 中文题目

给你两个长度均为 `n` 的二进制字符串 `s` 和 `t`。

你可以按任意顺序 **重新排列** `t` 中的字符，但 `s` **必须保持不变**。

返回一个长度为 `n` 的 **二进制字符串**，表示将 `s` 与重新排列后的 `t` 进行按位 **异或 (XOR)** 运算所能获得的 **最大** 整数值。

**示例 1:**

**输入:** s = "101", t = "011"

**输出:** "110"

**解释:**

- `t` 的一个最佳重新排列方式是 `"011"`。
- `s` 与重新排列后的 `t` 进行按位异或的结果是 `"101" XOR "011" = "110"`，这是可能的最大值。

**示例 2:**

**输入:** s = "0110", t = "1110"

**输出:** "1101"

**解释:**

- `t` 的一个最佳重新排列方式是 `"1011"`。
- `s` 与重新排列后的 `t` 进行按位异或的结果是 `"0110" XOR "1011" = "1101"`，这是可能的最大值。

**示例 3:**

**输入:** s = "0101", t = "1001"

**输出:** "1111"

**解释:**

- `t` 的一个最佳重新排列方式是 `"1010"`。
- `s` 与重新排列后的 `t` 进行按位异或的结果是 `"0101" XOR "1010" = "1111"`，这是可能的最大值。

**提示:**

- `1 <= n == s.length == t.length <= 2 * 105`
- `s[i]` 和 `t[i]` 不是 `'0'` 就是 `'1'`。

## English Statement

You are given two binary strings `s` and `t`​​​​​​​, each of length `n`.

You may **rearrange** the characters of `t` in any order, but `s` **must remain unchanged**.

Return a **binary string** of length `n` representing the **maximum** integer value obtainable by taking the bitwise **XOR** of `s` and rearranged `t`.

**Example 1:**

**Input:** s = "101", t = "011"

**Output:** "110"

**Explanation:**

- One optimal rearrangement of `t` is `"011"`.
- The bitwise XOR of `s` and rearranged `t` is `"101" XOR "011" = "110"`, which is the maximum possible.

**Example 2:**

**Input:** s = "0110", t = "1110"

**Output:** "1101"

**Explanation:**

- One optimal rearrangement of `t` is `"1011"`.
- The bitwise XOR of `s` and rearranged `t` is `"0110" XOR "1011" = "1101"`, which is the maximum possible.

**Example 3:**

**Input:** s = "0101", t = "1001"

**Output:** "1111"

**Explanation:**

- One optimal rearrangement of `t` is `"1010"`.
- The bitwise XOR of `s` and rearranged `t` is `"0101" XOR "1010" = "1111"`, which is the maximum possible.

**Constraints:**

- `1 <= n == s.length == t.length <= 2 * 105`
- `s[i]` and `t[i]` are either `'0'` or `'1'`.

## Hints

- Count how many `'0'` and `'1'` characters exist in `t`.
- To maximize XOR, try to place opposite bits: match `'1'` in `s` with `'0'` from `t`, and `'0'` in `s` with `'1'`.
- Greedily build the result from left to right, using available counts while maximizing each XOR bit.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumXor(self, s: str, t: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string maximumXor(string s, string t) {
        
    }
};
```
