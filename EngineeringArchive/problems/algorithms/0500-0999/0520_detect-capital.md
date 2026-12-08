---
id: "520"
slug: "detect-capital"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 57.41625138427464
likes: 315
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/detect-capital/"
leetcode_com_url: "https://leetcode.com/problems/detect-capital/"
---

# 520. 检测大写字母 / Detect Capital

## 中文题目

我们定义，在以下情况时，单词的大写用法是正确的：

- 全部字母都是大写，比如 `"USA"` 。
- 所有字母都不是大写，比如 `"leetcode"` 。
- 只有首字母大写， 比如 `"Google"` 。

给你一个字符串 `word` 。如果大写用法正确，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：word = "USA"
输出：true
```

**示例 2：**

```
输入：word = "FlaG"
输出：false
```

**提示：**

- `1 <= word.length <= 100`
- `word` 由小写和大写英文字母组成

## English Statement

We define the usage of capitals in a word to be right when one of the following cases holds:

- All letters in this word are capitals, like `"USA"`.
- All letters in this word are not capitals, like `"leetcode"`.
- Only the first letter in this word is capital, like `"Google"`.

Given a string `word`, return `true` if the usage of capitals in it is right.

**Example 1:**

```
Input: word = "USA"
Output: true
```

**Example 2:**

```
Input: word = "FlaG"
Output: false
```

**Constraints:**

- `1 <= word.length <= 100`
- `word` consists of lowercase and uppercase English letters.

## Hints

_No hints available._

## Similar Questions

- [将标题首字母大写](https://leetcode.cn/problems/capitalize-the-title/) (Easy)
- [统计特殊字母的数量 II](https://leetcode.cn/problems/count-the-number-of-special-characters-ii/) (Medium)
- [统计特殊字母的数量 I](https://leetcode.cn/problems/count-the-number-of-special-characters-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool detectCapitalUse(string word) {
        
    }
};
```
