---
id: "1830"
slug: "minimum-number-of-operations-to-make-string-sorted"
difficulty: "Hard"
category: "Algorithms"
tags: ["hash-table","math","string","combinatorics","counting","fermats-little-theorem"]
ac_rate: 54.29843054579527
likes: 39
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-make-string-sorted/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-make-string-sorted/"
---

# 1830. 使字符串有序的最少操作次数 / Minimum Number of Operations to Make String Sorted

## 中文题目

给你一个字符串 `s` （**下标从 0 开始**）。你需要对 `s` 执行以下操作直到它变为一个有序字符串：

1. 找到 **最大下标** `i` ，使得 `1 <= i < s.length` 且 `s[i] < s[i - 1]` 。
2. 找到 **最大下标** `j` ，使得 `i <= j < s.length` 且对于所有在闭区间 `[i, j]` 之间的 `k` 都有 `s[k] < s[i - 1]` 。
3. 交换下标为 `i - 1`​​​​ 和 `j`​​​​ 处的两个字符。
4. 将下标 `i` 开始的字符串后缀反转。

请你返回将字符串变成有序的最少操作次数。由于答案可能会很大，请返回它对 `109 + 7` **取余** 的结果。

**示例 1：**

```
输入：s = "cba"
输出：5
解释：模拟过程如下所示：
操作 1：i=2，j=2。交换 s[1] 和 s[2] 得到 s="cab" ，然后反转下标从 2 开始的后缀字符串，得到 s="cab" 。
操作 2：i=1，j=2。交换 s[0] 和 s[2] 得到 s="bac" ，然后反转下标从 1 开始的后缀字符串，得到 s="bca" 。
操作 3：i=2，j=2。交换 s[1] 和 s[2] 得到 s="bac" ，然后反转下标从 2 开始的后缀字符串，得到 s="bac" 。
操作 4：i=1，j=1。交换 s[0] 和 s[1] 得到 s="abc" ，然后反转下标从 1 开始的后缀字符串，得到 s="acb" 。
操作 5：i=2，j=2。交换 s[1] 和 s[2] 得到 s="abc" ，然后反转下标从 2 开始的后缀字符串，得到 s="abc" 。
```

**示例 2：**

```
输入：s = "aabaa"
输出：2
解释：模拟过程如下所示：
操作 1：i=3，j=4。交换 s[2] 和 s[4] 得到 s="aaaab" ，然后反转下标从 3 开始的后缀字符串，得到 s="aaaba" 。
操作 2：i=4，j=4。交换 s[3] 和 s[4] 得到 s="aaaab" ，然后反转下标从 4 开始的后缀字符串，得到 s="aaaab" 。
```

**示例 3：**

```
输入：s = "cdbea"
输出：63
```

**示例 4：**

```
输入：s = "leetcodeleetcodeleetcode"
输出：982157772
```

**提示：**

- `1 <= s.length <= 3000`
- `s`​ 只包含小写英文字母。

## English Statement

You are given a string `s` (**0-indexed**)​​​​​​. You are asked to perform the following operation on `s`​​​​​​ until you get a sorted string:

1. Find **the largest index** `i` such that `1 <= i < s.length` and `s[i] < s[i - 1]`.
2. Find **the largest index** `j` such that `i <= j < s.length` and `s[k] < s[i - 1]` for all the possible values of `k` in the range `[i, j]` inclusive.
3. Swap the two characters at indices `i - 1`​​​​ and `j`​​​​​.
4. Reverse the suffix starting at index `i`​​​​​​.

Return *the number of operations needed to make the string sorted.* Since the answer can be too large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "cba"
Output: 5
Explanation: The simulation goes as follows:
Operation 1: i=2, j=2. Swap s[1] and s[2] to get s="cab", then reverse the suffix starting at 2. Now, s="cab".
Operation 2: i=1, j=2. Swap s[0] and s[2] to get s="bac", then reverse the suffix starting at 1. Now, s="bca".
Operation 3: i=2, j=2. Swap s[1] and s[2] to get s="bac", then reverse the suffix starting at 2. Now, s="bac".
Operation 4: i=1, j=1. Swap s[0] and s[1] to get s="abc", then reverse the suffix starting at 1. Now, s="acb".
Operation 5: i=2, j=2. Swap s[1] and s[2] to get s="abc", then reverse the suffix starting at 2. Now, s="abc".
```

**Example 2:**

```
Input: s = "aabaa"
Output: 2
Explanation: The simulation goes as follows:
Operation 1: i=3, j=4. Swap s[2] and s[4] to get s="aaaab", then reverse the substring starting at 3. Now, s="aaaba".
Operation 2: i=4, j=4. Swap s[3] and s[4] to get s="aaaab", then reverse the substring starting at 4. Now, s="aaaab".
```

**Constraints:**

- `1 <= s.length <= 3000`
- `s`​​​​​​ consists only of lowercase English letters.

## Hints

- Note that the operations given describe getting the previous permutation of s
- To solve this problem you need to solve every suffix separately

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def makeStringSorted(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int makeStringSorted(string s) {
        
    }
};
```
