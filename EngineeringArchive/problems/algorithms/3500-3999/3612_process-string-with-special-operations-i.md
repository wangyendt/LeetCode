---
id: "3612"
slug: "process-string-with-special-operations-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 71.03016189842538
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/process-string-with-special-operations-i/"
leetcode_com_url: "https://leetcode.com/problems/process-string-with-special-operations-i/"
---

# 3612. 用特殊操作处理字符串 I / Process String with Special Operations I

## 中文题目

给你一个字符串 `s`，它由小写英文字母和特殊字符：`*`、`#` 和 `%` 组成。

请根据以下规则从左到右处理 `s` 中的字符，构造一个新的字符串 `result`：

- 如果字符是 **小写** 英文字母，则将其添加到 `result` 中。
- 字符 `'*'` 会 **删除** `result` 中的最后一个字符（如果存在）。
- 字符 `'#'` 会 **复制** 当前的 `result` 并 **追加** 到其自身后面。
- 字符 `'%'` 会 **反转** 当前的 `result`。

在处理完 `s` 中的所有字符后，返回最终的字符串 `result`。

**示例 1：**

**输入：** s = "a#b%\*"

**输出：** "ba"

**解释：**

| `i` | `s[i]` | 操作 | 当前 `result` |
| --- | --- | --- | --- |
| 0 | `'a'` | 添加 `'a'` | `"a"` |
| 1 | `'#'` | 复制 `result` | `"aa"` |
| 2 | `'b'` | 添加 `'b'` | `"aab"` |
| 3 | `'%'` | 反转 `result` | `"baa"` |
| 4 | `'*'` | 删除最后一个字符 | `"ba"` |

因此，最终的 `result` 是 `"ba"`。

**示例 2：**

**输入：** s = "z\*#"

**输出：** ""

**解释：**

| `i` | `s[i]` | 操作 | 当前 `result` |
| --- | --- | --- | --- |
| 0 | `'z'` | 添加 `'z'` | `"z"` |
| 1 | `'*'` | 删除最后一个字符 | `""` |
| 2 | `'#'` | 复制字符串 | `""` |

因此，最终的 `result` 是 `""`。

**提示:**

- `1 <= s.length <= 20`
- `s` 只包含小写英文字母和特殊字符 `*`、`#` 和 `%`。

## English Statement

You are given a string `s` consisting of lowercase English letters and the special characters: `*`, `#`, and `%`.

Build a new string `result` by processing `s` according to the following rules from left to right:

- If the letter is a **lowercase** English letter append it to `result`.
- A `'*'` **removes** the last character from `result`, if it exists.
- A `'#'` **duplicates** the current `result` and **appends** it to itself.
- A `'%'` **reverses** the current `result`.

Return the final string `result` after processing all characters in `s`.

**Example 1:**

**Input:** s = "a#b%\*"

**Output:** "ba"

**Explanation:**

| `i` | `s[i]` | Operation | Current `result` |
| --- | --- | --- | --- |
| 0 | `'a'` | Append `'a'` | `"a"` |
| 1 | `'#'` | Duplicate `result` | `"aa"` |
| 2 | `'b'` | Append `'b'` | `"aab"` |
| 3 | `'%'` | Reverse `result` | `"baa"` |
| 4 | `'*'` | Remove the last character | `"ba"` |

Thus, the final `result` is `"ba"`.

**Example 2:**

**Input:** s = "z\*#"

**Output:** ""

**Explanation:**

| `i` | `s[i]` | Operation | Current `result` |
| --- | --- | --- | --- |
| 0 | `'z'` | Append `'z'` | `"z"` |
| 1 | `'*'` | Remove the last character | `""` |
| 2 | `'#'` | Duplicate the string | `""` |

Thus, the final `result` is `""`.

**Constraints:**

- `1 <= s.length <= 20`
- `s` consists of only lowercase English letters and special characters `*`, `#`, and `%`.

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def processStr(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string processStr(string s) {
        
    }
};
```
