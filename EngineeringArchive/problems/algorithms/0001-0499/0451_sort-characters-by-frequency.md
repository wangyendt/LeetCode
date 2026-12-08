---
id: "451"
slug: "sort-characters-by-frequency"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","bucket-sort","counting","sorting","heap-priority-queue"]
ac_rate: 72.4853820671869
likes: 578
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-characters-by-frequency/"
leetcode_com_url: "https://leetcode.com/problems/sort-characters-by-frequency/"
---

# 451. 根据字符出现频率排序 / Sort Characters By Frequency

## 中文题目

给定一个字符串 `s` ，根据字符出现的 **频率** 对其进行 **降序排序** 。一个字符出现的 **频率** 是它出现在字符串中的次数。

返回 *已排序的字符串* 。如果有多个答案，返回其中任何一个。

**示例 1:**

```
输入: s = "tree"
输出: "eert"
解释: 'e'出现两次，'r'和't'都只出现一次。
因此'e'必须出现在'r'和't'之前。此外，"eetr"也是一个有效的答案。
```

**示例 2:**

```
输入: s = "cccaaa"
输出: "cccaaa"
解释: 'c'和'a'都出现三次。此外，"aaaccc"也是有效的答案。
注意"cacaca"是不正确的，因为相同的字母必须放在一起。
```

**示例 3:**

```
输入: s = "Aabb"
输出: "bbAa"
解释: 此外，"bbaA"也是一个有效的答案，但"Aabb"是不正确的。
注意'A'和'a'被认为是两种不同的字符。
```

**提示:**

- `1 <= s.length <= 5 * 105`
- `s` 由大小写英文字母和数字组成

## English Statement

Given a string `s`, sort it in **decreasing order** based on the **frequency** of the characters. The **frequency** of a character is the number of times it appears in the string.

Return *the sorted string*. If there are multiple answers, return *any of them*.

**Example 1:**

```
Input: s = "tree"
Output: "eert"
Explanation: 'e' appears twice while 'r' and 't' both appear once.
So 'e' must appear before both 'r' and 't'. Therefore "eetr" is also a valid answer.
```

**Example 2:**

```
Input: s = "cccaaa"
Output: "aaaccc"
Explanation: Both 'c' and 'a' appear three times, so both "cccaaa" and "aaaccc" are valid answers.
Note that "cacaca" is incorrect, as the same characters must be together.
```

**Example 3:**

```
Input: s = "Aabb"
Output: "bbAa"
Explanation: "bbaA" is also a valid answer, but "Aabb" is incorrect.
Note that 'A' and 'a' are treated as two different characters.
```

**Constraints:**

- `1 <= s.length <= 5 * 105`
- `s` consists of uppercase and lowercase English letters and digits.

## Hints

_No hints available._

## Similar Questions

- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)
- [字符串中的第一个唯一字符](https://leetcode.cn/problems/first-unique-character-in-a-string/) (Easy)
- [按照频率将数组升序排序](https://leetcode.cn/problems/sort-array-by-increasing-frequency/) (Easy)
- [字母在字符串中的百分比](https://leetcode.cn/problems/percentage-of-letter-in-string/) (Easy)
- [数组能形成多少数对](https://leetcode.cn/problems/maximum-number-of-pairs-in-array/) (Easy)
- [边积分最高的节点](https://leetcode.cn/problems/node-with-highest-edge-score/) (Medium)
- [出现最频繁的偶数元素](https://leetcode.cn/problems/most-frequent-even-element/) (Easy)
- [统计相似字符串对的数目](https://leetcode.cn/problems/count-pairs-of-similar-strings/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def frequencySort(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string frequencySort(string s) {
        
    }
};
```
