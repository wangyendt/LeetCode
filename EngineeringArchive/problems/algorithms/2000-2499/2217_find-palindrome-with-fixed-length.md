---
id: "2217"
slug: "find-palindrome-with-fixed-length"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 35.82089552238806
likes: 35
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-palindrome-with-fixed-length/"
leetcode_com_url: "https://leetcode.com/problems/find-palindrome-with-fixed-length/"
---

# 2217. 找到指定长度的回文数 / Find Palindrome With Fixed Length

## 中文题目

给你一个整数数组 `queries` 和一个 **正** 整数 `intLength` ，请你返回一个数组 `answer` ，其中 `answer[i]` 是长度为 `intLength` 的 **正回文数** 中第 `queries[i]` 小的数字，如果不存在这样的回文数，则为 `-1` 。

**回文数** 指的是从前往后和从后往前读一模一样的数字。回文数不能有前导 0 。

**示例 1：**

```
输入：queries = [1,2,3,4,5,90], intLength = 3
输出：[101,111,121,131,141,999]
解释：
长度为 3 的最小回文数依次是：
101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 202, ...
第 90 个长度为 3 的回文数是 999 。
```

**示例 2：**

```
输入：queries = [2,4,6], intLength = 4
输出：[1111,1331,1551]
解释：
长度为 4 的前 6 个回文数是：
1001, 1111, 1221, 1331, 1441 和 1551 。
```

**提示：**

- `1 <= queries.length <= 5 * 104`
- `1 <= queries[i] <= 109`
- `1 <= intLength <= 15`

## English Statement

Given an integer array `queries` and a **positive** integer `intLength`, return *an array* `answer` *where* `answer[i]` *is either the* `queries[i]th` *smallest **positive palindrome** of length* `intLength` *or* `-1` *if no such palindrome exists*.

A **palindrome** is a number that reads the same backwards and forwards. Palindromes cannot have leading zeros.

**Example 1:**

```
Input: queries = [1,2,3,4,5,90], intLength = 3
Output: [101,111,121,131,141,999]
Explanation:
The first few palindromes of length 3 are:
101, 111, 121, 131, 141, 151, 161, 171, 181, 191, 202, ...
The 90th palindrome of length 3 is 999.
```

**Example 2:**

```
Input: queries = [2,4,6], intLength = 4
Output: [1111,1331,1551]
Explanation:
The first six palindromes of length 4 are:
1001, 1111, 1221, 1331, 1441, and 1551.
```

**Constraints:**

- `1 <= queries.length <= 5 * 104`
- `1 <= queries[i] <= 109`
- `1 <= intLength <= 15`

## Hints

- For any value of queries\[i\] and intLength, how can you check if there exists at least queries\[i\] palindromes of length intLength?
- Since a palindrome reads the same forwards and backwards, consider how you can efficiently find the first half (ceil(intLength/2) digits) of the palindrome.

## Similar Questions

- [回文数](https://leetcode.cn/problems/palindrome-number/) (Easy)
- [寻找最近的回文数](https://leetcode.cn/problems/find-the-closest-palindrome/) (Hard)
- [字典序最小的美丽字符串](https://leetcode.cn/problems/lexicographically-smallest-beautiful-string/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def kthPalindrome(self, queries: list[int], intLength: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> kthPalindrome(vector<int>& queries, int intLength) {
        
    }
};
```
