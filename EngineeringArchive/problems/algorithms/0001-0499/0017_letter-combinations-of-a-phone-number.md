---
id: "17"
slug: "letter-combinations-of-a-phone-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","backtracking"]
ac_rate: 64.16195286535678
likes: 3326
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/letter-combinations-of-a-phone-number/"
leetcode_com_url: "https://leetcode.com/problems/letter-combinations-of-a-phone-number/"
---

# 17. 电话号码的字母组合 / Letter Combinations of a Phone Number

## 中文题目

给定一个仅包含数字 `2-9` 的字符串，返回所有它能表示的字母组合。答案可以按 **任意顺序** 返回。

给出数字到字母的映射如下（与电话按键相同）。注意 1 不对应任何字母。

![](https://pic.leetcode.cn/1752723054-mfIHZs-image.png)

**示例 1：**

```
输入：digits = "23"
输出：["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

**示例 2：**

```
输入：digits = "2"
输出：["a","b","c"]
```

**提示：**

- `1 <= digits.length <= 4`
- `digits[i]` 是范围 `['2', '9']` 的一个数字。

## English Statement

Given a string containing digits from `2-9` inclusive, return all possible letter combinations that the number could represent. Return the answer in **any order**.

A mapping of digits to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.

![](https://assets.leetcode.com/uploads/2022/03/15/1200px-telephone-keypad2svg.png)

**Example 1:**

```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```

**Example 2:**

```
Input: digits = "2"
Output: ["a","b","c"]
```

**Constraints:**

- `1 <= digits.length <= 4`
- `digits[i]` is a digit in the range `['2', '9']`.

## Hints

_No hints available._

## Similar Questions

- [括号生成](https://leetcode.cn/problems/generate-parentheses/) (Medium)
- [组合总和](https://leetcode.cn/problems/combination-sum/) (Medium)
- [二进制手表](https://leetcode.cn/problems/binary-watch/) (Easy)
- [统计打字方案数](https://leetcode.cn/problems/count-number-of-texts/) (Medium)
- [输入单词需要的最少按键次数 I](https://leetcode.cn/problems/minimum-number-of-pushes-to-type-word-i/) (Easy)
- [输入单词需要的最少按键次数 II](https://leetcode.cn/problems/minimum-number-of-pushes-to-type-word-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> letterCombinations(string digits) {
        
    }
};
```
