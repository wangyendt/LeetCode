---
id: "1717"
slug: "maximum-score-from-removing-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string"]
ac_rate: 61.5379766782225
likes: 75
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-from-removing-substrings/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-from-removing-substrings/"
---

# 1717. 删除子字符串的最大得分 / Maximum Score From Removing Substrings

## 中文题目

给你一个字符串 `s` 和两个整数 `x` 和 `y` 。你可以执行下面两种操作任意次。

- 删除子字符串 `"ab"` 并得到 `x` 分。

  - 比方说，从 `"cabxbae"` 删除 `ab` ，得到 `"cxbae"` 。
- 删除子字符串`"ba"` 并得到 `y` 分。

  - 比方说，从 `"cabxbae"` 删除 `ba` ，得到 `"cabxe"` 。

请返回对 `s` 字符串执行上面操作若干次能得到的最大得分。

**示例 1：**

```
输入：s = "cdbcbbaaabab", x = 4, y = 5
输出：19
解释：
- 删除 "cdbcbbaaabab" 中加粗的 "ba" ，得到 s = "cdbcbbaaab" ，加 5 分。
- 删除 "cdbcbbaaab" 中加粗的 "ab" ，得到 s = "cdbcbbaa" ，加 4 分。
- 删除 "cdbcbbaa" 中加粗的 "ba" ，得到 s = "cdbcba" ，加 5 分。
- 删除 "cdbcba" 中加粗的 "ba" ，得到 s = "cdbc" ，加 5 分。
总得分为 5 + 4 + 5 + 5 = 19 。
```

**示例 2：**

```
输入：s = "aabbaaxybbaabb", x = 5, y = 4
输出：20
```

**提示：**

- `1 <= s.length <= 105`
- `1 <= x, y <= 104`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s` and two integers `x` and `y`. You can perform two types of operations any number of times.

- Remove substring `"ab"` and gain `x` points.

  - For example, when removing `"ab"` from `"cabxbae"` it becomes `"cxbae"`.
- Remove substring `"ba"` and gain `y` points.

  - For example, when removing `"ba"` from `"cabxbae"` it becomes `"cabxe"`.

Return *the maximum points you can gain after applying the above operations on* `s`.

**Example 1:**

```
Input: s = "cdbcbbaaabab", x = 4, y = 5
Output: 19
Explanation:
- Remove the "ba" underlined in "cdbcbbaaabab". Now, s = "cdbcbbaaab" and 5 points are added to the score.
- Remove the "ab" underlined in "cdbcbbaaab". Now, s = "cdbcbbaa" and 4 points are added to the score.
- Remove the "ba" underlined in "cdbcbbaa". Now, s = "cdbcba" and 5 points are added to the score.
- Remove the "ba" underlined in "cdbcba". Now, s = "cdbc" and 5 points are added to the score.
Total score = 5 + 4 + 5 + 5 = 19.
```

**Example 2:**

```
Input: s = "aabbaaxybbaabb", x = 5, y = 4
Output: 20
```

**Constraints:**

- `1 <= s.length <= 105`
- `1 <= x, y <= 104`
- `s` consists of lowercase English letters.

## Hints

- Note that it is always more optimal to take one type of substring before another
- You can use a stack to handle erasures

## Similar Questions

- [统计追加字母可以获得的单词数](https://leetcode.cn/problems/count-words-obtained-after-adding-a-letter/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumGain(string s, int x, int y) {
        
    }
};
```
