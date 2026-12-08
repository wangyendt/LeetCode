---
id: "424"
slug: "longest-repeating-character-replacement"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 56.867989071281016
likes: 967
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-repeating-character-replacement/"
leetcode_com_url: "https://leetcode.com/problems/longest-repeating-character-replacement/"
---

# 424. 替换后的最长重复字符 / Longest Repeating Character Replacement

## 中文题目

给你一个字符串 `s` 和一个整数 `k` 。你可以选择字符串中的任一字符，并将其更改为任何其他大写英文字符。该操作最多可执行 `k` 次。

在执行上述操作后，返回 *包含相同字母的最长子字符串的长度。*

**示例 1：**

```
输入：s = "ABAB", k = 2
输出：4
解释：用两个'A'替换为两个'B',反之亦然。
```

**示例 2：**

```
输入：s = "AABABBA", k = 1
输出：4
解释：
将中间的一个'A'替换为'B',字符串变为 "AABBBBA"。
子串 "BBBB" 有最长重复字母, 答案为 4。
可能存在其他的方法来得到同样的结果。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由大写英文字母组成
- `0 <= k <= s.length`

## English Statement

You are given a string `s` and an integer `k`. You can choose any character of the string and change it to any other uppercase English character. You can perform this operation at most `k` times.

Return *the length of the longest substring containing the same letter you can get after performing the above operations*.

**Example 1:**

```
Input: s = "ABAB", k = 2
Output: 4
Explanation: Replace the two 'A's with two 'B's or vice versa.
```

**Example 2:**

```
Input: s = "AABABBA", k = 1
Output: 4
Explanation: Replace the one 'A' in the middle with 'B' and form "AABBBBA".
The substring "BBBB" has the longest repeating letters, which is 4.
There may exists other ways to achieve this answer too.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only uppercase English letters.
- `0 <= k <= s.length`

## Hints

_No hints available._

## Similar Questions

- [至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [使数组连续的最少操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-continuous/) (Hard)
- [考试的最大困扰度](https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/) (Medium)
- [由单个字符重复的最长子字符串](https://leetcode.cn/problems/longest-substring-of-one-repeating-character/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int characterReplacement(string s, int k) {
        
    }
};
```
