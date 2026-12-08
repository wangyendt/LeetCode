---
id: "1781"
slug: "sum-of-beauty-of-all-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 66.76805895590672
likes: 96
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-beauty-of-all-substrings/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-beauty-of-all-substrings/"
---

# 1781. 所有子字符串美丽值之和 / Sum of Beauty of All Substrings

## 中文题目

一个字符串的 **美丽值** 定义为：出现频率最高字符与出现频率最低字符的出现次数之差。

- 比方说，`"abaacc"` 的美丽值为 `3 - 1 = 2` 。

给你一个字符串 `s` ，请你返回它所有子字符串的 **美丽值** 之和。

**示例 1：**

```
输入：s = "aabcb"
输出：5
解释：美丽值不为零的字符串包括 ["aab","aabc","aabcb","abcb","bcb"] ，每一个字符串的美丽值都为 1 。
```

**示例 2：**

```
输入：s = "aabcbaa"
输出：17
```

**提示：**

- `1 <= s.length <= 500`
- `s` 只包含小写英文字母。

## English Statement

The **beauty** of a string is the difference in frequencies between the most frequent and least frequent characters.

- For example, the beauty of `"abaacc"` is `3 - 1 = 2`.

Given a string `s`, return *the sum of **beauty** of all of its substrings.*

**Example 1:**

```
Input: s = "aabcb"
Output: 5
Explanation: The substrings with non-zero beauty are ["aab","aabc","aabcb","abcb","bcb"], each with beauty equal to 1.
```

**Example 2:**

```
Input: s = "aabcbaa"
Output: 17
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters.

## Hints

- Maintain a prefix sum for the frequencies of characters.
- You can iterate over all substring then iterate over the alphabet and find which character appears most and which appears least using the prefix sum array

## Similar Questions

- [求以相同字母开头和结尾的子串总数](https://leetcode.cn/problems/substrings-that-begin-and-end-with-the-same-letter/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def beautySum(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int beautySum(string s) {
        
    }
};
```
