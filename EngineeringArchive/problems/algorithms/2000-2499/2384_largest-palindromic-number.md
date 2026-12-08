---
id: "2384"
slug: "largest-palindromic-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","counting"]
ac_rate: 33.89954171321735
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-palindromic-number/"
leetcode_com_url: "https://leetcode.com/problems/largest-palindromic-number/"
---

# 2384. 最大回文数字 / Largest Palindromic Number

## 中文题目

给你一个仅由数字（`0 - 9`）组成的字符串 `num` 。

请你找出能够使用 `num` 中数字形成的 **最大回文** 整数，并以字符串形式返回。该整数不含 **前导零** 。

**注意：**

- 你 **无需** 使用 `num` 中的所有数字，但你必须使用 **至少** 一个数字。
- 数字可以重新排序。

**示例 1：**

```
输入：num = "444947137"
输出："7449447"
解释：
从 "444947137" 中选用数字 "4449477"，可以形成回文整数 "7449447" 。
可以证明 "7449447" 是能够形成的最大回文整数。
```

**示例 2：**

```
输入：num = "00009"
输出："9"
解释：
可以证明 "9" 能够形成的最大回文整数。
注意返回的整数不应含前导零。
```

**提示：**

- `1 <= num.length <= 105`
- `num` 由数字（`0 - 9`）组成

## English Statement

You are given a string `num` consisting of digits only.

Return *the **largest palindromic** integer (in the form of a string) that can be formed using digits taken from* `num`. It should not contain **leading zeroes**.

**Notes:**

- You do **not** need to use all the digits of `num`, but you must use **at least** one digit.
- The digits can be reordered.

**Example 1:**

```
Input: num = "444947137"
Output: "7449447"
Explanation: 
Use the digits "4449477" from "444947137" to form the palindromic integer "7449447".
It can be shown that "7449447" is the largest palindromic integer that can be formed.
```

**Example 2:**

```
Input: num = "00009"
Output: "9"
Explanation: 
It can be shown that "9" is the largest palindromic integer that can be formed.
Note that the integer returned should not contain leading zeroes.
```

**Constraints:**

- `1 <= num.length <= 105`
- `num` consists of digits.

## Hints

- In order to form a valid palindrome, other than the middle digit in an odd-length palindrome, every digit needs to exist on both sides.
- A longer palindrome implies a larger valued palindrome. For palindromes of the same length, the larger digits should occur first.
- We can count the occurrences of each digit and build the palindrome starting from the ends. Starting from the larger digits, if there are still at least 2 occurrences of a digit, we can place these digits on each side.
- Make sure to consider the special case for the center digit (if any) and zeroes. There should not be leading zeroes.

## Similar Questions

- [最长回文串](https://leetcode.cn/problems/longest-palindrome/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def largestPalindromic(self, num: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string largestPalindromic(string num) {
        
    }
};
```
