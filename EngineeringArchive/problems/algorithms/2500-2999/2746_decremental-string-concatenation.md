---
id: "2746"
slug: "decremental-string-concatenation"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","dynamic-programming"]
ac_rate: 42.351439182915506
likes: 20
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/decremental-string-concatenation/"
leetcode_com_url: "https://leetcode.com/problems/decremental-string-concatenation/"
---

# 2746. 字符串连接删减字母 / Decremental String Concatenation

## 中文题目

给你一个下标从 **0** 开始的数组 `words` ，它包含 `n` 个字符串。

定义 **连接** 操作 `join(x, y)` 表示将字符串 `x` 和 `y` 连在一起，得到 `xy` 。如果 `x` 的最后一个字符与 `y` 的第一个字符相等，连接后两个字符中的一个会被 **删除** 。

比方说 `join("ab", "ba") = "aba"` ， `join("ab", "cde") = "abcde"` 。

你需要执行 `n - 1` 次 **连接** 操作。令 `str0 = words[0]` ，从 `i = 1` 直到 `i = n - 1` ，对于第 `i` 个操作，你可以执行以下操作之一：

- 令 `stri = join(stri - 1, words[i])`
- 令 `stri = join(words[i], stri - 1)`

你的任务是使 `strn - 1` 的长度 **最小** 。

请你返回一个整数，表示 `strn - 1` 的最小长度。

**示例 1：**

```
输入：words = ["aa","ab","bc"]
输出：4
解释：这个例子中，我们按以下顺序执行连接操作，得到 str2 的最小长度：
str0 = "aa"
str1 = join(str0, "ab") = "aab"
str2 = join(str1, "bc") = "aabc" 
str2 的最小长度为 4 。
```

**示例 2：**

```
输入：words = ["ab","b"]
输出：2
解释：这个例子中，str0 = "ab"，可以得到两个不同的 str1：
join(str0, "b") = "ab" 或者 join("b", str0) = "bab" 。
第一个字符串 "ab" 的长度最短，所以答案为 2 。
```

**示例 3：**

```
输入：words = ["aaa","c","aba"]
输出：6
解释：这个例子中，我们按以下顺序执行连接操作，得到 str2 的最小长度：
str0 = "aaa"
str1 = join(str0, "c") = "aaac"
str2 = join("aba", str1) = "abaaac"
str2 的最小长度为 6 。
```

**提示：**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 50`
- `words[i]` 中只包含小写英文字母。

## English Statement

You are given a **0-indexed** array `words` containing `n` strings.

Let's define a **join** operation `join(x, y)` between two strings `x` and `y` as concatenating them into `xy`. However, if the last character of `x` is equal to the first character of `y`, one of them is **deleted**.

For example `join("ab", "ba") = "aba"` and `join("ab", "cde") = "abcde"`.

You are to perform `n - 1` **join** operations. Let `str0 = words[0]`. Starting from `i = 1` up to `i = n - 1`, for the `ith` operation, you can do one of the following:

- Make `stri = join(stri - 1, words[i])`
- Make `stri = join(words[i], stri - 1)`

Your task is to **minimize** the length of `strn - 1`.

Return *an integer denoting the minimum possible length of* `strn - 1`.

**Example 1:**

```
Input: words = ["aa","ab","bc"]
Output: 4
Explanation: In this example, we can perform join operations in the following order to minimize the length of str2: 
str0 = "aa"
str1 = join(str0, "ab") = "aab"
str2 = join(str1, "bc") = "aabc" 
It can be shown that the minimum possible length of str2 is 4.
```

**Example 2:**

```
Input: words = ["ab","b"]
Output: 2
Explanation: In this example, str0 = "ab", there are two ways to get str1: 
join(str0, "b") = "ab" or join("b", str0) = "bab". 
The first string, "ab", has the minimum length. Hence, the answer is 2.
```

**Example 3:**

```
Input: words = ["aaa","c","aba"]
Output: 6
Explanation: In this example, we can perform join operations in the following order to minimize the length of str2: 
str0 = "aaa"
str1 = join(str0, "c") = "aaac"
str2 = join("aba", str1) = "abaaac"
It can be shown that the minimum possible length of str2 is 6.
```

**Constraints:**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 50`
- Each character in `words[i]` is an English lowercase letter

## Hints

- Use dynamic programming with memoization.
- Notice that the first and last characters of a string are sufficient to determine the length of its concatenation with any other string.
- Define dp\[i\]\[first\]\[last\] as the shortest concatenation length of the first i words starting with a character first and ending with a character last. Convert characters to their ASCII codes if your programming language cannot implicitly convert them to array indices.

## Similar Questions

- [构造字典序最大的合并字符串](https://leetcode.cn/problems/largest-merge-of-two-strings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimizeConcatenatedLength(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimizeConcatenatedLength(vector<string>& words) {
        
    }
};
```
