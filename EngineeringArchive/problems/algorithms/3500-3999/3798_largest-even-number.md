---
id: "3798"
slug: "largest-even-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 74.12180419871129
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-even-number/"
leetcode_com_url: "https://leetcode.com/problems/largest-even-number/"
---

# 3798. 最大的偶数 / Largest Even Number

## 中文题目

给你一个仅由字符`'1'`和`'2'`组成的字符串`s`。

你可以删除字符串`s`中的任意数量的字符，但必须保持剩余字符的顺序不变。

返回可以表示 **偶数** 整数的 **最大结果字符串** 。如果不存在这样的字符串，则返回空字符串`""`。

**示例 1：**

**输入:** s = "1112"

**输出:** "1112"

**解释:**

该字符串已经表示了最大的偶数，因此不需要删除任何字符。

**示例 2：**

**输入:** s = "221"

**输出:** "22"

**解释:**

删除`'1'`后，可以得到最大的偶数，即 22。

**示例 3：**

**输入:** s = "1"

**输出:** ""

**解释:**

无法通过删除字符得到偶数。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由字符 `'1'` 和 `'2'` 组成。

## English Statement

You are given a string `s` consisting only of the characters `'1'` and `'2'`.

You may delete any number of characters from `s` without changing the order of the remaining characters.

Return the **largest possible resultant string** that represents an **even** integer. If there is no such string, return the empty string `""`.

**Example 1:**

**Input:** s = "1112"

**Output:** "1112"

**Explanation:**

The string already represents the largest possible even number, so no deletions are needed.

**Example 2:**

**Input:** s = "221"

**Output:** "22"

**Explanation:**

Deleting `'1'` results in the largest possible even number which is equal to 22.

**Example 3:**

**Input:** s = "1"

**Output:** ""

**Explanation:**

There is no way to get an even number.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of the characters `'1'` and `'2'`.

## Hints

- A number ending with `'1'` is odd.
- Find the last `'2'` in `s`. If none, return `""`. Otherwise return the prefix up to and including that `'2'`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestEven(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestEven(string s) {
        
    }
};
```
