---
id: "2278"
slug: "percentage-of-letter-in-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 82.0435332227226
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/percentage-of-letter-in-string/"
leetcode_com_url: "https://leetcode.com/problems/percentage-of-letter-in-string/"
---

# 2278. 字母在字符串中的百分比 / Percentage of Letter in String

## 中文题目

给你一个字符串 `s` 和一个字符 `letter` ，返回在 `s` 中等于 `letter` 字符所占的 **百分比** ，向下取整到最接近的百分比。

**示例 1：**

```
输入：s = "foobar", letter = "o"
输出：33
解释：
等于字母 'o' 的字符在 s 中占到的百分比是 2 / 6 * 100% = 33% ，向下取整，所以返回 33 。
```

**示例 2：**

```
输入：s = "jjjj", letter = "k"
输出：0
解释：
等于字母 'k' 的字符在 s 中占到的百分比是 0% ，所以返回 0 。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 由小写英文字母组成
- `letter` 是一个小写英文字母

## English Statement

Given a string `s` and a character `letter`, return *the **percentage** of characters in* `s` *that equal* `letter` ***rounded down** to the nearest whole percent.*

**Example 1:**

```
Input: s = "foobar", letter = "o"
Output: 33
Explanation:
The percentage of characters in s that equal the letter 'o' is 2 / 6 * 100% = 33% when rounded down, so we return 33.
```

**Example 2:**

```
Input: s = "jjjj", letter = "k"
Output: 0
Explanation:
The percentage of characters in s that equal the letter 'k' is 0%, so we return 0.
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.
- `letter` is a lowercase English letter.

## Hints

- Can we count the number of occurrences of letter in s?
- Recall that the percentage is calculated as (occurrences / total) \* 100.

## Similar Questions

- [根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int percentageLetter(string s, char letter) {
        
    }
};
```
