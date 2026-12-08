---
id: "1446"
slug: "consecutive-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 60.617615467239524
likes: 157
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/consecutive-characters/"
leetcode_com_url: "https://leetcode.com/problems/consecutive-characters/"
---

# 1446. 连续字符 / Consecutive Characters

## 中文题目

给你一个字符串 `s` ，字符串的**「能量」**定义为：只包含一种字符的最长非空子字符串的长度。

请你返回字符串 `s` 的 **能量**。

**示例 1：**

```
输入：s = "leetcode"
输出：2
解释：子字符串 "ee" 长度为 2 ，只包含字符 'e' 。
```

**示例 2：**

```
输入：s = "abbcccddddeeeeedcba"
输出：5
解释：子字符串 "eeeee" 长度为 5 ，只包含字符 'e' 。
```

**提示：**

- `1 <= s.length <= 500`
- `s` 只包含小写英文字母。

## English Statement

The **power** of the string is the maximum length of a non-empty substring that contains only one unique character.

Given a string `s`, return *the **power** of* `s`.

**Example 1:**

```
Input: s = "leetcode"
Output: 2
Explanation: The substring "ee" is of length 2 with the character 'e' only.
```

**Example 2:**

```
Input: s = "abbcccddddeeeeedcba"
Output: 5
Explanation: The substring "eeeee" is of length 5 with the character 'e' only.
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters.

## Hints

- Keep an array power where power\[i\] is the maximum power of the i-th character.
- The answer is max(power\[i\]).

## Similar Questions

- [最大连续 1 的个数](https://leetcode.cn/problems/max-consecutive-ones/) (Easy)
- [最长连续递增序列](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/) (Easy)
- [检查数组是否连贯](https://leetcode.cn/problems/check-if-an-array-is-consecutive/) (Easy)
- [统计同质子字符串的数目](https://leetcode.cn/problems/count-number-of-homogenous-substrings/) (Medium)
- [由单个字符重复的最长子字符串](https://leetcode.cn/problems/longest-substring-of-one-repeating-character/) (Hard)
- [候诊室中的最少椅子数](https://leetcode.cn/problems/minimum-number-of-chairs-in-a-waiting-room/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxPower(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPower(string s) {
        
    }
};
```
