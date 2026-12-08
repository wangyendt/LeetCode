---
id: "2259"
slug: "remove-digit-from-number-to-maximize-result"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","string","enumeration"]
ac_rate: 52.53392026300393
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-digit-from-number-to-maximize-result/"
leetcode_com_url: "https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/"
---

# 2259. 移除指定数字得到的最大结果 / Remove Digit From Number to Maximize Result

## 中文题目

给你一个表示某个正整数的字符串 `number` 和一个字符 `digit` 。

从 `number` 中 **恰好** 移除 **一个** 等于 `digit` 的字符后，找出并返回按 **十进制** 表示 **最大** 的结果字符串。生成的测试用例满足 `digit` 在 `number` 中出现至少一次。

**示例 1：**

```
输入：number = "123", digit = '3'
输出："12"
解释："123" 中只有一个 '3' ，在移除 '3' 之后，结果为 "12" 。
```

**示例 2：**

```
输入：number = "1231", digit = '1'
输出："231"
解释：可以移除第一个 '1' 得到 "231" 或者移除第二个 '1' 得到 "123" 。
由于 231 > 123 ，返回 "231" 。
```

**示例 3：**

```
输入：number = "551", digit = '5'
输出："51"
解释：可以从 "551" 中移除第一个或者第二个 '5' 。
两种方案的结果都是 "51" 。
```

**提示：**

- `2 <= number.length <= 100`
- `number` 由数字 `'1'` 到 `'9'` 组成
- `digit` 是 `'1'` 到 `'9'` 中的一个数字
- `digit` 在 `number` 中出现至少一次

## English Statement

You are given a string `number` representing a **positive integer** and a character `digit`.

Return *the resulting string after removing **exactly one occurrence** of* `digit` *from* `number` *such that the value of the resulting string in **decimal** form is **maximized***. The test cases are generated such that `digit` occurs at least once in `number`.

**Example 1:**

```
Input: number = "123", digit = "3"
Output: "12"
Explanation: There is only one '3' in "123". After removing '3', the result is "12".
```

**Example 2:**

```
Input: number = "1231", digit = "1"
Output: "231"
Explanation: We can remove the first '1' to get "231" or remove the second '1' to get "123".
Since 231 > 123, we return "231".
```

**Example 3:**

```
Input: number = "551", digit = "5"
Output: "51"
Explanation: We can remove either the first or second '5' from "551".
Both result in the string "51".
```

**Constraints:**

- `2 <= number.length <= 100`
- `number` consists of digits from `'1'` to `'9'`.
- `digit` is a digit from `'1'` to `'9'`.
- `digit` occurs at least once in `number`.

## Hints

- The maximum length of number is really small.
- Iterate through the digits of number and every time we see digit, try removing it.
- To remove a character at index i, concatenate the substring from index 0 to i - 1 and the substring from index i + 1 to number.length - 1.

## Similar Questions

- [移掉 K 位数字](https://leetcode.cn/problems/remove-k-digits/) (Medium)
- [删去字符串中的元音](https://leetcode.cn/problems/remove-vowels-from-a-string/) (Easy)
- [字符串中第二大的数字](https://leetcode.cn/problems/second-largest-digit-in-a-string/) (Easy)
- [生成特殊数字的最少操作](https://leetcode.cn/problems/minimum-operations-to-make-a-special-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeDigit(string number, char digit) {
        
    }
};
```
