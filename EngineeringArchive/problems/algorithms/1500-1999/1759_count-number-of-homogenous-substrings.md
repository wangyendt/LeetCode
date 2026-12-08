---
id: "1759"
slug: "count-number-of-homogenous-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 52.17582263136628
likes: 89
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-homogenous-substrings/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-homogenous-substrings/"
---

# 1759. 统计同质子字符串的数目 / Count Number of Homogenous Substrings

## 中文题目

给你一个字符串 `s` ，返回 `s` 中 **同质子字符串** 的数目。由于答案可能很大，只需返回对 `109 + 7` **取余** 后的结果。

**同质字符串** 的定义为：如果一个字符串中的所有字符都相同，那么该字符串就是同质字符串。

**子字符串** 是字符串中的一个连续字符序列。

**示例 1：**

```
输入：s = "abbcccaa"
输出：13
解释：同质子字符串如下所列：
"a"   出现 3 次。
"aa"  出现 1 次。
"b"   出现 2 次。
"bb"  出现 1 次。
"c"   出现 3 次。
"cc"  出现 2 次。
"ccc" 出现 1 次。
3 + 1 + 2 + 1 + 3 + 2 + 1 = 13
```

**示例 2：**

```
输入：s = "xy"
输出：2
解释：同质子字符串是 "x" 和 "y" 。
```

**示例 3：**

```
输入：s = "zzzzz"
输出：15
```

**提示：**

- `1 <= s.length <= 105`
- `s` 由小写字符串组成。

## English Statement

Given a string `s`, return *the number of **homogenous** substrings of* `s`*.* Since the answer may be too large, return it **modulo** `109 + 7`.

A string is **homogenous** if all the characters of the string are the same.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "abbcccaa"
Output: 13
Explanation: The homogenous substrings are listed as below:
"a"   appears 3 times.
"aa"  appears 1 time.
"b"   appears 2 times.
"bb"  appears 1 time.
"c"   appears 3 times.
"cc"  appears 2 times.
"ccc" appears 1 time.
3 + 1 + 2 + 1 + 3 + 2 + 1 = 13.
```

**Example 2:**

```
Input: s = "xy"
Output: 2
Explanation: The homogenous substrings are "x" and "y".
```

**Example 3:**

```
Input: s = "zzzzz"
Output: 15
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase letters.

## Hints

- A string of only 'a's of length k contains k + 1 choose 2 homogenous substrings.
- Split the string into substrings where each substring contains only one letter, and apply the formula on each substring's length.

## Similar Questions

- [连续字符](https://leetcode.cn/problems/consecutive-characters/) (Easy)
- [仅含 1 的子串数](https://leetcode.cn/problems/number-of-substrings-with-only-1s/) (Medium)
- [子数组范围和](https://leetcode.cn/problems/sum-of-subarray-ranges/) (Medium)
- [统计好子数组的数目](https://leetcode.cn/problems/count-the-number-of-good-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countHomogenous(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countHomogenous(string s) {
        
    }
};
```
