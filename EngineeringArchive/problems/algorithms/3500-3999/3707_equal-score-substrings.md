---
id: "3707"
slug: "equal-score-substrings"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","prefix-sum"]
ac_rate: 66.82295155168565
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/equal-score-substrings/"
leetcode_com_url: "https://leetcode.com/problems/equal-score-substrings/"
---

# 3707. 相等子字符串分数 / Equal Score Substrings

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

一个字符串的 **得分** 是其字符在字母表中的位置之和，其中 `'a' = 1`，`'b' = 2`，...，`'z' = 26`。

请你判断是否存在一个下标 `i`，使得该字符串可以被拆分成两个 **非空子字符串** `s[0..i]` 和 `s[(i + 1)..(n - 1)]`，且它们的得分 **相等** 。

如果存在这样的拆分，则返回 `true`，否则返回 `false`。

一个 **子字符串** 是字符串中 **非空** 的连续字符序列。

**示例 1:**

**输入:** s = "adcb"

**输出:** true

**解释:**

在下标 `i = 1` 处拆分：

- 左子字符串 = `s[0..1] = "ad"`，得分 = `1 + 4 = 5`
- 右子字符串 = `s[2..3] = "cb"`，得分 = `3 + 2 = 5`

两个子字符串的得分相等，因此输出为 `true`。

**示例 2:**

**输入:** s = "bace"

**输出:** false

**解释:​​​​​​**

没有拆分能产生相等的得分，因此输出为 `false`。

**提示:**

- `2 <= s.length <= 100`
- `s` 由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

The **score** of a string is the sum of the positions of its characters in the alphabet, where `'a' = 1`, `'b' = 2`, ..., `'z' = 26`.

Determine whether there exists an index `i` such that the string can be split into two **non-empty** ****substrings**** `s[0..i]` and `s[(i + 1)..(n - 1)]` that have **equal** scores.

Return `true` if such a split exists, otherwise return `false`.

**Example 1:**

**Input:** s = "adcb"

**Output:** true

**Explanation:**

Split at index `i = 1`:

- Left substring = `s[0..1] = "ad"` with `score = 1 + 4 = 5`
- Right substring = `s[2..3] = "cb"` with `score = 3 + 2 = 5`

Both substrings have equal scores, so the output is `true`.

**Example 2:**

**Input:** s = "bace"

**Output:** false

**Explanation:​​​​​​**

**​​​​​​​**No split produces equal scores, so the output is `false`.

**Constraints:**

- `2 <= s.length <= 100`
- `s` consists of lowercase English letters.

## Hints

- Use brute-force

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def scoreBalance(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool scoreBalance(string s) {
        
    }
};
```
