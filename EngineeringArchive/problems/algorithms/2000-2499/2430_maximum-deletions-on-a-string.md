---
id: "2430"
slug: "maximum-deletions-on-a-string"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","string-matching","hash-function","rolling-hash"]
ac_rate: 50.787501911412406
likes: 62
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-deletions-on-a-string/"
leetcode_com_url: "https://leetcode.com/problems/maximum-deletions-on-a-string/"
---

# 2430. 对字母串可执行的最大删除数 / Maximum Deletions on a String

## 中文题目

给你一个仅由小写英文字母组成的字符串 `s` 。在一步操作中，你可以：

- 删除 **整个字符串** `s` ，或者
- 对于满足 `1 <= i <= s.length / 2` 的任意 `i` ，如果 `s` 中的 **前** `i` 个字母和接下来的 `i` 个字母 **相等** ，删除 **前** `i` 个字母。

例如，如果 `s = "ababc"` ，那么在一步操作中，你可以删除 `s` 的前两个字母得到 `"abc"` ，因为 `s` 的前两个字母和接下来的两个字母都等于 `"ab"` 。

返回删除 `s` 所需的最大操作数。

**示例 1：**

```
输入：s = "abcabcdabc"
输出：2
解释：
- 删除前 3 个字母（"abc"），因为它们和接下来 3 个字母相等。现在，s = "abcdabc"。
- 删除全部字母。
一共用了 2 步操作，所以返回 2 。可以证明 2 是所需的最大操作数。
注意，在第二步操作中无法再次删除 "abc" ，因为 "abc" 的下一次出现并不是位于接下来的 3 个字母。
```

**示例 2：**

```
输入：s = "aaabaab"
输出：4
解释：
- 删除第一个字母（"a"），因为它和接下来的字母相等。现在，s = "aabaab"。
- 删除前 3 个字母（"aab"），因为它们和接下来 3 个字母相等。现在，s = "aab"。 
- 删除第一个字母（"a"），因为它和接下来的字母相等。现在，s = "ab"。
- 删除全部字母。
一共用了 4 步操作，所以返回 4 。可以证明 4 是所需的最大操作数。
```

**示例 3：**

```
输入：s = "aaaaa"
输出：5
解释：在每一步操作中，都可以仅删除 s 的第一个字母。
```

**提示：**

- `1 <= s.length <= 4000`
- `s` 仅由小写英文字母组成

## English Statement

You are given a string `s` consisting of only lowercase English letters. In one operation, you can:

- Delete **the entire string** `s`, or
- Delete the **first** `i` letters of `s` if the first `i` letters of `s` are **equal** to the following `i` letters in `s`, for any `i` in the range `1 <= i <= s.length / 2`.

For example, if `s = "ababc"`, then in one operation, you could delete the first two letters of `s` to get `"abc"`, since the first two letters of `s` and the following two letters of `s` are both equal to `"ab"`.

Return *the **maximum** number of operations needed to delete all of* `s`.

**Example 1:**

```
Input: s = "abcabcdabc"
Output: 2
Explanation:
- Delete the first 3 letters ("abc") since the next 3 letters are equal. Now, s = "abcdabc".
- Delete all the letters.
We used 2 operations so return 2. It can be proven that 2 is the maximum number of operations needed.
Note that in the second operation we cannot delete "abc" again because the next occurrence of "abc" does not happen in the next 3 letters.
```

**Example 2:**

```
Input: s = "aaabaab"
Output: 4
Explanation:
- Delete the first letter ("a") since the next letter is equal. Now, s = "aabaab".
- Delete the first 3 letters ("aab") since the next 3 letters are equal. Now, s = "aab".
- Delete the first letter ("a") since the next letter is equal. Now, s = "ab".
- Delete all the letters.
We used 4 operations so return 4. It can be proven that 4 is the maximum number of operations needed.
```

**Example 3:**

```
Input: s = "aaaaa"
Output: 5
Explanation: In each operation, we can delete the first letter of s.
```

**Constraints:**

- `1 <= s.length <= 4000`
- `s` consists only of lowercase English letters.

## Hints

- We can use dynamic programming to find the answer. Create a 0-indexed dp array where dp\[i\] represents the maximum number of moves needed to remove the first i + 1 letters from s.
- What should we do if there is an i where it is impossible to remove the first i + 1 letters?
- Use a sentinel value such as -1 to show that it is impossible.
- How can we quickly determine if two substrings of s are equal? We can use hashing.

## Similar Questions

- [最短回文串](https://leetcode.cn/problems/shortest-palindrome/) (Hard)
- [最长快乐前缀](https://leetcode.cn/problems/longest-happy-prefix/) (Hard)
- [删除一个字符串中所有出现的给定子字符串](https://leetcode.cn/problems/remove-all-occurrences-of-a-substring/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def deleteString(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int deleteString(string s) {
        
    }
};
```
