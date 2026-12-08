---
id: "2734"
slug: "lexicographically-smallest-string-after-substring-operation"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 56.13522242391381
likes: 45
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-substring-operation/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-substring-operation/"
---

# 2734. 执行子串操作后的字典序最小字符串 / Lexicographically Smallest String After Substring Operation

## 中文题目

给你一个仅由小写英文字母组成的字符串 `s` 。在一步操作中，你可以完成以下行为：

- 选择 `s` 的任一非空子字符串，可能是整个字符串，接着将字符串中的每一个字符替换为英文字母表中的前一个字符。例如，'b' 用 'a' 替换，'a' 用 'z' 替换。

返回执行上述操作 **恰好一次** 后可以获得的 **字典序最小** 的字符串。

**子字符串** 是字符串中的一个连续字符序列。

现有长度相同的两个字符串 `x` 和 字符串 `y` ，在满足 `x[i] != y[i]` 的第一个位置 `i` 上，如果 `x[i]` 在字母表中先于 `y[i]` 出现，则认为字符串 `x` 比字符串 `y` **字典序更小** 。

**示例 1：**

```
输入：s = "cbabc"
输出："baabc"
解释：我们选择从下标 0 开始、到下标 1 结束的子字符串执行操作。 
可以证明最终得到的字符串是字典序最小的。
```

**示例 2：**

```
输入：s = "acbbc"
输出："abaab"
解释：我们选择从下标 1 开始、到下标 4 结束的子字符串执行操作。
可以证明最终得到的字符串是字典序最小的。
```

**示例 3：**

```
输入：s = "leetcode"
输出："kddsbncd"
解释：我们选择整个字符串执行操作。
可以证明最终得到的字符串是字典序最小的。
```

**提示：**

- `1 <= s.length <= 3 * 105`
- `s` 仅由小写英文字母组成

## English Statement

Given a string `s` consisting of lowercase English letters. Perform the following operation:

- Select any non-empty substring then replace every letter of the substring with the preceding letter of the English alphabet. For example, 'b' is converted to 'a', and 'a' is converted to 'z'.

Return the **lexicographically smallest** string **after performing the operation**.

**Example 1:**

**Input:** s = "cbabc"

**Output:** "baabc"

**Explanation:**

Perform the operation on the substring starting at index 0, and ending at index 1 inclusive.

**Example 2:**

**Input:** s = "aa"

**Output:** "az"

**Explanation:**

Perform the operation on the last letter.

**Example 3:**

**Input:** s = "acbbc"

**Output:** "abaab"

**Explanation:**

Perform the operation on the substring starting at index 1, and ending at index 4 inclusive.

**Example 4:**

**Input:** s = "leetcode"

**Output:** "kddsbncd"

**Explanation:**

Perform the operation on the entire string.

**Constraints:**

- `1 <= s.length <= 3 * 105`
- `s` consists of lowercase English letters

## Hints

- When a character is replaced by the one that comes before it on the alphabet, it makes the string lexicographically smaller, except for ‘a'.
- Find the leftmost substring that doesn’t contain the character 'a' and change all characters in it.

## Similar Questions

- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)
- [执行操作后字典序最小的字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-applying-operations/) (Medium)
- [满足距离约束且字典序最小的字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-operations-with-constraint/) (Medium)
- [替换字符串中的问号使分数最小](https://leetcode.cn/problems/replace-question-marks-in-string-to-minimize-its-value/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestString(string s) {
        
    }
};
```
