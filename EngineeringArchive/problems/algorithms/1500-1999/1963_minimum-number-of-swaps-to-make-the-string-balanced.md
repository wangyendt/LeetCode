---
id: "1963"
slug: "minimum-number-of-swaps-to-make-the-string-balanced"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","two-pointers","string","bracket-sequences"]
ac_rate: 75.22073694075864
likes: 113
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-swaps-to-make-the-string-balanced/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/"
---

# 1963. 使字符串平衡的最小交换次数 / Minimum Number of Swaps to Make the String Balanced

## 中文题目

给你一个字符串 `s` ，**下标从 0 开始** ，且长度为偶数 `n` 。字符串 **恰好** 由 `n / 2` 个开括号 `'['` 和 `n / 2` 个闭括号 `']'` 组成。

只有能满足下述所有条件的字符串才能称为 **平衡字符串** ：

- 字符串是一个空字符串，或者
- 字符串可以记作 `AB` ，其中 `A` 和 `B` 都是 **平衡字符串** ，或者
- 字符串可以写成 `[C]` ，其中 `C` 是一个 **平衡字符串** 。

你可以交换 **任意** 两个下标所对应的括号 **任意** 次数。

返回使 `s` 变成 **平衡字符串** 所需要的 **最小** 交换次数。

**示例 1：**

```
输入：s = "][]["
输出：1
解释：交换下标 0 和下标 3 对应的括号，可以使字符串变成平衡字符串。
最终字符串变成 "[[]]" 。
```

**示例 2：**

```
输入：s = "]]][[["
输出：2
解释：执行下述操作可以使字符串变成平衡字符串：
- 交换下标 0 和下标 4 对应的括号，s = "[]][][" 。
- 交换下标 1 和下标 5 对应的括号，s = "[[][]]" 。
最终字符串变成 "[[][]]" 。
```

**示例 3：**

```
输入：s = "[]"
输出：0
解释：这个字符串已经是平衡字符串。
```

**提示：**

- `n == s.length`
- `2 <= n <= 106`
- `n` 为偶数
- `s[i]` 为`'['` 或 `']'`
- 开括号 `'['` 的数目为 `n / 2` ，闭括号 `']'` 的数目也是 `n / 2`

## English Statement

You are given a **0-indexed** string `s` of **even** length `n`. The string consists of **exactly** `n / 2` opening brackets `'['` and `n / 2` closing brackets `']'`.

A string is called **balanced** if and only if:

- It is the empty string, or
- It can be written as `AB`, where both `A` and `B` are **balanced** strings, or
- It can be written as `[C]`, where `C` is a **balanced** string.

You may swap the brackets at **any** two indices **any** number of times.

Return *the **minimum** number of swaps to make* `s` ***balanced***.

**Example 1:**

```
Input: s = "][]["
Output: 1
Explanation: You can make the string balanced by swapping index 0 with index 3.
The resulting string is "[[]]".
```

**Example 2:**

```
Input: s = "]]][[["
Output: 2
Explanation: You can do the following to make the string balanced:
- Swap index 0 with index 4. s = "[]][][".
- Swap index 1 with index 5. s = "[[][]]".
The resulting string is "[[][]]".
```

**Example 3:**

```
Input: s = "[]"
Output: 0
Explanation: The string is already balanced.
```

**Constraints:**

- `n == s.length`
- `2 <= n <= 106`
- `n` is even.
- `s[i]` is either ` '['  `or `']'`.
- The number of opening brackets `'['` equals `n / 2`, and the number of closing brackets `']'` equals `n / 2`.

## Hints

- Iterate over the string and keep track of the number of opening and closing brackets on each step.
- If the number of closing brackets is ever larger, you need to make a swap.
- Swap it with the opening bracket closest to the end of s.

## Similar Questions

- [删除无效的括号](https://leetcode.cn/problems/remove-invalid-parentheses/) (Hard)
- [使括号有效的最少添加](https://leetcode.cn/problems/minimum-add-to-make-parentheses-valid/) (Medium)
- [移除无效的括号](https://leetcode.cn/problems/minimum-remove-to-make-valid-parentheses/) (Medium)
- [平衡括号字符串的最少插入次数](https://leetcode.cn/problems/minimum-insertions-to-balance-a-parentheses-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minSwaps(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSwaps(string s) {
        
    }
};
```
