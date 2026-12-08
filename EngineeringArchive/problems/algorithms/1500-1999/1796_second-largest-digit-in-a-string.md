---
id: "1796"
slug: "second-largest-digit-in-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 55.09067769646834
likes: 74
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/second-largest-digit-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/second-largest-digit-in-a-string/"
---

# 1796. 字符串中第二大的数字 / Second Largest Digit in a String

## 中文题目

给你一个混合字符串 `s` ，请你返回 `s` 中 **第二大** 的数字，如果不存在第二大的数字，请你返回 `-1` 。

**混合字符串** 由小写英文字母和数字组成。

**示例 1：**

```
输入：s = "dfa12321afd"
输出：2
解释：出现在 s 中的数字包括 [1, 2, 3] 。第二大的数字是 2 。
```

**示例 2：**

```
输入：s = "abc1111"
输出：-1
解释：出现在 s 中的数字只包含 [1] 。没有第二大的数字。
```

**提示：**

- `1 <= s.length <= 500`
- `s` 只包含小写英文字母和（或）数字。

## English Statement

Given an alphanumeric string `s`, return *the **second largest** numerical digit that appears in* `s`*, or* `-1` *if it does not exist*.

An **alphanumeric** string is a string consisting of lowercase English letters and digits.

**Example 1:**

```
Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
```

**Example 2:**

```
Input: s = "abc1111"
Output: -1
Explanation: The digits that appear in s are [1]. There is no second largest digit. 
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and digits.

## Hints

- First of all, get the distinct characters since we are only interested in those
- Let's note that there might not be any digits.

## Similar Questions

- [移除指定数字得到的最大结果](https://leetcode.cn/problems/remove-digit-from-number-to-maximize-result/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def secondHighest(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int secondHighest(string s) {
        
    }
};
```
