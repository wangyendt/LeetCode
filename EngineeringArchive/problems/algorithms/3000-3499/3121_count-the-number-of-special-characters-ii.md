---
id: "3121"
slug: "count-the-number-of-special-characters-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 56.7375026525601
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-special-characters-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-special-characters-ii/"
---

# 3121. 统计特殊字母的数量 II / Count the Number of Special Characters II

## 中文题目

给你一个字符串 `word`。如果 `word` 中同时出现某个字母 `c` 的小写形式和大写形式，并且 **每个** 小写形式的 `c` 都出现在第一个大写形式的 `c` 之前，则称字母 `c` 是一个 **特殊字母** 。

返回 `word` 中 **特殊字母** 的数量。

**示例 1:**

**输入：**word = "aaAbcBC"

**输出：**3

**解释：**

特殊字母是 `'a'`、`'b'` 和 `'c'`。

**示例 2:**

**输入：**word = "abc"

**输出：**0

**解释：**

`word` 中不存在特殊字母。

**示例 3:**

**输入：**word = "AbBCab"

**输出：**0

**解释：**

`word` 中不存在特殊字母。

**提示：**

- `1 <= word.length <= 2 * 105`
- `word` 仅由小写和大写英文字母组成。

## English Statement

You are given a string `word`. A letter `c` is called **special** if it appears **both** in lowercase and uppercase in `word`, and **every** lowercase occurrence of `c` appears before the **first** uppercase occurrence of `c`.

Return the number of **special** letters in `word`.

**Example 1:**

**Input:** word = "aaAbcBC"

**Output:** 3

**Explanation:**

The special characters are `'a'`, `'b'`, and `'c'`.

**Example 2:**

**Input:** word = "abc"

**Output:** 0

**Explanation:**

There are no special characters in `word`.

**Example 3:**

**Input:** word = "AbBCab"

**Output:** 0

**Explanation:**

There are no special characters in `word`.

**Constraints:**

- `1 <= word.length <= 2 * 105`
- `word` consists of only lowercase and uppercase English letters.

## Hints

- For each character `c`, store the first occurrence of its uppercase and the last occurrence of its lowercase.

## Similar Questions

- [检测大写字母](https://leetcode.cn/problems/detect-capital/) (Easy)
- [兼具大小写的最好英文字母](https://leetcode.cn/problems/greatest-english-letter-in-upper-and-lower-case/) (Easy)
- [统计特殊字母的数量 I](https://leetcode.cn/problems/count-the-number-of-special-characters-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSpecialChars(string word) {
        
    }
};
```
