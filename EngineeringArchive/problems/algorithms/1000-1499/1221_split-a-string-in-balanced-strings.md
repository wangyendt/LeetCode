---
id: "1221"
slug: "split-a-string-in-balanced-strings"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","string","counting"]
ac_rate: 85.7113907775301
likes: 275
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/split-a-string-in-balanced-strings/"
leetcode_com_url: "https://leetcode.com/problems/split-a-string-in-balanced-strings/"
---

# 1221. 分割平衡字符串 / Split a String in Balanced Strings

## 中文题目

**平衡字符串** 中，`'L'` 和 `'R'` 字符的数量是相同的。

给你一个平衡字符串 `s`，请你将它分割成尽可能多的子字符串，并满足：

- 每个子字符串都是平衡字符串。

返回可以通过分割得到的平衡字符串的 **最大数量** **。**

**示例 1：**

```
输入：s = "RLRRLLRLRL"
输出：4
解释：s 可以分割为 "RL"、"RRLL"、"RL"、"RL" ，每个子字符串中都包含相同数量的 'L' 和 'R' 。
```

**示例 2：**

```
输入：s = "RLRRRLLRLL"
输出：2
解释：s 可以分割为 "RL"、"RRRLLRLL"，每个子字符串中都包含相同数量的 'L' 和 'R' 。
注意，s 无法分割为 "RL"、"RR"、"RL"、"LR"、"LL" 因为第 2 个和第 5 个子字符串不是平衡字符串。
```

**示例 3：**

```
输入：s = "LLLLRRRR"
输出：1
解释：s 只能保持原样 "LLLLRRRR" 。
```

**提示：**

- `2 <= s.length <= 1000`
- `s[i] = 'L' 或 'R'`
- `s` 是一个 **平衡** 字符串

## English Statement

**Balanced** strings are those that have an equal quantity of `'L'` and `'R'` characters.

Given a **balanced** string `s`, split it into some number of substrings such that:

- Each substring is balanced.

Return *the **maximum** number of balanced strings you can obtain.*

**Example 1:**

```
Input: s = "RLRRLLRLRL"
Output: 4
Explanation: s can be split into "RL", "RRLL", "RL", "RL", each substring contains same number of 'L' and 'R'.
```

**Example 2:**

```
Input: s = "RLRRRLLRLL"
Output: 2
Explanation: s can be split into "RL", "RRRLLRLL", each substring contains same number of 'L' and 'R'.
Note that s cannot be split into "RL", "RR", "RL", "LR", "LL", because the 2nd and 5th substrings are not balanced.
```

**Example 3:**

```
Input: s = "LLLLRRRR"
Output: 1
Explanation: s can be split into "LLLLRRRR".
```

**Constraints:**

- `2 <= s.length <= 1000`
- `s[i]` is either `'L'` or `'R'`.
- `s` is a **balanced** string.

## Hints

- Loop from left to right maintaining a balance variable when it gets an L increase it by one otherwise decrease it by one.
- Whenever the balance variable reaches zero then we increase the answer by one.

## Similar Questions

- [按分隔符拆分字符串](https://leetcode.cn/problems/split-strings-by-separator/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def balancedStringSplit(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int balancedStringSplit(string s) {
        
    }
};
```
