---
id: "1941"
slug: "check-if-all-characters-have-equal-number-of-occurrences"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 74.58277111000639
likes: 31
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-all-characters-have-equal-number-of-occurrences/"
leetcode_com_url: "https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/"
---

# 1941. 检查是否所有字符出现次数相同 / Check if All Characters Have Equal Number of Occurrences

## 中文题目

给你一个字符串 `s` ，如果 `s` 是一个 **好** 字符串，请你返回 `true` ，否则请返回 `false` 。

如果 `s` 中出现过的 **所有** 字符的出现次数 **相同** ，那么我们称字符串 `s` 是 **好** 字符串。

**示例 1：**

```
输入：s = "abacbc"
输出：true
解释：s 中出现过的字符为 'a'，'b' 和 'c' 。s 中所有字符均出现 2 次。
```

**示例 2：**

```
输入：s = "aaabb"
输出：false
解释：s 中出现过的字符为 'a' 和 'b' 。
'a' 出现了 3 次，'b' 出现了 2 次，两者出现次数不同。
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 只包含小写英文字母。

## English Statement

Given a string `s`, return `true` *if* `s` *is a **good** string, or* `false` *otherwise*.

A string `s` is **good** if **all** the characters that appear in `s` have the **same** number of occurrences (i.e., the same frequency).

**Example 1:**

```
Input: s = "abacbc"
Output: true
Explanation: The characters that appear in s are 'a', 'b', and 'c'. All characters occur 2 times in s.
```

**Example 2:**

```
Input: s = "aaabb"
Output: false
Explanation: The characters that appear in s are 'a' and 'b'.
'a' occurs 3 times while 'b' occurs 2 times, which is not the same number of times.
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

## Hints

- Build a dictionary containing the frequency of each character appearing in s
- Check if all values in the dictionary are the same.

## Similar Questions

- [环和杆](https://leetcode.cn/problems/rings-and-rods/) (Easy)
- [使字符串中不同字符的数目相等](https://leetcode.cn/problems/make-number-of-distinct-characters-equal/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool areOccurrencesEqual(string s) {
        
    }
};
```
