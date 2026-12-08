---
id: "38"
slug: "count-and-say"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 61.88575472773183
likes: 1141
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-and-say/"
leetcode_com_url: "https://leetcode.com/problems/count-and-say/"
---

# 38. 外观数列 / Count and Say

## 中文题目

「外观数列」是一个数位字符串序列，由递归公式定义：

- `countAndSay(1) = "1"`
- `countAndSay(n)` 是 `countAndSay(n-1)` 的行程长度编码。

[行程长度编码](https://baike.baidu.com/item/%E8%A1%8C%E7%A8%8B%E9%95%BF%E5%BA%A6%E7%BC%96%E7%A0%81/2931940)（RLE）是一种字符串压缩方法，其工作原理是通过将每个最大连续相同字符组替换为该组的长度后加上该字符本身。例如，要压缩字符串 `"3322251"` ，我们将 `"33"` 用 `"23"` 替换，将 `"222"` 用 `"32"` 替换，将 `"5"` 用 `"15"` 替换并将 `"1"` 用 `"11"` 替换。因此压缩后字符串变为 `"23321511"`。

给定一个整数 `n` ，返回 **外观数列** 的第 `n` 个元素。

**示例 1：**

**输入：**n = 4

**输出：**"1211"

**解释：**

countAndSay(1) = "1"

countAndSay(2) = "1" 的行程长度编码 = "11"

countAndSay(3) = "11" 的行程长度编码 = "21"

countAndSay(4) = "21" 的行程长度编码 = "1211"

**示例 2：**

**输入：**n = 1

**输出：**"1"

**解释：**

这是基本情况。

**提示：**

- `1 <= n <= 30`

**进阶：**你能迭代解决该问题吗？

## English Statement

The **count-and-say** sequence is a sequence of digit strings defined by the recursive formula:

- `countAndSay(1) = "1"`
- `countAndSay(n)` is the run-length encoding of `countAndSay(n - 1)`.

[Run-length encoding](http://en.wikipedia.org/wiki/Run-length_encoding) (RLE) is a string compression method that works by replacing each maximal group of consecutive identical characters with the concatenation of the length of the group followed by the character itself. For example, to compress the string `"3322251"` we replace `"33"` with `"23"`, replace `"222"` with `"32"`, replace `"5"` with `"15"`, and replace `"1"` with `"11"`. Thus the compressed string becomes `"23321511"`.

Given a positive integer `n`, return *the* `nth` *element of the **count-and-say** sequence*.

**Example 1:**

**Input:** n = 4

**Output:** "1211"

**Explanation:**

```
countAndSay(1) = "1"
countAndSay(2) = RLE of "1" = "11"
countAndSay(3) = RLE of "11" = "21"
countAndSay(4) = RLE of "21" = "1211"
```

**Example 2:**

**Input:** n = 1

**Output:** "1"

**Explanation:**

This is the base case.

**Constraints:**

- `1 <= n <= 30`

**Follow up:** Could you solve it iteratively?

## Hints

- Create a helper function that maps an integer to pairs of its digits and their frequencies. For example, if you call this function with "223314444411", then it maps it to an array of pairs \[\[2,2\], \[3,2\], \[1,1\], \[4,5\], \[1, 2\]\].
- Create another helper function that takes the array of pairs and creates a new integer. For example, if you call this function with \[\[2,2\], \[3,2\], \[1,1\], \[4,5\], \[1, 2\]\], it should create "22"+"23"+"11"+"54"+"21" = "2223115421".
- Now, with the two helper functions, you can start with "1" and call the two functions alternatively n-1 times. The answer is the last integer you will obtain.

## Similar Questions

- [字符串的编码与解码](https://leetcode.cn/problems/encode-and-decode-strings/) (Medium)
- [压缩字符串](https://leetcode.cn/problems/string-compression/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countAndSay(self, n: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string countAndSay(int n) {
        
    }
};
```
