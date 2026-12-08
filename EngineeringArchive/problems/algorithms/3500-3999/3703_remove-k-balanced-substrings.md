---
id: "3703"
slug: "remove-k-balanced-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 41.911946574325995
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-k-balanced-substrings/"
leetcode_com_url: "https://leetcode.com/problems/remove-k-balanced-substrings/"
---

# 3703. 移除K-平衡子字符串 / Remove K-Balanced Substrings

## 中文题目

给你一个只包含 `'('` 和 `')'` 的字符串 `s`，以及一个整数 `k`。

如果一个 **字符串** 恰好是 `k` 个 **连续** 的 `'('` 后面跟着 `k` 个 **连续** 的 `')'`，即 `'(' * k + ')' * k` ，那么称它是 **k-平衡** 的。

例如，如果 `k = 3`，k-平衡字符串是 `"((()))"`。

你必须 **重复地** 从 `s` 中移除所有 **不重叠 的 k-平衡子串**，然后将剩余部分连接起来。持续这个过程直到不存在 k-平衡 **子串** 为止。

返回所有可能的移除操作后的最终字符串。

**子串** 是字符串中 **连续** 的 **非空** 字符序列。

**示例 1:**

**输入:** s = "(())", k = 1

**输出:** ""

**解释:**

k-平衡子串是 `"()"`

| 步骤 | 当前 `s` | `k-平衡` | 结果 `s` |
| --- | --- | --- | --- |
| 1 | `(())` | `(())` | `()` |
| 2 | `()` | ~~**`()`**~~ | Empty |

因此，最终字符串是 `""`。

**示例 2:**

**输入:** s = "(()(", k = 1

**输出:** "(("

**解释:**

k-平衡子串是 `"()"`

| 步骤 | 当前 `s` | `k-平衡` | 结果 `s` |
| --- | --- | --- | --- |
| 1 | `(()(` | `(()(` | `((` |
| 2 | `((` | - | `((` |

因此，最终字符串是 `"(("`。

**示例 3:**

**输入:** s = "((()))()()()", k = 3

**输出:** "()()()"

**解释:**

k-平衡子串是 `"((()))"`

| 步骤 | 当前 `s` | `k-平衡` | 结果 `s` |
| --- | --- | --- | --- |
| 1 | `((()))()()()` | `((()))()()()` | `()()()` |
| 2 | `()()()` | - | `()()()` |

因此，最终字符串是 `"()()()"`。

**提示:**

- `2 <= s.length <= 105`
- `s` 仅由 `'('` 和 `')'` 组成。
- `1 <= k <= s.length / 2`

## English Statement

You are given a string `s` consisting of `'('` and `')'`, and an integer `k`.

A **string** is **k-balanced** if it is **exactly** `k` **consecutive** `'('` followed by `k` **consecutive** `')'`, i.e., `'(' * k + ')' * k`.

For example, if `k = 3`, k-balanced is `"((()))"`.

You must **repeatedly** remove all **non-overlapping k-balanced substrings** from `s`, and then join the remaining parts. Continue this process until no k-balanced **substring** exists.

Return the final string after all possible removals.

​​​​​​​**Example 1:**

**Input:** s = "(())", k = 1

**Output:** ""

**Explanation:**

k-balanced substring is `"()"`

| Step | Current `s` | `k-balanced` | Result `s` |
| --- | --- | --- | --- |
| 1 | `(())` | `(())` | `()` |
| 2 | `()` | ~~**`()`**~~ | Empty |

Thus, the final string is `""`.

**Example 2:**

**Input:** s = "(()(", k = 1

**Output:** "(("

**Explanation:**

k-balanced substring is `"()"`

| Step | Current `s` | `k-balanced` | Result `s` |
| --- | --- | --- | --- |
| 1 | `(()(` | `(()(` | `((` |
| 2 | `((` | - | `((` |

Thus, the final string is `"(("`.

**Example 3:**

**Input:** s = "((()))()()()", k = 3

**Output:** "()()()"

**Explanation:**

k-balanced substring is `"((()))"`

| Step | Current `s` | `k-balanced` | Result `s` |
| --- | --- | --- | --- |
| 1 | `((()))()()()` | `((()))()()()` | `()()()` |
| 2 | `()()()` | - | `()()()` |

Thus, the final string is `"()()()"`.

**Constraints:**

- `2 <= s.length <= 105`
- `s` consists only of `'('` and `')'`.
- `1 <= k <= s.length / 2`

## Hints

- Use a stack
- Try run-length encoding; operations only happen at boundaries of '(' and ')' runs
- When adjacent runs are '(' then ')', you can cancel in blocks of k

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeSubstring(string s, int k) {
        
    }
};
```
