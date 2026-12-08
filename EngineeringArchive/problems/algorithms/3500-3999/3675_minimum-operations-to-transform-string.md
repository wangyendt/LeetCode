---
id: "3675"
slug: "minimum-operations-to-transform-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 64.27464352138871
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-transform-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-transform-string/"
---

# 3675. 转换字符串的最小操作次数 / Minimum Operations to Transform String

## 中文题目

给你一个仅由小写英文字母组成的字符串 `s`。

你可以执行以下操作任意次（包括零次）：

- 选择字符串中出现的一个字符 `c`，并将 **每个** 出现的 `c` 替换为英文字母表中 **下一个** 小写字母。

返回将 `s` 转换为仅由 `'a'` 组成的字符串所需的最小操作次数。

**注意：**字母表是循环的，因此 `'z'` 的下一个字母是 `'a'`。

**示例 1：**

**输入：** s = "yz"

**输出：** 2

**解释：**

- 将 `'y'` 变为 `'z'`，得到 `"zz"`。
- 将 `'z'` 变为 `'a'`，得到 `"aa"`。
- 因此，答案是 2。

**示例 2：**

**输入：** s = "a"

**输出：** 0

**解释：**

- 字符串 `"a"` 已经由 `'a'` 组成。因此，答案是 0。

**提示：**

- `1 <= s.length <= 5 * 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting only of lowercase English letters.

You can perform the following operation any number of times (including zero):

- Choose any character `c` in the string and replace **every** occurrence of `c` with the **next** lowercase letter in the English alphabet.

Return the **minimum** number of operations required to transform `s` into a string consisting of **only** `'a'` characters.

**Note:** Consider the alphabet as circular, thus `'a'` comes after `'z'`.

**Example 1:**

**Input:** s = "yz"

**Output:** 2

**Explanation:**

- Change `'y'` to `'z'` to get `"zz"`.
- Change `'z'` to `'a'` to get `"aa"`.
- Thus, the answer is 2.

**Example 2:**

**Input:** s = "a"

**Output:** 0

**Explanation:**

- The string `"a"` only consists of `'a'`​​​​​​​ characters. Thus, the answer is 0.

**Constraints:**

- `1 <= s.length <= 5 * 105`
- `s` consists only of lowercase English letters.

## Hints

- Each operation shifts every occurrence of a chosen character forward by one in the alphabet (with wrap-around).
- For any character `c`, the number of moves required to turn it into `'a'` is `(26 - (ord(c) - ord('a'))) % 26`.
- You can plan operations so characters that need more shifts are advanced first and cause merges that don't increase the total number of moves; therefore the minimum number of moves equals the maximum, over characters appearing in `s`, of `(26 - (ord(c) - ord('a'))) % 26`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(string s) {
        
    }
};
```
