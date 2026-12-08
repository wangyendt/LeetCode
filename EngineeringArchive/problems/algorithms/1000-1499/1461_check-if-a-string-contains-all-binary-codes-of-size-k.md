---
id: "1461"
slug: "check-if-a-string-contains-all-binary-codes-of-size-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string","directed-acyclic-graph","hash-function","rolling-hash"]
ac_rate: 62.66857506361323
likes: 131
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-a-string-contains-all-binary-codes-of-size-k/"
leetcode_com_url: "https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/"
---

# 1461. 检查一个字符串是否包含所有长度为 K 的二进制子串 / Check If a String Contains All Binary Codes of Size K

## 中文题目

给你一个二进制字符串 `s` 和一个整数 `k` 。如果所有长度为 `k` 的二进制字符串都是 `s` 的子串，请返回 `true` ，否则请返回 `false` 。

**示例 1：**

```
输入：s = "00110110", k = 2
输出：true
解释：长度为 2 的二进制串包括 "00"，"01"，"10" 和 "11"。它们分别是 s 中下标为 0，1，3，2 开始的长度为 2 的子串。
```

**示例 2：**

```
输入：s = "0110", k = 1
输出：true
解释：长度为 1 的二进制串包括 "0" 和 "1"，显然它们都是 s 的子串。
```

**示例 3：**

```
输入：s = "0110", k = 2
输出：false
解释：长度为 2 的二进制串 "00" 没有出现在 s 中。
```

**提示：**

- `1 <= s.length <= 5 * 105`
- `s[i]` 不是`'0'` 就是 `'1'`
- `1 <= k <= 20`

## English Statement

Given a binary string `s` and an integer `k`, return `true` *if every binary code of length* `k` *is a substring of* `s`. Otherwise, return `false`.

**Example 1:**

```
Input: s = "00110110", k = 2
Output: true
Explanation: The binary codes of length 2 are "00", "01", "10" and "11". They can be all found as substrings at indices 0, 1, 3 and 2 respectively.
```

**Example 2:**

```
Input: s = "0110", k = 1
Output: true
Explanation: The binary codes of length 1 are "0" and "1", it is clear that both exist as a substring. 
```

**Example 3:**

```
Input: s = "0110", k = 2
Output: false
Explanation: The binary code "00" is of length 2 and does not exist in the array.
```

**Constraints:**

- `1 <= s.length <= 5 * 105`
- `s[i]` is either `'0'` or `'1'`.
- `1 <= k <= 20`

## Hints

- We need only to check all sub-strings of length k.
- The number of distinct sub-strings should be exactly 2^k.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasAllCodes(string s, int k) {
        
    }
};
```
