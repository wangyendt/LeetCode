---
id: "467"
slug: "unique-substrings-in-wraparound-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 53.21706738909583
likes: 469
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/unique-substrings-in-wraparound-string/"
leetcode_com_url: "https://leetcode.com/problems/unique-substrings-in-wraparound-string/"
---

# 467. 环绕字符串中唯一的子字符串 / Unique Substrings in Wraparound String

## 中文题目

定义字符串 `base` 为一个 `"abcdefghijklmnopqrstuvwxyz"` 无限环绕的字符串，所以 `base` 看起来是这样的：

- `"...zabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcd...."`.

给你一个字符串 `s` ，请你统计并返回 `s` 中有多少 **不同****非空子串** 也在 `base` 中出现。

**示例 1：**

```
输入：s = "a"
输出：1
解释：字符串 s 的子字符串 "a" 在 base 中出现。
```

**示例 2：**

```
输入：s = "cac"
输出：2
解释：字符串 s 有两个子字符串 ("a", "c") 在 base 中出现。
```

**示例 3：**

```
输入：s = "zab"
输出：6
解释：字符串 s 有六个子字符串 ("z", "a", "b", "za", "ab", and "zab") 在 base 中出现。
```

**提示：**

- `1 <= s.length <= 105`
- s 由小写英文字母组成

## English Statement

We define the string `base` to be the infinite wraparound string of `"abcdefghijklmnopqrstuvwxyz"`, so `base` will look like this:

- `"...zabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcd...."`.

Given a string `s`, return *the number of **unique non-empty substrings** of* `s` *are present in* `base`.

**Example 1:**

```
Input: s = "a"
Output: 1
Explanation: Only the substring "a" of s is in base.
```

**Example 2:**

```
Input: s = "cac"
Output: 2
Explanation: There are two substrings ("a", "c") of s in base.
```

**Example 3:**

```
Input: s = "zab"
Output: 6
Explanation: There are six substrings ("z", "a", "b", "za", "ab", and "zab") of s in base.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- One possible solution might be to consider allocating an array size of 26 for each character in the alphabet. (Credits to @r2ysxu)

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findSubstringInWraproundString(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findSubstringInWraproundString(string s) {
        
    }
};
```
