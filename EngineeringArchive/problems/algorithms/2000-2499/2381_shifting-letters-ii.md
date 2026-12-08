---
id: "2381"
slug: "shifting-letters-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","prefix-sum"]
ac_rate: 45.530175873896226
likes: 48
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shifting-letters-ii/"
leetcode_com_url: "https://leetcode.com/problems/shifting-letters-ii/"
---

# 2381. 字母移位 II / Shifting Letters II

## 中文题目

给你一个小写英文字母组成的字符串 `s` 和一个二维整数数组 `shifts` ，其中 `shifts[i] = [starti, endi, directioni]` 。对于每个 `i` ，将 `s` 中从下标 `starti` 到下标 `endi` （两者都包含）所有字符都进行移位运算，如果 `directioni = 1` 将字符向后移位，如果 `directioni = 0` 将字符向前移位。

将一个字符 **向后** 移位的意思是将这个字符用字母表中 **下一个** 字母替换（字母表视为环绕的，所以 `'z'` 变成 `'a'`）。类似的，将一个字符 **向前** 移位的意思是将这个字符用字母表中 **前一个** 字母替换（字母表是环绕的，所以 `'a'` 变成 `'z'` ）。

请你返回对 `s` 进行所有移位操作以后得到的最终字符串。

**示例 1：**

```
输入：s = "abc", shifts = [[0,1,0],[1,2,1],[0,2,1]]
输出："ace"
解释：首先，将下标从 0 到 1 的字母向前移位，得到 s = "zac" 。
然后，将下标从 1 到 2 的字母向后移位，得到 s = "zbd" 。
最后，将下标从 0 到 2 的字符向后移位，得到 s = "ace" 。
```

**示例 2:**

```
输入：s = "dztz", shifts = [[0,0,0],[1,1,1]]
输出："catz"
解释：首先，将下标从 0 到 0 的字母向前移位，得到 s = "cztz" 。
最后，将下标从 1 到 1 的字符向后移位，得到 s = "catz" 。
```

**提示：**

- `1 <= s.length, shifts.length <= 5 * 104`
- `shifts[i].length == 3`
- `0 <= starti <= endi < s.length`
- `0 <= directioni <= 1`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s` of lowercase English letters and a 2D integer array `shifts` where `shifts[i] = [starti, endi, directioni]`. For every `i`, **shift** the characters in `s` from the index `starti` to the index `endi` (**inclusive**) forward if `directioni = 1`, or shift the characters backward if `directioni = 0`.

Shifting a character **forward** means replacing it with the **next** letter in the alphabet (wrapping around so that `'z'` becomes `'a'`). Similarly, shifting a character **backward** means replacing it with the **previous** letter in the alphabet (wrapping around so that `'a'` becomes `'z'`).

Return *the final string after all such shifts to* `s` *are applied*.

**Example 1:**

```
Input: s = "abc", shifts = [[0,1,0],[1,2,1],[0,2,1]]
Output: "ace"
Explanation: Firstly, shift the characters from index 0 to index 1 backward. Now s = "zac".
Secondly, shift the characters from index 1 to index 2 forward. Now s = "zbd".
Finally, shift the characters from index 0 to index 2 forward. Now s = "ace".
```

**Example 2:**

```
Input: s = "dztz", shifts = [[0,0,0],[1,1,1]]
Output: "catz"
Explanation: Firstly, shift the characters from index 0 to index 0 backward. Now s = "cztz".
Finally, shift the characters from index 1 to index 1 forward. Now s = "catz".
```

**Constraints:**

- `1 <= s.length, shifts.length <= 5 * 104`
- `shifts[i].length == 3`
- `0 <= starti <= endi < s.length`
- `0 <= directioni <= 1`
- `s` consists of lowercase English letters.

## Hints

- Instead of shifting every character in each shift, could you keep track of which characters are shifted and by how much across all shifts?
- Try marking the start and ends of each shift, then perform a prefix sum of the shifts.

## Similar Questions

- [天际线问题](https://leetcode.cn/problems/the-skyline-problem/) (Hard)
- [区域和检索 - 数组可修改](https://leetcode.cn/problems/range-sum-query-mutable/) (Medium)
- [区间加法](https://leetcode.cn/problems/range-addition/) (Medium)
- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)
- [人口最多的年份](https://leetcode.cn/problems/maximum-population-year/) (Easy)
- [描述绘画结果](https://leetcode.cn/problems/describe-the-painting/) (Medium)
- [两个字符串的切换距离](https://leetcode.cn/problems/shift-distance-between-two-strings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string shiftingLetters(string s, vector<vector<int>>& shifts) {
        
    }
};
```
