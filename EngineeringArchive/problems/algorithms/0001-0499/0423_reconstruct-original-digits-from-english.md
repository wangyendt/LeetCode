---
id: "423"
slug: "reconstruct-original-digits-from-english"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","string"]
ac_rate: 60.631307821698904
likes: 229
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reconstruct-original-digits-from-english/"
leetcode_com_url: "https://leetcode.com/problems/reconstruct-original-digits-from-english/"
---

# 423. 从英文中重建数字 / Reconstruct Original Digits from English

## 中文题目

给你一个字符串 `s` ，其中包含字母顺序打乱的用英文单词表示的若干数字（`0-9`）。按 **升序** 返回原始的数字。

**示例 1：**

```
输入：s = "owoztneoer"
输出："012"
```

**示例 2：**

```
输入：s = "fviefuro"
输出："45"
```

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 为 `["e","g","f","i","h","o","n","s","r","u","t","w","v","x","z"]` 这些字符之一
- `s` 保证是一个符合题目要求的字符串

## English Statement

Given a string `s` containing an out-of-order English representation of digits `0-9`, return *the digits in **ascending** order*.

**Example 1:**

```
Input: s = "owoztneoer"
Output: "012"
```

**Example 2:**

```
Input: s = "fviefuro"
Output: "45"
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is one of the characters `["e","g","f","i","h","o","n","s","r","u","t","w","v","x","z"]`.
- `s` is **guaranteed** to be valid.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def originalDigits(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string originalDigits(string s) {
        
    }
};
```
