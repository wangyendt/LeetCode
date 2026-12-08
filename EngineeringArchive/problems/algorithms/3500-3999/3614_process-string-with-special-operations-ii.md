---
id: "3614"
slug: "process-string-with-special-operations-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 50.03533568904594
likes: 31
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/process-string-with-special-operations-ii/"
leetcode_com_url: "https://leetcode.com/problems/process-string-with-special-operations-ii/"
---

# 3614. 用特殊操作处理字符串 II / Process String with Special Operations II

## 中文题目

给你一个字符串 `s`，由小写英文字母和特殊字符：`'*'`、`'#'` 和 `'%'` 组成。

同时给你一个整数 `k`。

请根据以下规则从左到右处理 `s` 中每个字符，构造一个新的字符串 `result`：

- 如果字符是 **小写** 英文字母，则将其添加到 `result` 中。
- 字符 `'*'` 会 **删除** `result` 中的最后一个字符（如果存在）。
- 字符 `'#'` 会 **复制** 当前的 `result` 并**追加**到其自身后面。
- 字符 `'%'` 会 **反转** 当前的 `result`。

返回最终字符串 `result` 中第 `k` 个字符（下标从 0 开始）。如果 `k` 超出 `result` 的下标索引范围，则返回 `'.'`。

**示例 1：**

**输入：** s = "a#b%\*", k = 1

**输出：** "a"

**解释：**

| `i` | `s[i]` | 操作 | 当前 `result` |
| --- | --- | --- | --- |
| 0 | `'a'` | 添加 `'a'` | `"a"` |
| 1 | `'#'` | 复制 `result` | `"aa"` |
| 2 | `'b'` | 添加 `'b'` | `"aab"` |
| 3 | `'%'` | 反转 `result` | `"baa"` |
| 4 | `'*'` | 删除最后一个字符 | `"ba"` |

最终的 `result` 是 `"ba"`。下标为 `k = 1` 的字符是 `'a'`。

**示例 2：**

**输入：** s = "cd%#\*#", k = 3

**输出：** "d"

**解释：**

| `i` | `s[i]` | 操作 | 当前 `result` |
| --- | --- | --- | --- |
| 0 | `'c'` | 添加 `'c'` | `"c"` |
| 1 | `'d'` | 添加 `'d'` | `"cd"` |
| 2 | `'%'` | 反转 `result` | `"dc"` |
| 3 | `'#'` | 复制 `result` | `"dcdc"` |
| 4 | `'*'` | 删除最后一个字符 | `"dcd"` |
| 5 | `'#'` | 复制 `result` | `"dcddcd"` |

最终的 `result` 是 `"dcddcd"`。下标为 `k = 3` 的字符是 `'d'`。

**示例 3：**

**输入：** s = "z\*#", k = 0

**输出：** "."

**解释：**

| `i` | `s[i]` | 操作 | 当前 `result` |
| --- | --- | --- | --- |
| 0 | `'z'` | 添加 `'z'` | `"z"` |
| 1 | `'*'` | 删除最后一个字符 | `""` |
| 2 | `'#'` | 复制字符串 | `""` |

最终的 `result` 是 `""`。由于下标 `k = 0` 越界，输出为 `'.'`。

**提示:**

- `1 <= s.length <= 105`
- `s` 只包含小写英文字母和特殊字符 `'*'`、`'#'` 和 `'%'`。
- `0 <= k <= 1015`
- 处理 `s` 后得到的 `result` 的长度不超过 `1015`。

## English Statement

You are given a string `s` consisting of lowercase English letters and the special characters: `'*'`, `'#'`, and `'%'`.

You are also given an integer `k`.

Build a new string `result` by processing `s` according to the following rules from left to right:

- If the letter is a **lowercase** English letter append it to `result`.
- A `'*'` **removes** the last character from `result`, if it exists.
- A `'#'` **duplicates** the current `result` and **appends** it to itself.
- A `'%'` **reverses** the current `result`.

Return the `kth` character of the final string `result`. If `k` is out of the bounds of `result`, return `'.'`.

**Example 1:**

**Input:** s = "a#b%\*", k = 1

**Output:** "a"

**Explanation:**

| `i` | `s[i]` | Operation | Current `result` |
| --- | --- | --- | --- |
| 0 | `'a'` | Append `'a'` | `"a"` |
| 1 | `'#'` | Duplicate `result` | `"aa"` |
| 2 | `'b'` | Append `'b'` | `"aab"` |
| 3 | `'%'` | Reverse `result` | `"baa"` |
| 4 | `'*'` | Remove the last character | `"ba"` |

The final `result` is `"ba"`. The character at index `k = 1` is `'a'`.

**Example 2:**

**Input:** s = "cd%#\*#", k = 3

**Output:** "d"

**Explanation:**

| `i` | `s[i]` | Operation | Current `result` |
| --- | --- | --- | --- |
| 0 | `'c'` | Append `'c'` | `"c"` |
| 1 | `'d'` | Append `'d'` | `"cd"` |
| 2 | `'%'` | Reverse `result` | `"dc"` |
| 3 | `'#'` | Duplicate `result` | `"dcdc"` |
| 4 | `'*'` | Remove the last character | `"dcd"` |
| 5 | `'#'` | Duplicate `result` | `"dcddcd"` |

The final `result` is `"dcddcd"`. The character at index `k = 3` is `'d'`.

**Example 3:**

**Input:** s = "z\*#", k = 0

**Output:** "."

**Explanation:**

| `i` | `s[i]` | Operation | Current `result` |
| --- | --- | --- | --- |
| 0 | `'z'` | Append `'z'` | `"z"` |
| 1 | `'*'` | Remove the last character | `""` |
| 2 | `'#'` | Duplicate the string | `""` |

The final `result` is `""`. Since index `k = 0` is out of bounds, the output is `'.'`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only lowercase English letters and special characters `'*'`, `'#'`, and `'%'`.
- `0 <= k <= 1015`
- The length of `result` after processing `s` will not exceed `1015`.

## Hints

- Track the length of the string after each operation on `s`.
- Walk backwards through `s`, undoing each # by using modulus on the tracked lengths, and undoing each % by mirroring across the midpoint, to pinpoint the `k`th character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def processStr(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    char processStr(string s, long long k) {
        
    }
};
```
