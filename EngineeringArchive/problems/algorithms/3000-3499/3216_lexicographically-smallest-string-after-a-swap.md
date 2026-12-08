---
id: "3216"
slug: "lexicographically-smallest-string-after-a-swap"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 70.81486198535355
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-a-swap/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-a-swap/"
---

# 3216. 交换后字典序最小的字符串 / Lexicographically Smallest String After a Swap

## 中文题目

给你一个仅由数字组成的字符串 `s`，在最多交换一次 **相邻** 且具有相同 **奇偶性** 的数字后，返回可以得到的字典序最小的字符串。

如果两个数字都是奇数或都是偶数，则它们具有相同的奇偶性。例如，5 和 9、2 和 4 奇偶性相同，而 6 和 9 奇偶性不同。

**示例 1：**

**输入：** s = "45320"

**输出：** "43520"

**解释：**

`s[1] == '5'` 和 `s[2] == '3'` 都具有相同的奇偶性，交换它们可以得到字典序最小的字符串。

**示例 2：**

**输入：** s = "001"

**输出：** "001"

**解释：**

无需进行交换，因为 `s` 已经是字典序最小的。

**提示：**

- `2 <= s.length <= 100`
- `s` 仅由数字组成。

## English Statement

Given a string `s` containing only digits, return the lexicographically smallest string that can be obtained after swapping **adjacent** digits in `s` with the same **parity** at most **once**.

Digits have the same parity if both are odd or both are even. For example, 5 and 9, as well as 2 and 4, have the same parity, while 6 and 9 do not.

**Example 1:**

**Input:** s = "45320"

**Output:** "43520"

**Explanation:**

`s[1] == '5'` and `s[2] == '3'` both have the same parity, and swapping them results in the lexicographically smallest string.

**Example 2:**

**Input:** s = "001"

**Output:** "001"

**Explanation:**

There is no need to perform a swap because `s` is already the lexicographically smallest.

**Constraints:**

- `2 <= s.length <= 100`
- `s` consists only of digits.

## Hints

- Try all possible swaps satisfying the constraints and find the one that results in the lexicographically smallest string.

## Similar Questions

- [执行操作后字典序最小的字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-applying-operations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getSmallestString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string getSmallestString(string s) {
        
    }
};
```
