---
id: "3"
slug: "longest-substring-without-repeating-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 43.14018524209332
likes: 11733
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-substring-without-repeating-characters/"
leetcode_com_url: "https://leetcode.com/problems/longest-substring-without-repeating-characters/"
---

# 3. 无重复字符的最长子串 / Longest Substring Without Repeating Characters

## 中文题目

给定一个字符串 `s` ，请你找出其中不含有重复字符的 **最长 子串** 的长度。

**示例 1:**

```
输入: s = "abcabcbb"
输出: 3 
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。注意 "bca" 和 "cab" 也是正确答案。
```

**示例 2:**

```
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。
```

**示例 3:**

```
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是 子串 的长度，"pwke" 是一个子序列，不是子串。
```

**提示：**

- `0 <= s.length <= 105`
- `s` 由英文字母、数字、符号和空格组成

## English Statement

Given a string `s`, find the length of the **longest** **substring** without duplicate characters.

**Example 1:**

```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3. Note that "bca" and "cab" are also correct answers.
```

**Example 2:**

```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
```

**Example 3:**

```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
```

**Constraints:**

- `0 <= s.length <= 105`
- `s` consists of English letters, digits, symbols and spaces.

## Hints

- There are less than 100 unique characters. We can check all substrings with length at most 100 for example. This is a good enough approximation.

## Similar Questions

- [至多包含两个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-two-distinct-characters/) (Medium)
- [至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers/) (Hard)
- [删除子数组的最大得分](https://leetcode.cn/problems/maximum-erasure-value/) (Medium)
- [等计数子串的数量](https://leetcode.cn/problems/number-of-equal-count-substrings/) (Medium)
- [必须拿起的最小连续卡牌数](https://leetcode.cn/problems/minimum-consecutive-cards-to-pick-up/) (Medium)
- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)
- [子字符串的最优划分](https://leetcode.cn/problems/optimal-partition-of-string/) (Medium)
- [统计完全子数组的数目](https://leetcode.cn/problems/count-complete-subarrays-in-an-array/) (Medium)
- [找出出现至少三次的最长特殊子字符串 II](https://leetcode.cn/problems/find-longest-special-substring-that-occurs-thrice-ii/) (Medium)
- [找出出现至少三次的最长特殊子字符串 I](https://leetcode.cn/problems/find-longest-special-substring-that-occurs-thrice-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        
    }
};
```
