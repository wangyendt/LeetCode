---
id: "3174"
slug: "clear-digits"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 81.2223823246878
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/clear-digits/"
leetcode_com_url: "https://leetcode.com/problems/clear-digits/"
---

# 3174. 清除数字 / Clear Digits

## 中文题目

给你一个字符串 `s` 。

你的任务是重复以下操作删除 **所有** 数字字符：

- 删除 **第一个数字字符** 以及它左边 **最近** 的 **非数字** 字符。

请你返回删除所有数字字符以后剩下的字符串。

**注意**，该操作不能对左侧没有任何非数字字符的数字执行。

**示例 1：**

**输入：**s = "abc"

**输出：**"abc"

**解释：**

字符串中没有数字。

**示例 2：**

**输入：**s = "cb34"

**输出：**""

**解释：**

一开始，我们对 `s[2]` 执行操作，`s` 变为 `"c4"` 。

然后对 `s[1]` 执行操作，`s` 变为 `""` 。

**提示：**

- `1 <= s.length <= 100`
- `s` 只包含小写英文字母和数字字符。
- 输入保证所有数字都可以按以上操作被删除。

## English Statement

You are given a string `s`.

Your task is to remove **all** digits by doing this operation repeatedly:

- Delete the *first* digit and the **closest** **non-digit** character to its *left*.

Return the resulting string after removing all digits.

**Note** that the operation *cannot* be performed on a digit that does not have any non-digit character to its left.

**Example 1:**

**Input:** s = "abc"

**Output:** "abc"

**Explanation:**

There is no digit in the string.

**Example 2:**

**Input:** s = "cb34"

**Output:** ""

**Explanation:**

First, we apply the operation on `s[2]`, and `s` becomes `"c4"`.

Then we apply the operation on `s[1]`, and `s` becomes `""`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters and digits.
- The input is generated such that it is possible to delete all digits.

## Hints

- Process string `s` from left to right, if `s[i]` is a digit, mark the nearest unmarked non-digit index to its left.
- Delete all digits and all marked characters.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def clearDigits(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string clearDigits(string s) {
        
    }
};
```
