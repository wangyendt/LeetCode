---
id: "466"
slug: "count-the-repetitions"
difficulty: "Hard"
category: "Algorithms"
tags: ["two-pointers","string","dynamic-programming"]
ac_rate: 41.814526569091825
likes: 283
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-repetitions/"
leetcode_com_url: "https://leetcode.com/problems/count-the-repetitions/"
---

# 466. 统计重复个数 / Count The Repetitions

## 中文题目

定义 `str = [s, n]` 表示 `str` 由 `n` 个字符串 `s` 连接构成。

- 例如，`str == ["abc", 3] =="abcabcabc"` 。

如果可以从 `s2`<sub> </sub>中删除某些字符使其变为 `s1`，则称字符串 `s1`<sub> </sub>可以从字符串 `s2` 获得。

- 例如，根据定义，`s1 = "abc"` 可以从 `s2 = "abdbec"` 获得，仅需要删除加粗且用斜体标识的字符。

现在给你两个字符串 `s1` 和 `s2` 和两个整数 `n1` 和 `n2` 。由此构造得到两个字符串，其中 `str1 = [s1, n1]`、`str2 = [s2, n2]` 。

请你找出一个最大整数 `m` ，以满足 `str = [str2, m]` 可以从 `str1` 获得。

**示例 1：**

```
输入：s1 = "acb", n1 = 4, s2 = "ab", n2 = 2
输出：2
```

**示例 2：**

```
输入：s1 = "acb", n1 = 1, s2 = "acb", n2 = 1
输出：1
```

**提示：**

- `1 <= s1.length, s2.length <= 100`
- `s1` 和 `s2` 由小写英文字母组成
- `1 <= n1, n2 <= 106`

## English Statement

We define `str = [s, n]` as the string `str` which consists of the string `s` concatenated `n` times.

- For example, `str == ["abc", 3] =="abcabcabc"`.

We define that string `s1` can be obtained from string `s2` if we can remove some characters from `s2` such that it becomes `s1`.

- For example, `s1 = "abc"` can be obtained from `s2 = "abdbec"` based on our definition by removing the bolded underlined characters.

You are given two strings `s1` and `s2` and two integers `n1` and `n2`. You have the two strings `str1 = [s1, n1]` and `str2 = [s2, n2]`.

Return *the maximum integer* `m` *such that* `str = [str2, m]` *can be obtained from* `str1`.

**Example 1:**

```
Input: s1 = "acb", n1 = 4, s2 = "ab", n2 = 2
Output: 2
```

**Example 2:**

```
Input: s1 = "acb", n1 = 1, s2 = "acb", n2 = 1
Output: 1
```

**Constraints:**

- `1 <= s1.length, s2.length <= 100`
- `s1` and `s2` consist of lowercase English letters.
- `1 <= n1, n2 <= 106`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getMaxRepetitions(self, s1: str, n1: int, s2: str, n2: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getMaxRepetitions(string s1, int n1, string s2, int n2) {
        
    }
};
```
