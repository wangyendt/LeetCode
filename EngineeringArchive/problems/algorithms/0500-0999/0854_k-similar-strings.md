---
id: "854"
slug: "k-similar-strings"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","hash-table","string"]
ac_rate: 46.818084774433004
likes: 303
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-similar-strings/"
leetcode_com_url: "https://leetcode.com/problems/k-similar-strings/"
---

# 854. 相似度为 K 的字符串 / K-Similar Strings

## 中文题目

对于某些非负整数 `k` ，如果交换 `s1` 中两个字母的位置恰好 `k` 次，能够使结果字符串等于 `s2` ，则认为字符串 `s1` 和 `s2` 的 **相似度为** `k` **。**

给你两个字母异位词 `s1` 和 `s2` ，返回 `s1` 和 `s2` 的相似度 `k` 的最小值。

**示例 1：**

```
输入：s1 = "ab", s2 = "ba"
输出：1
```

**示例 2：**

```
输入：s1 = "abc", s2 = "bca"
输出：2
```

**提示：**

- `1 <= s1.length <= 20`
- `s2.length == s1.length`
- `s1` 和 `s2` 只包含集合 `{'a', 'b', 'c', 'd', 'e', 'f'}` 中的小写字母
- `s2` 是 `s1` 的一个字母异位词

## English Statement

Strings `s1` and `s2` are `k`**-similar** (for some non-negative integer `k`) if we can swap the positions of two letters in `s1` exactly `k` times so that the resulting string equals `s2`.

Given two anagrams `s1` and `s2`, return the smallest `k` for which `s1` and `s2` are `k`**-similar**.

**Example 1:**

```
Input: s1 = "ab", s2 = "ba"
Output: 1
Explanation: The two string are 1-similar because we can use one swap to change s1 to s2: "ab" --> "ba".
```

**Example 2:**

```
Input: s1 = "abc", s2 = "bca"
Output: 2
Explanation: The two strings are 2-similar because we can use two swaps to change s1 to s2: "abc" --> "bac" --> "bca".
```

**Constraints:**

- `1 <= s1.length <= 20`
- `s2.length == s1.length`
- `s1` and `s2` contain only lowercase letters from the set `{'a', 'b', 'c', 'd', 'e', 'f'}`.
- `s2` is an anagram of `s1`.

## Hints

_No hints available._

## Similar Questions

- [情侣牵手](https://leetcode.cn/problems/couples-holding-hands/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def kSimilarity(self, s1: str, s2: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int kSimilarity(string s1, string s2) {
        
    }
};
```
