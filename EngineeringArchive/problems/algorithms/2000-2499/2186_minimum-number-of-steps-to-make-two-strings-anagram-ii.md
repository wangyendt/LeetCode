---
id: "2186"
slug: "minimum-number-of-steps-to-make-two-strings-anagram-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 73.36811659955765
likes: 25
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-steps-to-make-two-strings-anagram-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram-ii/"
---

# 2186. 制造字母异位词的最小步骤数 II / Minimum Number of Steps to Make Two Strings Anagram II

## 中文题目

给你两个字符串 `s` 和 `t` 。在一步操作中，你可以给 `s` 或者 `t` 追加 **任一字符** 。

返回使 `s` 和 `t` 互为 **字母异位词** 所需的最少步骤数*。*

**字母异位词** 指字母相同但是顺序不同（或者相同）的字符串。

**示例 1：**

```
输入：s = "leetcode", t = "coats"
输出：7
解释：
- 执行 2 步操作，将 "as" 追加到 s = "leetcode" 中，得到 s = "leetcodeas" 。
- 执行 5 步操作，将 "leede" 追加到 t = "coats" 中，得到 t = "coatsleede" 。
"leetcodeas" 和 "coatsleede" 互为字母异位词。
总共用去 2 + 5 = 7 步。
可以证明，无法用少于 7 步操作使这两个字符串互为字母异位词。
```

**示例 2：**

```
输入：s = "night", t = "thing"
输出：0
解释：给出的字符串已经互为字母异位词。因此，不需要任何进一步操作。
```

**提示：**

- `1 <= s.length, t.length <= 2 * 105`
- `s` 和 `t` 由小写英文字符组成

## English Statement

You are given two strings `s` and `t`. In one step, you can append **any character** to either `s` or `t`.

Return *the minimum number of steps to make* `s` *and* `t` ***anagrams** of each other.*

An **anagram** of a string is a string that contains the same characters with a different (or the same) ordering.

**Example 1:**

```
Input: s = "leetcode", t = "coats"
Output: 7
Explanation: 
- In 2 steps, we can append the letters in "as" onto s = "leetcode", forming s = "leetcodeas".
- In 5 steps, we can append the letters in "leede" onto t = "coats", forming t = "coatsleede".
"leetcodeas" and "coatsleede" are now anagrams of each other.
We used a total of 2 + 5 = 7 steps.
It can be shown that there is no way to make them anagrams of each other with less than 7 steps.
```

**Example 2:**

```
Input: s = "night", t = "thing"
Output: 0
Explanation: The given strings are already anagrams of each other. Thus, we do not need any further steps.
```

**Constraints:**

- `1 <= s.length, t.length <= 2 * 105`
- `s` and `t` consist of lowercase English letters.

## Hints

- Notice that for anagrams, the order of the letters is irrelevant.
- For each letter, we can count its frequency in s and t.
- For each letter, its contribution to the answer is the absolute difference between its frequency in s and t.

## Similar Questions

- [制造字母异位词的最小步骤数](https://leetcode.cn/problems/minimum-number-of-steps-to-make-two-strings-anagram/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minSteps(self, s: str, t: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSteps(string s, string t) {
        
    }
};
```
