---
id: "2423"
slug: "remove-letter-to-equalize-frequency"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 24.841347089741095
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-letter-to-equalize-frequency/"
leetcode_com_url: "https://leetcode.com/problems/remove-letter-to-equalize-frequency/"
---

# 2423. 删除字符使频率相同 / Remove Letter To Equalize Frequency

## 中文题目

给你一个下标从 **0** 开始的字符串 `word` ，字符串只包含小写英文字母。你需要选择 **一个** 下标并 **删除** 下标处的字符，使得 `word` 中剩余每个字母出现 **频率** 相同。

如果删除一个字母后，`word` 中剩余所有字母的出现频率都相同，那么返回 `true` ，否则返回 `false` 。

**注意：**

- 字母 `x` 的 **频率** 是这个字母在字符串中出现的次数。
- 你 **必须** 恰好删除一个字母，不能一个字母都不删除。

**示例 1：**

```
输入：word = "abcc"
输出：true
解释：选择下标 3 并删除该字母：word 变成 "abc" 且每个字母出现频率都为 1 。
```

**示例 2：**

```
输入：word = "aazz"
输出：false
解释：我们必须删除一个字母，所以要么 "a" 的频率变为 1 且 "z" 的频率为 2 ，要么两个字母频率反过来。所以不可能让剩余所有字母出现频率相同。
```

**提示：**

- `2 <= word.length <= 100`
- `word` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `word`, consisting of lowercase English letters. You need to select **one** index and **remove** the letter at that index from `word` so that the **frequency** of every letter present in `word` is equal.

Return `true` *if it is possible to remove one letter so that the frequency of all letters in* `word` *are equal, and* `false` *otherwise*.

**Note:**

- The **frequency** of a letter `x` is the number of times it occurs in the string.
- You **must** remove exactly one letter and cannot choose to do nothing.

**Example 1:**

```
Input: word = "abcc"
Output: true
Explanation: Select index 3 and delete it: word becomes "abc" and each character has a frequency of 1.
```

**Example 2:**

```
Input: word = "aazz"
Output: false
Explanation: We must delete a character, so either the frequency of "a" is 1 and the frequency of "z" is 2, or vice versa. It is impossible to make all present letters have equal frequency.
```

**Constraints:**

- `2 <= word.length <= 100`
- `word` consists of lowercase English letters only.

## Hints

- Brute force all letters that could be removed.
- Use a frequency array of size 26.

## Similar Questions

- [最大相等频率](https://leetcode.cn/problems/maximum-equal-frequency/) (Hard)
- [字符频次唯一的最小删除次数](https://leetcode.cn/problems/minimum-deletions-to-make-character-frequencies-unique/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def equalFrequency(self, word: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool equalFrequency(string word) {
        
    }
};
```
