---
id: "344"
slug: "reverse-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["two-pointers","string"]
ac_rate: 80.83614682045501
likes: 1022
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reverse-string/"
leetcode_com_url: "https://leetcode.com/problems/reverse-string/"
---

# 344. 反转字符串 / Reverse String

## 中文题目

编写一个函数，其作用是将输入的字符串反转过来。输入字符串以字符数组 `s` 的形式给出。

不要给另外的数组分配额外的空间，你必须**[原地](https://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95)修改输入数组**、使用 O(1) 的额外空间解决这一问题。

**示例 1：**

```
输入：s = ["h","e","l","l","o"]
输出：["o","l","l","e","h"]
```

**示例 2：**

```
输入：s = ["H","a","n","n","a","h"]
输出：["h","a","n","n","a","H"]
```

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 都是 [ASCII](https://baike.baidu.com/item/ASCII) 码表中的可打印字符

## English Statement

Write a function that reverses a string. The input string is given as an array of characters `s`.

You must do this by modifying the input array [in-place](https://en.wikipedia.org/wiki/In-place_algorithm) with `O(1)` extra memory.

**Example 1:**

```
Input: s = ["h","e","l","l","o"]
Output: ["o","l","l","e","h"]
```

**Example 2:**

```
Input: s = ["H","a","n","n","a","h"]
Output: ["h","a","n","n","a","H"]
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is a [printable ascii character](https://en.wikipedia.org/wiki/ASCII#Printable_characters).

## Hints

- The entire logic for reversing a string is based on using the opposite directional two-pointer approach!

## Similar Questions

- [反转字符串中的元音字母](https://leetcode.cn/problems/reverse-vowels-of-a-string/) (Easy)
- [反转字符串 II](https://leetcode.cn/problems/reverse-string-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void reverseString(vector<char>& s) {
        
    }
};
```
