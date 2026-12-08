---
id: "1416"
slug: "restore-the-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 43.39904946312269
likes: 99
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/restore-the-array/"
leetcode_com_url: "https://leetcode.com/problems/restore-the-array/"
---

# 1416. 恢复数组 / Restore The Array

## 中文题目

某个程序本来应该输出一个整数数组。但是这个程序忘记输出空格了以致输出了一个数字字符串，我们所知道的信息只有：数组中所有整数都在 `[1, k]` 之间，且数组中的数字都没有前导 0 。

给你字符串 `s` 和整数 `k` 。可能会有多种不同的数组恢复结果。

按照上述程序，请你返回所有可能输出字符串 `s` 的数组方案数。

由于数组方案数可能会很大，请你返回它对 `10^9 + 7` **取余** 后的结果。

**示例 1：**

```
输入：s = "1000", k = 10000
输出：1
解释：唯一一种可能的数组方案是 [1000]
```

**示例 2：**

```
输入：s = "1000", k = 10
输出：0
解释：不存在任何数组方案满足所有整数都 >= 1 且 <= 10 同时输出结果为 s 。
```

**示例 3：**

```
输入：s = "1317", k = 2000
输出：8
解释：可行的数组方案为 [1317]，[131,7]，[13,17]，[1,317]，[13,1,7]，[1,31,7]，[1,3,17]，[1,3,1,7]
```

**示例 4：**

```
输入：s = "2020", k = 30
输出：1
解释：唯一可能的数组方案是 [20,20] 。 [2020] 不是可行的数组方案，原因是 2020 > 30 。 [2,020] 也不是可行的数组方案，因为 020 含有前导 0 。
```

**示例 5：**

```
输入：s = "1234567890", k = 90
输出：34
```

**提示：**

- `1 <= s.length <= 10^5`.
- `s` 只包含数字且不包含前导 0 。
- `1 <= k <= 10^9`.

## English Statement

A program was supposed to print an array of integers. The program forgot to print whitespaces and the array is printed as a string of digits `s` and all we know is that all integers in the array were in the range `[1, k]` and there are no leading zeros in the array.

Given the string `s` and the integer `k`, return *the number of the possible arrays that can be printed as* `s` *using the mentioned program*. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "1000", k = 10000
Output: 1
Explanation: The only possible array is [1000]
```

**Example 2:**

```
Input: s = "1000", k = 10
Output: 0
Explanation: There cannot be an array that was printed this way and has all integer >= 1 and <= 10.
```

**Example 3:**

```
Input: s = "1317", k = 2000
Output: 8
Explanation: Possible arrays are [1317],[131,7],[13,17],[1,317],[13,1,7],[1,31,7],[1,3,17],[1,3,1,7]
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only digits and does not contain leading zeros.
- `1 <= k <= 109`

## Hints

- Use dynamic programming. Build an array dp where dp\[i\] is the number of ways you can divide the string starting from index i to the end.
- Keep in mind that the answer is modulo 10^9 + 7 and take the mod for each operation.

## Similar Questions

- [划分数字的方案数](https://leetcode.cn/problems/number-of-ways-to-separate-numbers/) (Hard)
- [完美分割的方案数](https://leetcode.cn/problems/number-of-beautiful-partitions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfArrays(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfArrays(string s, int k) {
        
    }
};
```
