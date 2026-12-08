---
id: "1957"
slug: "delete-characters-to-make-fancy-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 69.82740655135176
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/delete-characters-to-make-fancy-string/"
leetcode_com_url: "https://leetcode.com/problems/delete-characters-to-make-fancy-string/"
---

# 1957. 删除字符使字符串变好 / Delete Characters to Make Fancy String

## 中文题目

一个字符串如果没有 **三个连续** 相同字符，那么它就是一个 **好字符串** 。

给你一个字符串 `s` ，请你从 `s` 删除 **最少** 的字符，使它变成一个 **好字符串** 。

请你返回删除后的字符串。题目数据保证答案总是 **唯一的** 。

**示例 1：**

```
输入：s = "leeetcode"
输出："leetcode"
解释：
从第一组 'e' 里面删除一个 'e' ，得到 "leetcode" 。
没有连续三个相同字符，所以返回 "leetcode" 。
```

**示例 2：**

```
输入：s = "aaabaaaa"
输出："aabaa"
解释：
从第一组 'a' 里面删除一个 'a' ，得到 "aabaaaa" 。
从第二组 'a' 里面删除两个 'a' ，得到 "aabaa" 。
没有连续三个相同字符，所以返回 "aabaa" 。
```

**示例 3：**

```
输入：s = "aab"
输出："aab"
解释：没有连续三个相同字符，所以返回 "aab" 。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含小写英文字母。

## English Statement

A **fancy string** is a string where no **three** **consecutive** characters are equal.

Given a string `s`, delete the **minimum** possible number of characters from `s` to make it **fancy**.

Return *the final string after the deletion*. It can be shown that the answer will always be **unique**.

**Example 1:**

```
Input: s = "leeetcode"
Output: "leetcode"
Explanation:
Remove an 'e' from the first group of 'e's to create "leetcode".
No three consecutive characters are equal, so return "leetcode".
```

**Example 2:**

```
Input: s = "aaabaaaa"
Output: "aabaa"
Explanation:
Remove an 'a' from the first group of 'a's to create "aabaaaa".
Remove two 'a's from the second group of 'a's to create "aabaa".
No three consecutive characters are equal, so return "aabaa".
```

**Example 3:**

```
Input: s = "aab"
Output: "aab"
Explanation: No three consecutive characters are equal, so return "aab".
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of lowercase English letters.

## Hints

- What's the optimal way to delete characters if three or more consecutive characters are equal?
- If three or more consecutive characters are equal, keep two of them and delete the rest.

## Similar Questions

- [从原字符串里进行删除操作的最多次数](https://leetcode.cn/problems/find-maximum-removals-from-source-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def makeFancyString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string makeFancyString(string s) {
        
    }
};
```
