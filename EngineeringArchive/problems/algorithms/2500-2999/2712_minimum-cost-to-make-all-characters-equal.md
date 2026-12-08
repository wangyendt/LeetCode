---
id: "2712"
slug: "minimum-cost-to-make-all-characters-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","dynamic-programming"]
ac_rate: 68.65230769230769
likes: 106
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-all-characters-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-all-characters-equal/"
---

# 2712. 使所有字符相等的最小成本 / Minimum Cost to Make All Characters Equal

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的二进制字符串 `s` ，你可以对其执行两种操作：

- 选中一个下标 `i` 并且反转从下标 `0` 到下标 `i`（包括下标 `0` 和下标 `i` ）的所有字符，成本为 `i + 1` 。
- 选中一个下标 `i` 并且反转从下标 `i` 到下标 `n - 1`（包括下标 `i` 和下标 `n - 1` ）的所有字符，成本为 `n - i` 。

返回使字符串内所有字符 **相等** 需要的 **最小成本** 。

**反转** 字符意味着：如果原来的值是 '0' ，则反转后值变为 '1' ，反之亦然。

**示例 1：**

```
输入：s = "0011"
输出：2
解释：执行第二种操作，选中下标 i = 2 ，可以得到 s = "0000" ，成本为 2 。可以证明 2 是使所有字符相等的最小成本。
```

**示例 2：**

```
输入：s = "010101"
输出：9
解释：执行第一种操作，选中下标 i = 2 ，可以得到 s = "101101" ，成本为 3 。
执行第一种操作，选中下标 i = 1 ，可以得到 s = "011101" ，成本为 2 。
执行第一种操作，选中下标 i = 0 ，可以得到 s = "111101" ，成本为 1 。
执行第二种操作，选中下标 i = 4 ，可以得到 s = "111110" ，成本为 2 。
执行第二种操作，选中下标 i = 5 ，可以得到 s = "111111" ，成本为 1 。
使所有字符相等的总成本等于 9 。可以证明 9 是使所有字符相等的最小成本。 
```

**提示：**

- `1 <= s.length == n <= 105`
- `s[i]` 为 `'0'` 或 `'1'`

## English Statement

You are given a **0-indexed** binary string `s` of length `n` on which you can apply two types of operations:

- Choose an index `i` and invert all characters from index `0` to index `i` (both inclusive), with a cost of `i + 1`
- Choose an index `i` and invert all characters from index `i` to index `n - 1` (both inclusive), with a cost of `n - i`

Return *the **minimum cost** to make all characters of the string **equal***.

**Invert** a character means if its value is '0' it becomes '1' and vice-versa.

**Example 1:**

```
Input: s = "0011"
Output: 2
Explanation: Apply the second operation with i = 2 to obtain s = "0000" for a cost of 2. It can be shown that 2 is the minimum cost to make all characters equal.
```

**Example 2:**

```
Input: s = "010101"
Output: 9
Explanation: Apply the first operation with i = 2 to obtain s = "101101" for a cost of 3.
Apply the first operation with i = 1 to obtain s = "011101" for a cost of 2. 
Apply the first operation with i = 0 to obtain s = "111101" for a cost of 1. 
Apply the second operation with i = 4 to obtain s = "111110" for a cost of 2.
Apply the second operation with i = 5 to obtain s = "111111" for a cost of 1. 
The total cost to make all characters equal is 9. It can be shown that 9 is the minimum cost to make all characters equal.
```

**Constraints:**

- `1 <= s.length == n <= 105`
- `s[i]` is either `'0'` or `'1'`

## Hints

- For every index i, calculate the number of operations required to make the prefix \[0, i - 1\] equal to the character at index i, denoted prefix\[i\].
- For every index i, calculate the number of operations required to make the suffix \[i + 1, n - 1\] equal to the character at index i, denoted suffix\[i\].
- The final string will contain at least one character that is left unchanged; Therefore, the answer is the minimum of prefix\[i\] + suffix\[i\] for every i in \[0, n - 1\].

## Similar Questions

- [将字符串翻转到单调递增](https://leetcode.cn/problems/flip-string-to-monotone-increasing/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumCost(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumCost(string s) {
        
    }
};
```
