---
id: "3335"
slug: "total-characters-in-string-after-transformations-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","string","dynamic-programming","counting"]
ac_rate: 47.54004873243818
likes: 53
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/total-characters-in-string-after-transformations-i/"
leetcode_com_url: "https://leetcode.com/problems/total-characters-in-string-after-transformations-i/"
---

# 3335. 字符串转换后的长度 I / Total Characters in String After Transformations I

## 中文题目

给你一个字符串 `s` 和一个整数 `t`，表示要执行的 **转换** 次数。每次 **转换** 需要根据以下规则替换字符串 `s` 中的每个字符：

- 如果字符是 `'z'`，则将其替换为字符串 `"ab"`。
- 否则，将其替换为字母表中的**下一个**字符。例如，`'a'` 替换为 `'b'`，`'b'` 替换为 `'c'`，依此类推。

返回 **恰好** 执行 `t` 次转换后得到的字符串的 **长度**。

由于答案可能非常大，返回其对 `109 + 7` 取余的结果。

**示例 1：**

**输入：** s = "abcyy", t = 2

**输出：** 7

**解释：**

- **第一次转换 (t = 1)**

  - `'a'` 变为 `'b'`
  - `'b'` 变为 `'c'`
  - `'c'` 变为 `'d'`
  - `'y'` 变为 `'z'`
  - `'y'` 变为 `'z'`
  - 第一次转换后的字符串为：`"bcdzz"`
- **第二次转换 (t = 2)**

  - `'b'` 变为 `'c'`
  - `'c'` 变为 `'d'`
  - `'d'` 变为 `'e'`
  - `'z'` 变为 `"ab"`
  - `'z'` 变为 `"ab"`
  - 第二次转换后的字符串为：`"cdeabab"`
- **最终字符串长度**：字符串为 `"cdeabab"`，长度为 7 个字符。

**示例 2：**

**输入：** s = "azbk", t = 1

**输出：** 5

**解释：**

- **第一次转换 (t = 1)**

  - `'a'` 变为 `'b'`
  - `'z'` 变为 `"ab"`
  - `'b'` 变为 `'c'`
  - `'k'` 变为 `'l'`
  - 第一次转换后的字符串为：`"babcl"`
- **最终字符串长度**：字符串为 `"babcl"`，长度为 5 个字符。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。
- `1 <= t <= 105`

## English Statement

You are given a string `s` and an integer `t`, representing the number of **transformations** to perform. In one **transformation**, every character in `s` is replaced according to the following rules:

- If the character is `'z'`, replace it with the string `"ab"`.
- Otherwise, replace it with the **next** character in the alphabet. For example, `'a'` is replaced with `'b'`, `'b'` is replaced with `'c'`, and so on.

Return the **length** of the resulting string after **exactly** `t` transformations.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** s = "abcyy", t = 2

**Output:** 7

**Explanation:**

- **First Transformation (t = 1)**:

  - `'a'` becomes `'b'`
  - `'b'` becomes `'c'`
  - `'c'` becomes `'d'`
  - `'y'` becomes `'z'`
  - `'y'` becomes `'z'`
  - String after the first transformation: `"bcdzz"`
- **Second Transformation (t = 2)**:

  - `'b'` becomes `'c'`
  - `'c'` becomes `'d'`
  - `'d'` becomes `'e'`
  - `'z'` becomes `"ab"`
  - `'z'` becomes `"ab"`
  - String after the second transformation: `"cdeabab"`
- **Final Length of the string**: The string is `"cdeabab"`, which has 7 characters.

**Example 2:**

**Input:** s = "azbk", t = 1

**Output:** 5

**Explanation:**

- **First Transformation (t = 1)**:

  - `'a'` becomes `'b'`
  - `'z'` becomes `"ab"`
  - `'b'` becomes `'c'`
  - `'k'` becomes `'l'`
  - String after the first transformation: `"babcl"`
- **Final Length of the string**: The string is `"babcl"`, which has 5 characters.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists only of lowercase English letters.
- `1 <= t <= 105`

## Hints

- Maintain the frequency of each character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lengthAfterTransformations(self, s: str, t: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lengthAfterTransformations(string s, int t) {
        
    }
};
```
