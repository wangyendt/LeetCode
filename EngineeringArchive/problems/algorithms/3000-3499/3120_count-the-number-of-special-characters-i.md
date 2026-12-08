---
id: "3120"
slug: "count-the-number-of-special-characters-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 77.40684355516892
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-special-characters-i/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-special-characters-i/"
---

# 3120. 统计特殊字母的数量 I / Count the Number of Special Characters I

## 中文题目

给你一个字符串 `word`。如果 `word` 中同时存在某个字母的小写形式和大写形式，则称这个字母为 **特殊字母** 。

返回 `word` 中 **特殊字母** 的数量。

**示例 1:**

**输入：**word = "aaAbcBC"

**输出：**3

**解释：**

`word` 中的特殊字母是 `'a'`、`'b'` 和 `'c'`。

**示例 2:**

**输入：**word = "abc"

**输出：**0

**解释：**

`word` 中不存在大小写形式同时出现的字母。

**示例 3:**

**输入：**word = "abBCab"

**输出：**1

**解释：**

`word` 中唯一的特殊字母是 `'b'`。

**提示：**

- `1 <= word.length <= 50`
- `word` 仅由小写和大写英文字母组成。

## English Statement

You are given a string `word`. A letter is called **special** if it appears **both** in lowercase and uppercase in `word`.

Return the number of **special** letters in `word`.

**Example 1:**

**Input:** word = "aaAbcBC"

**Output:** 3

**Explanation:**

The special characters in `word` are `'a'`, `'b'`, and `'c'`.

**Example 2:**

**Input:** word = "abc"

**Output:** 0

**Explanation:**

No character in `word` appears in uppercase.

**Example 3:**

**Input:** word = "abBCab"

**Output:** 1

**Explanation:**

The only special character in `word` is `'b'`.

**Constraints:**

- `1 <= word.length <= 50`
- `word` consists of only lowercase and uppercase English letters.

## Hints

- The constraints are small. For all 52 characters, check if they are present in `word`.

## Similar Questions

- [检测大写字母](https://leetcode.cn/problems/detect-capital/) (Easy)
- [兼具大小写的最好英文字母](https://leetcode.cn/problems/greatest-english-letter-in-upper-and-lower-case/) (Easy)
- [统计特殊字母的数量 II](https://leetcode.cn/problems/count-the-number-of-special-characters-ii/) (Medium)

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
