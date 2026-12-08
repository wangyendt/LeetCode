---
id: "917"
slug: "reverse-only-letters"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 59.37118925909959
likes: 228
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-only-letters/"
leetcode_com_url: "https://leetcode.com/problems/reverse-only-letters/"
---

# 917. 仅仅反转字母 / Reverse Only Letters

## 中文题目

给你一个字符串 `s` ，根据下述规则反转字符串：

- 所有非英文字母保留在原有位置。
- 所有英文字母（小写或大写）位置反转。

返回反转后的 `s` *。*

**示例 1：**

```
输入：s = "ab-cd"
输出："dc-ba"
```

**示例 2：**

```
输入：s = "a-bC-dEf-ghIj"
输出："j-Ih-gfE-dCba"
```

**示例 3：**

```
输入：s = "Test1ng-Leet=code-Q!"
输出："Qedo1ct-eeLg=ntse-T!"
```

**提示**

- `1 <= s.length <= 100`
- `s` 仅由 ASCII 值在范围 `[33, 122]` 的字符组成
- `s` 不含 `'\"'` 或 `'\\'`

## English Statement

Given a string `s`, reverse the string according to the following rules:

- All the characters that are not English letters remain in the same position.
- All the English letters (lowercase or uppercase) should be reversed.

Return `s` *after reversing it*.

**Example 1:**

```
Input: s = "ab-cd"
Output: "dc-ba"
```

**Example 2:**

```
Input: s = "a-bC-dEf-ghIj"
Output: "j-Ih-gfE-dCba"
```

**Example 3:**

```
Input: s = "Test1ng-Leet=code-Q!"
Output: "Qedo1ct-eeLg=ntse-T!"
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of characters with ASCII values in the range `[33, 122]`.
- `s` does not contain `'\"'` or `'\\'`.

## Hints

- This problem is exactly like reversing a normal string except that there are certain characters that we have to simply skip. That should be easy enough to do if you know how to reverse a string using the two-pointer approach.

## Similar Questions

- [故障键盘](https://leetcode.cn/problems/faulty-keyboard/) (Easy)
- [反转一个字符串里的字母后反转特殊字符](https://leetcode.cn/problems/reverse-letters-then-special-characters-in-a-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reverseOnlyLetters(string s) {
        
    }
};
```
