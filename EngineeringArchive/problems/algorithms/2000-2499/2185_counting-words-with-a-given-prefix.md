---
id: "2185"
slug: "counting-words-with-a-given-prefix"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string","string-matching"]
ac_rate: 81.51582155001022
likes: 58
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/counting-words-with-a-given-prefix/"
leetcode_com_url: "https://leetcode.com/problems/counting-words-with-a-given-prefix/"
---

# 2185. 统计包含给定前缀的字符串 / Counting Words With a Given Prefix

## 中文题目

给你一个字符串数组 `words` 和一个字符串 `pref` 。

返回 `words` 中以 `pref` 作为 **前缀** 的字符串的数目。

字符串 `s` 的 **前缀** 就是 `s` 的任一前导连续字符串。

**示例 1：**

```
输入：words = ["pay","attention","practice","attend"], pref = "at"
输出：2
解释：以 "at" 作为前缀的字符串有两个，分别是："attention" 和 "attend" 。
```

**示例 2：**

```
输入：words = ["leetcode","win","loops","success"], pref = "code"
输出：0
解释：不存在以 "code" 作为前缀的字符串。
```

**提示：**

- `1 <= words.length <= 100`
- `1 <= words[i].length, pref.length <= 100`
- `words[i]` 和 `pref` 由小写英文字母组成

## English Statement

You are given an array of strings `words` and a string `pref`.

Return *the number of strings in* `words` *that contain* `pref` *as a **prefix***.

A **prefix** of a string `s` is any leading contiguous substring of `s`.

**Example 1:**

```
Input: words = ["pay","attention","practice","attend"], pref = "at"
Output: 2
Explanation: The 2 strings that contain "at" as a prefix are: "attention" and "attend".
```

**Example 2:**

```
Input: words = ["leetcode","win","loops","success"], pref = "code"
Output: 0
Explanation: There are no strings that contain "code" as a prefix.
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length, pref.length <= 100`
- `words[i]` and `pref` consist of lowercase English letters.

## Hints

- Go through each word in words and increment the answer if pref is a prefix of the word.

## Similar Questions

- [检查单词是否为句中其他单词的前缀](https://leetcode.cn/problems/check-if-a-word-occurs-as-a-prefix-of-any-word-in-a-sentence/) (Easy)
- [统计是给定字符串前缀的字符串数目](https://leetcode.cn/problems/count-prefixes-of-a-given-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int prefixCount(vector<string>& words, string pref) {
        
    }
};
```
