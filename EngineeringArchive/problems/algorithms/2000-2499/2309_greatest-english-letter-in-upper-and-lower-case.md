---
id: "2309"
slug: "greatest-english-letter-in-upper-and-lower-case"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","enumeration"]
ac_rate: 72.20707871104068
likes: 56
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/greatest-english-letter-in-upper-and-lower-case/"
leetcode_com_url: "https://leetcode.com/problems/greatest-english-letter-in-upper-and-lower-case/"
---

# 2309. 兼具大小写的最好英文字母 / Greatest English Letter in Upper and Lower Case

## 中文题目

给你一个由英文字母组成的字符串 `s` ，请你找出并返回 `s` 中的 **最好** 英文字母。返回的字母必须为大写形式。如果不存在满足条件的字母，则返回一个空字符串。

**最好** 英文字母的大写和小写形式必须 **都** 在 `s` 中出现。

英文字母 `b` 比另一个英文字母 `a` **更好** 的前提是：英文字母表中，`b` 在 `a` 之 **后** 出现。

**示例 1：**

```
输入：s = "lEeTcOdE"
输出："E"
解释：
字母 'E' 是唯一一个大写和小写形式都出现的字母。
```

**示例 2：**

```
输入：s = "arRAzFif"
输出："R"
解释：
字母 'R' 是大写和小写形式都出现的最好英文字母。
注意 'A' 和 'F' 的大写和小写形式也都出现了，但是 'R' 比 'F' 和 'A' 更好。
```

**示例 3：**

```
输入：s = "AbCdEfGhIjK"
输出：""
解释：
不存在大写和小写形式都出现的字母。
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 由小写和大写英文字母组成

## English Statement

Given a string of English letters `s`, return *the **greatest** English letter which occurs as **both** a lowercase and uppercase letter in* `s`. The returned letter should be in **uppercase**. If no such letter exists, return *an empty string*.

An English letter `b` is **greater** than another letter `a` if `b` appears **after** `a` in the English alphabet.

**Example 1:**

```
Input: s = "lEeTcOdE"
Output: "E"
Explanation:
The letter 'E' is the only letter to appear in both lower and upper case.
```

**Example 2:**

```
Input: s = "arRAzFif"
Output: "R"
Explanation:
The letter 'R' is the greatest letter to appear in both lower and upper case.
Note that 'A' and 'F' also appear in both lower and upper case, but 'R' is greater than 'F' or 'A'.
```

**Example 3:**

```
Input: s = "AbCdEfGhIjK"
Output: ""
Explanation:
There is no letter that appears in both lower and upper case.
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase and uppercase English letters.

## Hints

- Consider iterating through the string and storing each unique character that occurs in a set.
- From Z to A, check whether both the uppercase and lowercase version occur in the set.

## Similar Questions

- [统计特殊字母的数量 II](https://leetcode.cn/problems/count-the-number-of-special-characters-ii/) (Medium)
- [统计特殊字母的数量 I](https://leetcode.cn/problems/count-the-number-of-special-characters-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def greatestLetter(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string greatestLetter(string s) {
        
    }
};
```
