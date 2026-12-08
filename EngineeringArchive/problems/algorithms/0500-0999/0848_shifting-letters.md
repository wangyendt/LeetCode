---
id: "848"
slug: "shifting-letters"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","prefix-sum"]
ac_rate: 48.1442869057548
likes: 91
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shifting-letters/"
leetcode_com_url: "https://leetcode.com/problems/shifting-letters/"
---

# 848. 字母移位 / Shifting Letters

## 中文题目

有一个由小写字母组成的字符串 `s`，和一个长度相同的整数数组 `shifts`。

我们将字母表中的下一个字母称为原字母的 *移位* `shift()` （由于字母表是环绕的， `'z'` 将会变成 `'a'`）。

- 例如，`shift('a') = 'b', ``shift('t') = 'u'`, 以及 `shift('z') = 'a'`。

对于每个 `shifts[i] = x` ， 我们会将 `s` 中的前 `i + 1` 个字母移位 `x` 次。

返回 *将所有这些移位都应用到 `s` 后最终得到的字符串* 。

**示例 1：**

```
输入：s = "abc", shifts = [3,5,9]
输出："rpl"
解释： 
我们以 "abc" 开始。
将 S 中的第 1 个字母移位 3 次后，我们得到 "dbc"。
再将 S 中的前 2 个字母移位 5 次后，我们得到 "igc"。
最后将 S 中的这 3 个字母移位 9 次后，我们得到答案 "rpl"。
```

**示例 2:**

```
输入: s = "aaa", shifts = [1,2,3]
输出: "gfd"
```

**提示:**

- `1 <= s.length <= 105`
- `s` 由小写英文字母组成
- `shifts.length == s.length`
- `0 <= shifts[i] <= 109`

​​​​​​

## English Statement

You are given a string `s` of lowercase English letters and an integer array `shifts` of the same length.

Call the `shift()` of a letter, the next letter in the alphabet, (wrapping around so that `'z'` becomes `'a'`).

- For example, `shift('a') = 'b'`, `shift('t') = 'u'`, and `shift('z') = 'a'`.

Now for each `shifts[i] = x`, we want to shift the first `i + 1` letters of `s`, `x` times.

Return *the final string after all such shifts to s are applied*.

**Example 1:**

```
Input: s = "abc", shifts = [3,5,9]
Output: "rpl"
Explanation: We start with "abc".
After shifting the first 1 letters of s by 3, we have "dbc".
After shifting the first 2 letters of s by 5, we have "igc".
After shifting the first 3 letters of s by 9, we have "rpl", the answer.
```

**Example 2:**

```
Input: s = "aaa", shifts = [1,2,3]
Output: "gfd"
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.
- `shifts.length == s.length`
- `0 <= shifts[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [将所有数字用字符替换](https://leetcode.cn/problems/replace-all-digits-with-characters/) (Easy)
- [字母移位 II](https://leetcode.cn/problems/shifting-letters-ii/) (Medium)
- [执行子串操作后的字典序最小字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-substring-operation/) (Medium)
- [两个字符串的切换距离](https://leetcode.cn/problems/shift-distance-between-two-strings/) (Medium)
- [找出第 K 个字符 I](https://leetcode.cn/problems/find-the-k-th-character-in-string-game-i/) (Easy)
- [找出第 K 个字符 II](https://leetcode.cn/problems/find-the-k-th-character-in-string-game-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string shiftingLetters(string s, vector<int>& shifts) {
        
    }
};
```
