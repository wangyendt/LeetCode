---
id: "3561"
slug: "resulting-string-after-adjacent-removals"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 70.62048748710711
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/resulting-string-after-adjacent-removals/"
leetcode_com_url: "https://leetcode.com/problems/resulting-string-after-adjacent-removals/"
---

# 3561. 移除相邻字符 / Resulting String After Adjacent Removals

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

你 **必须** 在字符串 `s` 中至少存在两个 **连续** 字符时，反复执行以下操作：

- 移除字符串中 **最左边** 的一对按照字母表 **连续** 的相邻字符（无论是按顺序还是逆序，例如 `'a'` 和 `'b'`，或 `'b'` 和 `'a'`）。
- 将剩余字符向左移动以填补空隙。

当无法再执行任何操作时，返回最终的字符串。

**注意：**字母表是循环的，因此 `'a'` 和 `'z'` 也视为连续。

**示例 1：**

**输入:** s = "abc"

**输出:** "c"

**解释:**

- 从字符串中移除 `"ab"`，剩下 `"c"`。
- 无法进行进一步操作。因此，所有可能移除操作后的最终字符串为 `"c"`。

**示例 2：**

**输入:** s = "adcb"

**输出:** ""

**解释:**

- 从字符串中移除 `"dc"`，剩下 `"ab"`。
- 从字符串中移除 `"ab"`，剩下 `""`。
- 无法进行进一步操作。因此，所有可能移除操作后的最终字符串为 `""`。

**示例 3：**

**输入:** s = "zadb"

**输出:** "db"

**解释:**

- 从字符串中移除 `"za"`，剩下 `"db"`。
- 无法进行进一步操作。因此，所有可能移除操作后的最终字符串为 `"db"`。

**提示:**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

You **must** repeatedly perform the following operation while the string `s` has **at least** two **consecutive** characters:

- Remove the **leftmost** pair of **adjacent** characters in the string that are **consecutive** in the alphabet, in either order (e.g., `'a'` and `'b'`, or `'b'` and `'a'`).
- Shift the remaining characters to the left to fill the gap.

Return the resulting string after no more operations can be performed.

**Note:** Consider the alphabet as circular, thus `'a'` and `'z'` are consecutive.

**Example 1:**

**Input:** s = "abc"

**Output:** "c"

**Explanation:**

- Remove `"ab"` from the string, leaving `"c"` as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is `"c"`.

**Example 2:**

**Input:** s = "adcb"

**Output:** ""

**Explanation:**

- Remove `"dc"` from the string, leaving `"ab"` as the remaining string.
- Remove `"ab"` from the string, leaving `""` as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is `""`.

**Example 3:**

**Input:** s = "zadb"

**Output:** "db"

**Explanation:**

- Remove `"za"` from the string, leaving `"db"` as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is `"db"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of lowercase English letters.

## Hints

- Traverse the string from left to right and use a stack to perform the removals.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def resultingString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string resultingString(string s) {
        
    }
};
```
