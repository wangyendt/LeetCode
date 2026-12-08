---
id: "3035"
slug: "maximum-palindromes-after-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","string","counting","sorting"]
ac_rate: 48.05539526832083
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-palindromes-after-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-palindromes-after-operations/"
---

# 3035. 回文字符串的最大数量 / Maximum Palindromes After Operations

## 中文题目

给你一个下标从 **0** 开始的字符串数组 `words` ，数组的长度为 `n` ，且包含下标从 **0** 开始的若干字符串。

你可以执行以下操作 **任意** 次数（**包括零次**）：

- 选择整数`i`、`j`、`x`和`y`，满足`0 <= i, j < n`，`0 <= x < words[i].length`，`0 <= y < words[j].length`，**交换** 字符 `words[i][x]` 和 `words[j][y]` 。

返回一个整数，表示在执行一些操作后，`words` 中可以包含的回文串的 **最大** 数量。

**注意：**在操作过程中，`i` 和 `j` 可以相等。

**示例 1：**

```
输入：words = ["abbb","ba","aa"]
输出：3
解释：在这个例子中，获得最多回文字符串的一种方式是：
选择 i = 0, j = 1, x = 0, y = 0，交换 words[0][0] 和 words[1][0] 。words 变成了 ["bbbb","aa","aa"] 。
words 中的所有字符串都是回文。
因此，可实现的回文字符串的最大数量是 3 。
```

**示例 2：**

```
输入：words = ["abc","ab"]
输出：2
解释：在这个例子中，获得最多回文字符串的一种方式是： 
选择 i = 0, j = 1, x = 1, y = 0，交换 words[0][1] 和 words[1][0] 。words 变成了 ["aac","bb"] 。
选择 i = 0, j = 0, x = 1, y = 2，交换 words[0][1] 和 words[0][2] 。words 变成了 ["aca","bb"] 。
两个字符串都是回文 。
因此，可实现的回文字符串的最大数量是 2。
```

**示例 3：**

```
输入：words = ["cd","ef","a"]
输出：1
解释：在这个例子中，没有必要执行任何操作。
words 中有一个回文 "a" 。
可以证明，在执行任何次数操作后，无法得到更多回文。
因此，答案是 1 。
```

**提示：**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 100`
- `words[i]` 仅由小写英文字母组成。

## English Statement

You are given a **0-indexed** string array `words` having length `n` and containing **0-indexed** strings.

You are allowed to perform the following operation **any** number of times (**including** **zero**):

- Choose integers `i`, `j`, `x`, and `y` such that `0 <= i, j < n`, `0 <= x < words[i].length`, `0 <= y < words[j].length`, and **swap** the characters `words[i][x]` and `words[j][y]`.

Return *an integer denoting the **maximum** number of palindromes* `words` *can contain, after performing some operations.*

**Note:** `i` and `j` may be equal during an operation.

**Example 1:**

```
Input: words = ["abbb","ba","aa"]
Output: 3
Explanation: In this example, one way to get the maximum number of palindromes is:
Choose i = 0, j = 1, x = 0, y = 0, so we swap words[0][0] and words[1][0]. words becomes ["bbbb","aa","aa"].
All strings in words are now palindromes.
Hence, the maximum number of palindromes achievable is 3.
```

**Example 2:**

```
Input: words = ["abc","ab"]
Output: 2
Explanation: In this example, one way to get the maximum number of palindromes is: 
Choose i = 0, j = 1, x = 1, y = 0, so we swap words[0][1] and words[1][0]. words becomes ["aac","bb"].
Choose i = 0, j = 0, x = 1, y = 2, so we swap words[0][1] and words[0][2]. words becomes ["aca","bb"].
Both strings are now palindromes.
Hence, the maximum number of palindromes achievable is 2.
```

**Example 3:**

```
Input: words = ["cd","ef","a"]
Output: 1
Explanation: In this example, there is no need to perform any operation.
There is one palindrome in words "a".
It can be shown that it is not possible to get more than one palindrome after any number of operations.
Hence, the answer is 1.
```

**Constraints:**

- `1 <= words.length <= 1000`
- `1 <= words[i].length <= 100`
- `words[i]` consists only of lowercase English letters.

## Hints

- We can redistribute all the letters freely among the words.
- Calculate the frequency of each letter and total the number of matching letter pairs that can be formed from the letters, i.e., `total = sum(freq[ch] / 2)` for all `'a' <= ch <= 'z'`.
- We can greedily try making palindromes from `words[i]` with the smallest length to `words[i]` with the longest length.
- For the current index, `i`, we try to make `words[i]` a palindrome. We need `len(words[i]) / 2` matching character pairs, and the letter in the middle (if it exists) can be freely chosen afterward.
- We can check if we have enough pairs for index `i`; if we do, we increase the number of palindromes we can make and decrease the number of pairs we have. Otherwise, we end the loop at this index.
- The answer is the number of palindromes we were able to make in the end.

## Similar Questions

- [验证回文串](https://leetcode.cn/problems/valid-palindrome/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxPalindromesAfterOperations(self, words: List[str]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPalindromesAfterOperations(vector<string>& words) {
        
    }
};
```
