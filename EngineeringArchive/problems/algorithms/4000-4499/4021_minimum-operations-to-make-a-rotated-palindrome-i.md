---
id: "4021"
slug: "minimum-operations-to-make-a-rotated-palindrome-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","enumeration"]
ac_rate: 69.71279373368147
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-a-rotated-palindrome-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-a-rotated-palindrome-i/"
---

# 4021. 得到旋转回文字符串的最少操作次数 I / Minimum Operations to Make a Rotated Palindrome I

## 中文题目

给你一个由小写英文字母组成的字符串 `s` 。

你可以按任意顺序执行以下操作任意次（包括零次）：

- **递增**：选择任意一个下标 `i` 并将 `s[i]` 替换为下一个小写英文字母。`'z'` 之后的字母是 `'a'` 。
- **左旋**：将字符串的第一个字符移动到末尾。

返回使 `s` 成为 **回文串** 所需的 **最少** 操作次数。

**回文串** 是正着读和反着读都一样的字符串。

**示例 1：**

**输入：** s = "abc"

**输出：** 2

**解释：**

一种最优方案：

- 左旋字符串：`"abc" -> "bca"` 。
- 递增 `'a'` 为 `'b'`：`"bca" -> "bcb"` 。
- `"bcb"` 是一个回文串。因此，答案是 2 。

**示例 2：**

**输入：** s = "yb"

**输出：** 3

**解释：**

- 将第一个字符递增三次：`"yb" -> "zb" -> "ab" -> "bb"` 。
- `"bb"` 是一个回文串。因此，答案是 3 。

**提示：**

- `2 <= s.length <= 2000`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

You can perform the following operations any number of times (including zero) and in any order:

- **Increment**: Choose any index `i` and replace `s[i]` with the next lowercase English letter. The letter after `'z'` is `'a'`.
- **Left rotate**: Move the first character of the string to the end.

Return the **minimum** number of operations required to make `s` a palindrome.

**Example 1:**

**Input:** s = "abc"

**Output:** 2

**Explanation:**

One optimal solution:

- Left rotate the string: `"abc" -> "bca"`.
- Increment `'a'` to `'b'`: `"bca" -> "bcb"`.
- `"bcb"` is a palindrome. Thus, the answer is 2.

**Example 2:**

**Input:** s = "yb"

**Output:** 3

**Explanation:**

- Increment the first character three times: `"yb" -> "zb" -> "ab" -> "bb"`.
- `"bb"` is a palindrome. Thus, the answer is 3.

**Constraints:**

- `2 <= s.length <= 2000`
- `s` consists only of lowercase English letters.

## Hints

- It is enough to consider performing `r` left rotations, where `0 <= r < s.length`. The increment operations can then be considered independently for each mirrored pair.
- For two letters `a` and `b`, the minimum number of increments needed to make them equal is `min(abs(a - b), 26 - abs(a - b))`.
- Try every rotation. For each one, sum this cost over all mirrored pairs and add the number of rotations. This gives an `O(n^2)` solution.

## Similar Questions

- [得到旋转回文字符串的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-make-a-rotated-palindrome-ii/) (Hard)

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
