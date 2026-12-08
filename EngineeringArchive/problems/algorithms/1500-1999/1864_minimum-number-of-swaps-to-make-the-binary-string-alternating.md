---
id: "1864"
slug: "minimum-number-of-swaps-to-make-the-binary-string-alternating"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 43.17097959502775
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-swaps-to-make-the-binary-string-alternating/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-binary-string-alternating/"
---

# 1864. 构成交替字符串需要的最小交换次数 / Minimum Number of Swaps to Make the Binary String Alternating

## 中文题目

给你一个二进制字符串 `s` ，现需要将其转化为一个 **交替字符串** 。请你计算并返回转化所需的 **最小** 字符交换次数，如果无法完成转化，返回 `-1` 。

**交替字符串** 是指：相邻字符之间不存在相等情况的字符串。例如，字符串 `"010"` 和 `"1010"` 属于交替字符串，但 `"0100"` 不是。

任意两个字符都可以进行交换，**不必相邻** 。

**示例 1：**

```
输入：s = "111000"
输出：1
解释：交换位置 1 和 4："111000" -> "101010" ，字符串变为交替字符串。
```

**示例 2：**

```
输入：s = "010"
输出：0
解释：字符串已经是交替字符串了，不需要交换。
```

**示例 3：**

```
输入：s = "1110"
输出：-1
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 的值为 `'0'` 或 `'1'`

## English Statement

Given a binary string `s`, return *the **minimum** number of character swaps to make it **alternating**, or* `-1` *if it is impossible.*

The string is called **alternating** if no two adjacent characters are equal. For example, the strings `"010"` and `"1010"` are alternating, while the string `"0100"` is not.

Any two characters may be swapped, even if they are **not adjacent**.

**Example 1:**

```
Input: s = "111000"
Output: 1
Explanation: Swap positions 1 and 4: "111000" -> "101010"
The string is now alternating.
```

**Example 2:**

```
Input: s = "010"
Output: 0
Explanation: The string is already alternating, no swaps are needed.
```

**Example 3:**

```
Input: s = "1110"
Output: -1
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Think about all valid strings of length n.
- Try to count the mismatched positions with each valid string of length n.

## Similar Questions

_No similar questions listed._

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
