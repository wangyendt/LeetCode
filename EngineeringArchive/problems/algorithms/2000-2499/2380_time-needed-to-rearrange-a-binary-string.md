---
id: "2380"
slug: "time-needed-to-rearrange-a-binary-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","simulation"]
ac_rate: 57.32815380563603
likes: 31
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/time-needed-to-rearrange-a-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/time-needed-to-rearrange-a-binary-string/"
---

# 2380. 二进制字符串重新安排顺序需要的时间 / Time Needed to Rearrange a Binary String

## 中文题目

给你一个二进制字符串 `s` 。

在一秒之中，**所有** 子字符串 `"01"` **同时** 被替换成 `"10"` 。这个过程持续进行到没有 `"01"` 存在。

请你返回完成这个过程所需要的秒数。

**示例 1：**

```
输入：s = "0110101"
输出：4
解释：
一秒后，s 变成 "1011010" 。
再过 1 秒后，s 变成 "1101100" 。
第三秒过后，s 变成 "1110100" 。
第四秒后，s 变成 "1111000" 。
此时没有 "01" 存在，整个过程花费 4 秒。
所以我们返回 4 。
```

**示例 2：**

```
输入：s = "11100"
输出：0
解释：
s 中没有 "01" 存在，整个过程花费 0 秒。
所以我们返回 0 。
```

**提示：**

- `1 <= s.length <= 1000`
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。

**进阶：**

你能以 O(n) 的时间复杂度解决这个问题吗？

## English Statement

You are given a binary string `s`.

In one second, **all** occurrences of `"01"` are **simultaneously** replaced with `"10"`. This process **repeats** until no occurrences of `"01"` exist.

Return the number of seconds needed to complete this process.

**Example 1:**

```
Input: s = "0110101"
Output: 4
Explanation: 
After one second, s becomes "1011010".
After another second, s becomes "1101100".
After the third second, s becomes "1110100".
After the fourth second, s becomes "1111000".
No occurrence of "01" exists any longer, and the process needed 4 seconds to complete,
so we return 4.
```

**Example 2:**

```
Input: s = "11100"
Output: 0
Explanation:
No occurrence of "01" exists in s, and the processes needed 0 seconds to complete,
so we return 0.
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'0'` or `'1'`.

**Follow up:**

Can you solve this problem in O(n) time complexity?

## Hints

- Try replicating the steps from the problem statement.
- Perform the replacements simultaneously, and return the number of times the process repeats.

## Similar Questions

- [最少交换次数来组合所有的 1](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together/) (Medium)
- [最少交换次数来组合所有的 1 II](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def secondsToRemoveOccurrences(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int secondsToRemoveOccurrences(string s) {
        
    }
};
```
