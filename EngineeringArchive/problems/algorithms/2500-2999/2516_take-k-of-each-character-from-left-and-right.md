---
id: "2516"
slug: "take-k-of-each-character-from-left-and-right"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 51.13767613767614
likes: 136
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/take-k-of-each-character-from-left-and-right/"
leetcode_com_url: "https://leetcode.com/problems/take-k-of-each-character-from-left-and-right/"
---

# 2516. 每种字符至少取 K 个 / Take K of Each Character From Left and Right

## 中文题目

给你一个由字符 `'a'`、`'b'`、`'c'` 组成的字符串 `s` 和一个非负整数 `k` 。每分钟，你可以选择取走 `s` **最左侧** 还是 **最右侧** 的那个字符。

你必须取走每种字符 **至少** `k` 个，返回需要的 **最少** 分钟数；如果无法取到，则返回 `-1` 。

**示例 1：**

```
输入：s = "aabaaaacaabc", k = 2
输出：8
解释：
从 s 的左侧取三个字符，现在共取到两个字符 'a' 、一个字符 'b' 。
从 s 的右侧取五个字符，现在共取到四个字符 'a' 、两个字符 'b' 和两个字符 'c' 。
共需要 3 + 5 = 8 分钟。
可以证明需要的最少分钟数是 8 。
```

**示例 2：**

```
输入：s = "a", k = 1
输出：-1
解释：无法取到一个字符 'b' 或者 'c'，所以返回 -1 。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由字母 `'a'`、`'b'`、`'c'` 组成
- `0 <= k <= s.length`

## English Statement

You are given a string `s` consisting of the characters `'a'`, `'b'`, and `'c'` and a non-negative integer `k`. Each minute, you may take either the **leftmost** character of `s`, or the **rightmost** character of `s`.

Return *the **minimum** number of minutes needed for you to take **at least*** `k` *of each character, or return* `-1` *if it is not possible to take* `k` *of each character.*

**Example 1:**

```
Input: s = "aabaaaacaabc", k = 2
Output: 8
Explanation: 
Take three characters from the left of s. You now have two 'a' characters, and one 'b' character.
Take five characters from the right of s. You now have four 'a' characters, two 'b' characters, and two 'c' characters.
A total of 3 + 5 = 8 minutes is needed.
It can be proven that 8 is the minimum number of minutes needed.
```

**Example 2:**

```
Input: s = "a", k = 1
Output: -1
Explanation: It is not possible to take one 'b' or 'c' so return -1.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only the letters `'a'`, `'b'`, and `'c'`.
- `0 <= k <= s.length`

## Hints

- Start by counting the frequency of each character and checking if it is possible.
- If you take x characters from the left side, what is the minimum number of characters you need to take from the right side? Find this for all values of x in the range 0 ≤ x ≤ s.length.
- Use a two-pointers approach to avoid computing the same information multiple times.

## Similar Questions

- [合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array/) (Easy)
- [重排链表](https://leetcode.cn/problems/reorder-list/) (Medium)
- [拆炸弹](https://leetcode.cn/problems/defuse-the-bomb/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int takeCharacters(string s, int k) {
        
    }
};
```
