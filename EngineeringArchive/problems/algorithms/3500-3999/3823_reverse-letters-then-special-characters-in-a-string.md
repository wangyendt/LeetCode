---
id: "3823"
slug: "reverse-letters-then-special-characters-in-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string","simulation"]
ac_rate: 80.86724990490681
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reverse-letters-then-special-characters-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/reverse-letters-then-special-characters-in-a-string/"
---

# 3823. 反转一个字符串里的字母后反转特殊字符 / Reverse Letters Then Special Characters in a String

## 中文题目

给你一个由小写英文字母和特殊字符组成的字符串 `s`。

你的任务是 **按顺序** 执行以下操作：

- **反转****小写字母**，并将它们放回原来字母所占据的位置。
- **反转****特殊字符**，并将它们放回原来特殊字符所占据的位置。

返回执行反转操作后的结果字符串。

**示例 1：**

**输入：** s = ")ebc#da@f("

**输出：** "(fad@cb#e)"

**解释：**

- 字符串中的字母为 `['e', 'b', 'c', 'd', 'a', 'f']`：

  - 反转它们得到 `['f', 'a', 'd', 'c', 'b', 'e']`
  - `s` 变为 `")fad#cb@e("`
- 字符串中的特殊字符为 `[')', '#', '@', '(']`：

  - 反转它们得到 `['(', '@', '#', ')']`
  - `s` 变为 `"(fad@cb#e)"`

**示例 2：**

**输入：** s = "z"

**输出：** "z"

**解释：**

字符串仅包含一个字母，反转它不会改变字符串。没有特殊字符。

**示例 3：**

**输入：** s = "!@#$%^&\*()"

**输出：** ")(\*&^%$#@!"

**解释：**

字符串不包含字母。字符串全部由特殊字符组成，因此反转特殊字符即反转整个字符串。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母和 `"!@#$%^&*()"` 中的特殊字符组成。

## English Statement

You are given a string `s` consisting of lowercase English letters and special characters.

Your task is to perform these **in order**:

- **Reverse** the **lowercase letters** and place them back into the positions originally occupied by letters.
- **Reverse** the **special characters** and place them back into the positions originally occupied by special characters.

Return the resulting string after performing the reversals.

**Example 1:**

**Input:** s = ")ebc#da@f("

**Output:** "(fad@cb#e)"

**Explanation:**

- The letters in the string are `['e', 'b', 'c', 'd', 'a', 'f']`:

  - Reversing them gives `['f', 'a', 'd', 'c', 'b', 'e']`
  - `s` becomes `")fad#cb@e("`
- ​​​​​​​The special characters in the string are `[')', '#', '@', '(']`:

  - Reversing them gives `['(', '@', '#', ')']`
  - `s` becomes `"(fad@cb#e)"`

**Example 2:**

**Input:** s = "z"

**Output:** "z"

**Explanation:**

The string contains only one letter, and reversing it does not change the string. There are no special characters.

**Example 3:**

**Input:** s = "!@#$%^&\*()"

**Output:** ")(\*&^%$#@!"

**Explanation:**

The string contains no letters. The string contains all special characters, so reversing the special characters reverses the whole string.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters and the special characters in `"!@#$%^&*()"`.

## Hints

- Use two pointers from ends, skipping non-letters.
- Use two pointers from ends, skipping letters.

## Similar Questions

- [仅仅反转字母](https://leetcode.cn/problems/reverse-only-letters/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def reverseByType(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reverseByType(string s) {
        
    }
};
```
