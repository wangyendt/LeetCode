---
id: "1147"
slug: "longest-chunked-palindrome-decomposition"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","two-pointers","string","dynamic-programming","hash-function","rolling-hash"]
ac_rate: 58.459449835306685
likes: 165
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-chunked-palindrome-decomposition/"
leetcode_com_url: "https://leetcode.com/problems/longest-chunked-palindrome-decomposition/"
---

# 1147. 段式回文 / Longest Chunked Palindrome Decomposition

## 中文题目

你会得到一个字符串 `text` 。你应该把它分成 `k` 个子字符串 `(subtext1, subtext2，…， subtextk)` ，要求满足:

- `subtexti`<sub> </sub>是 **非空** 字符串
- 所有子字符串的连接等于 `text` ( 即`subtext1 + subtext2 + ... + subtextk == text` )
- 对于所有 i 的有效值( 即 `1 <= i <= k` ) ，`subtexti == subtextk - i + 1` 均成立

返回`k`可能最大值。

**示例 1：**

```
输入：text = "ghiabcdefhelloadamhelloabcdefghi"
输出：7
解释：我们可以把字符串拆分成 "(ghi)(abcdef)(hello)(adam)(hello)(abcdef)(ghi)"。
```

**示例 2：**

```
输入：text = "merchant"
输出：1
解释：我们可以把字符串拆分成 "(merchant)"。
```

**示例 3：**

```
输入：text = "antaprezatepzapreanta"
输出：11
解释：我们可以把字符串拆分成 "(a)(nt)(a)(pre)(za)(tep)(za)(pre)(a)(nt)(a)"。
```

**提示：**

- `1 <= text.length <= 1000`
- `text` 仅由小写英文字符组成

## English Statement

You are given a string `text`. You should split it to k substrings `(subtext1, subtext2, ..., subtextk)` such that:

- `subtexti` is a **non-empty** string.
- The concatenation of all the substrings is equal to `text` (i.e., `subtext1 + subtext2 + ... + subtextk == text`).
- `subtexti == subtextk - i + 1` for all valid values of `i` (i.e., `1 <= i <= k`).

Return the largest possible value of `k`.

**Example 1:**

```
Input: text = "ghiabcdefhelloadamhelloabcdefghi"
Output: 7
Explanation: We can split the string on "(ghi)(abcdef)(hello)(adam)(hello)(abcdef)(ghi)".
```

**Example 2:**

```
Input: text = "merchant"
Output: 1
Explanation: We can split the string on "(merchant)".
```

**Example 3:**

```
Input: text = "antaprezatepzapreanta"
Output: 11
Explanation: We can split the string on "(a)(nt)(a)(pre)(za)(tep)(za)(pre)(a)(nt)(a)".
```

**Constraints:**

- `1 <= text.length <= 1000`
- `text` consists only of lowercase English characters.

## Hints

- Using a rolling hash, we can quickly check whether two strings are equal.
- Use that as the basis of a dp.

## Similar Questions

- [回文串重新排列查询](https://leetcode.cn/problems/palindrome-rearrangement-queries/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def longestDecomposition(self, text: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestDecomposition(string text) {
        
    }
};
```
