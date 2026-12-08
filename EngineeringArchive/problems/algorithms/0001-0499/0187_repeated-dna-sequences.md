---
id: "187"
slug: "repeated-dna-sequences"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string","sliding-window","hash-function","rolling-hash","boyer-moore-string-search-algorithm","z-algorithm"]
ac_rate: 55.6664210456855
likes: 638
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/repeated-dna-sequences/"
leetcode_com_url: "https://leetcode.com/problems/repeated-dna-sequences/"
---

# 187. 重复的DNA序列 / Repeated DNA Sequences

## 中文题目

**DNA序列** 由一系列核苷酸组成，缩写为 `'A'`, `'C'`, `'G'` 和 `'T'`.。

- 例如，`"ACGAATTCCG"` 是一个 **DNA序列** 。

在研究 **DNA** 时，识别 DNA 中的重复序列非常有用。

给定一个表示 **DNA序列** 的字符串 `s` ，返回所有在 DNA 分子中出现不止一次的 **长度为 `10`** 的序列(子字符串)。你可以按 **任意顺序** 返回答案。

**示例 1：**

```
输入：s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
输出：["AAAAACCCCC","CCCCCAAAAA"]
```

**示例 2：**

```
输入：s = "AAAAAAAAAAAAA"
输出：["AAAAAAAAAA"]
```

**提示：**

- `0 <= s.length <= 105`
- `s[i]``==``'A'`、`'C'`、`'G'` or `'T'`

## English Statement

The **DNA sequence** is composed of a series of nucleotides abbreviated as `'A'`, `'C'`, `'G'`, and `'T'`.

- For example, `"ACGAATTCCG"` is a **DNA sequence**.

When studying **DNA**, it is useful to identify repeated sequences within the DNA.

Given a string `s` that represents a **DNA sequence**, return all the **`10`-letter-long** sequences (substrings) that occur more than once in a DNA molecule. You may return the answer in **any order**.

**Example 1:**

```
Input: s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
Output: ["AAAAACCCCC","CCCCCAAAAA"]
```

**Example 2:**

```
Input: s = "AAAAAAAAAAAAA"
Output: ["AAAAAAAAAA"]
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'A'`, `'C'`, `'G'`, or `'T'`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findRepeatedDnaSequences(string s) {
        
    }
};
```
