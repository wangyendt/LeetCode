---
id: "2405"
slug: "optimal-partition-of-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string"]
ac_rate: 75.5890233761434
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/optimal-partition-of-string/"
leetcode_com_url: "https://leetcode.com/problems/optimal-partition-of-string/"
---

# 2405. 子字符串的最优划分 / Optimal Partition of String

## 中文题目

给你一个字符串 `s` ，请你将该字符串划分成一个或多个 **子字符串** ，并满足每个子字符串中的字符都是 **唯一** 的。也就是说，在单个子字符串中，字母的出现次数都不超过 **一次** 。

满足题目要求的情况下，返回 **最少** 需要划分多少个子字符串*。*

注意，划分后，原字符串中的每个字符都应该恰好属于一个子字符串。

**示例 1：**

```
输入：s = "abacaba"
输出：4
解释：
两种可行的划分方法分别是 ("a","ba","cab","a") 和 ("ab","a","ca","ba") 。
可以证明最少需要划分 4 个子字符串。
```

**示例 2：**

```
输入：s = "ssssss"
输出：6
解释：
只存在一种可行的划分方法 ("s","s","s","s","s","s") 。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s`, partition the string into one or more **substrings** such that the characters in each substring are **unique**. That is, no letter appears in a single substring more than **once**.

Return *the **minimum** number of substrings in such a partition.*

Note that each character should belong to exactly one substring in a partition.

**Example 1:**

```
Input: s = "abacaba"
Output: 4
Explanation:
Two possible partitions are ("a","ba","cab","a") and ("ab","a","ca","ba").
It can be shown that 4 is the minimum number of substrings needed.
```

**Example 2:**

```
Input: s = "ssssss"
Output: 6
Explanation:
The only valid partition is ("s","s","s","s","s","s").
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only English lowercase letters.

## Hints

- Try to come up with a greedy approach.
- From left to right, extend every substring in the partition as much as possible.

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)
- [至少有 K 个重复字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/) (Medium)
- [划分字母区间](https://leetcode.cn/problems/partition-labels/) (Medium)
- [分割数组](https://leetcode.cn/problems/partition-array-into-disjoint-intervals/) (Medium)
- [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def partitionString(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int partitionString(string s) {
        
    }
};
```
