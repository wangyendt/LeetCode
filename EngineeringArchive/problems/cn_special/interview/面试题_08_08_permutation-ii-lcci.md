---
id: "面试题 08.08"
slug: "permutation-ii-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["string","backtracking"]
ac_rate: 69.29467749281486
likes: 117
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/permutation-ii-lcci/"
leetcode_com_url: "https://leetcode.com/problems/permutation-ii-lcci/"
---

# 面试题 08.08. 有重复字符串的排列组合 / Permutation II LCCI

## 中文题目

有重复字符串的排列组合。编写一种方法，计算某字符串的所有排列组合。

**示例 1：**

```
 输入：S = "qqe"
 输出：["eqq","qeq","qqe"]
```

**示例 2：**

```
 输入：S = "ab"
 输出：["ab", "ba"]
```

**提示:**

1. 字符都是英文字母。
2. 字符串长度在\[1, 9\]之间。

## English Statement

Write a method to compute all permutations of a string whose characters are not necessarily unique. The list of permutations should not have duplicates.

**Example1:**

```
 Input: S = "qqe"
 Output: ["eqq","qeq","qqe"]
```

**Example2:**

```
 Input: S = "ab"
 Output: ["ab", "ba"]
```

**Note:**

1. All characters are English letters.
2. `1 <= S.length <= 9`

## Hints

- 你可以通过在打印之前检查是否有重复内容（或将它们添加到列表中）来处理此问题。你可以用散列表来做到这一点。在什么情况下，这样是可以的？在什么情况下，这可能不是一个很好的解法？
- 如果你还没有解决8.7的问题，就先解决那个。
- 试着获得每个字符的计数。例如，abcaac有3个a、2个c和1个b。
- 要得到3个a、2个c和1个b的全排列，你首先需要选择一个起始字符：a、b或c。如果是a，那么你需要2个a、2个c和1个b的全排列。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def permutation(self, S: str) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> permutation(string S) {
        
    }
};
```
