---
id: "3106"
slug: "lexicographically-smallest-string-after-operations-with-constraint"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 75.37635663437975
likes: 36
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-operations-with-constraint/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-operations-with-constraint/"
---

# 3106. 满足距离约束且字典序最小的字符串 / Lexicographically Smallest String After Operations With Constraint

## 中文题目

给你一个字符串 `s` 和一个整数 `k` 。

定义函数 `distance(s1, s2)` ，用于衡量两个长度为 `n` 的字符串 `s1` 和 `s2` 之间的距离，即：

- 字符 `'a'` 到 `'z'` 按 **循环** 顺序排列，对于区间 `[0, n - 1]` 中的 `i` ，计算所有「 `s1[i]` 和 `s2[i]` 之间 **最小距离**」的 **和** 。

例如，`distance("ab", "cd") == 4` ，且 `distance("a", "z") == 1` 。

你可以对字符串 `s` 执行 **任意次** 操作。在每次操作中，可以将 `s` 中的一个字母 **改变** 为 **任意** 其他小写英文字母。

返回一个字符串，表示在执行一些操作后你可以得到的 **字典序最小** 的字符串 `t` ，且满足 `distance(s, t) <= k` 。

**示例 1：**

```
输入：s = "zbbz", k = 3
输出："aaaz"
解释：在这个例子中，可以执行以下操作：
将 s[0] 改为 'a' ，s 变为 "abbz" 。
将 s[1] 改为 'a' ，s 变为 "aabz" 。
将 s[2] 改为 'a' ，s 变为 "aaaz" 。
"zbbz" 和 "aaaz" 之间的距离等于 k = 3 。
可以证明 "aaaz" 是在任意次操作后能够得到的字典序最小的字符串。
因此，答案是 "aaaz" 。
```

**示例 2：**

```
输入：s = "xaxcd", k = 4
输出："aawcd"
解释：在这个例子中，可以执行以下操作：
将 s[0] 改为 'a' ，s 变为 "aaxcd" 。
将 s[2] 改为 'w' ，s 变为 "aawcd" 。
"xaxcd" 和 "aawcd" 之间的距离等于 k = 4 。
可以证明 "aawcd" 是在任意次操作后能够得到的字典序最小的字符串。
因此，答案是 "aawcd" 。
```

**示例 3：**

```
输入：s = "lol", k = 0
输出："lol"
解释：在这个例子中，k = 0，更改任何字符都会使得距离大于 0 。
因此，答案是 "lol" 。
```

**提示：**

- `1 <= s.length <= 100`
- `0 <= k <= 2000`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s` and an integer `k`.

Define a function `distance(s1, s2)` between two strings `s1` and `s2` of the same length `n` as:

- The **sum** of the **minimum distance** between `s1[i]` and `s2[i]` when the characters from `'a'` to `'z'` are placed in a **cyclic** order, for all `i` in the range `[0, n - 1]`.

For example, `distance("ab", "cd") == 4`, and `distance("a", "z") == 1`.

You can **change** any letter of `s` to **any** other lowercase English letter, **any** number of times.

Return a string denoting the **lexicographically smallest** string `t` you can get after some changes, such that `distance(s, t) <= k`.

**Example 1:**

**Input:** s = "zbbz", k = 3

**Output:** "aaaz"

**Explanation:**

Change `s` to `"aaaz"`. The distance between `"zbbz"` and `"aaaz"` is equal to `k = 3`.

**Example 2:**

**Input:** s = "xaxcd", k = 4

**Output:** "aawcd"

**Explanation:**

The distance between "xaxcd" and "aawcd" is equal to k = 4.

**Example 3:**

**Input:** s = "lol", k = 0

**Output:** "lol"

**Explanation:**

It's impossible to change any character as `k = 0`.

**Constraints:**

- `1 <= s.length <= 100`
- `0 <= k <= 2000`
- `s` consists only of lowercase English letters.

## Hints

- The problem can be approached greedily.
- For each index in order from `0` to `n - 1`, we try all letters from `'a'` to `'z'`, selecting the first one as long as the current total distance accumulated is not larger than `k`.

## Similar Questions

- [执行子串操作后的字典序最小字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-substring-operation/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getSmallestString(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string getSmallestString(string s, int k) {
        
    }
};
```
