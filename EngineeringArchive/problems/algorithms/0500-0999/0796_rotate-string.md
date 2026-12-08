---
id: "796"
slug: "rotate-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","string-matching"]
ac_rate: 64.52704934275712
likes: 368
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/rotate-string/"
leetcode_com_url: "https://leetcode.com/problems/rotate-string/"
---

# 796. 旋转字符串 / Rotate String

## 中文题目

给定两个字符串, `s` 和 `goal`。如果在若干次旋转操作之后，`s` 能变成 `goal` ，那么返回 `true` 。

`s` 的 **旋转操作** 就是将 `s` 最左边的字符移动到最右边。

- 例如, 若 `s = 'abcde'`，在旋转一次之后结果就是`'bcdea'` 。

**示例 1：**

**输入：** s = "abcde", goal = "cdeab"

**输出：** true

**解释：**

将 `s` 向左旋转 2 个位置，即可将 `"ab"` 移动到字符串末尾，得到 `"cdeab"`，与 `goal` 相等。

**示例 2：**

**输入：** s = "abcde", goal = "abced"

**输出：** false

**解释：**

无论对 `s` 进行多少次旋转，都无法得到 `"abced"`。由于字符的相对顺序不同，因此 `goal` 不是 `s` 的旋转结果。

**提示:**

- `1 <= s.length, goal.length <= 100`
- `s` 和 `goal` 由小写英文字母组成

## English Statement

Given two strings `s` and `goal`, return `true` *if and only if* `s` *can become* `goal` *after some number of **shifts** on* `s`.

A **shift** on `s` consists of moving the leftmost character of `s` to the rightmost position.

- For example, if `s = "abcde"`, then it will be `"bcdea"` after one shift.

**Example 1:**

**Input:** s = "abcde", goal = "cdeab"

**Output:** true

**Explanation:**

Rotating `s` to the left by 2 positions moves `"ab"` to the end, resulting in `"cdeab"`, which is equal to `goal`.

**Example 2:**

**Input:** s = "abcde", goal = "abced"

**Output:** false

**Explanation:**

No sequence of rotations of `s` can produce `"abced"`. The characters appear in a different relative order, so `goal` is not a rotation of `s`.

**Constraints:**

- `1 <= s.length, goal.length <= 100`
- `s` and `goal` consist of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool rotateString(string s, string goal) {
        
    }
};
```
