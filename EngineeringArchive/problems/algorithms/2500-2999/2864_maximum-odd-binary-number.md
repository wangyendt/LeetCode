---
id: "2864"
slug: "maximum-odd-binary-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math","string"]
ac_rate: 84.01924563965976
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-odd-binary-number/"
leetcode_com_url: "https://leetcode.com/problems/maximum-odd-binary-number/"
---

# 2864. 最大二进制奇数 / Maximum Odd Binary Number

## 中文题目

给你一个 **二进制** 字符串 `s` ，其中至少包含一个 `'1'` 。

你必须按某种方式 **重新排列** 字符串中的位，使得到的二进制数字是可以由该组合生成的 **最大二进制奇数** 。

以字符串形式，表示并返回可以由给定组合生成的最大二进制奇数。

**注意** 返回的结果字符串 **可以** 含前导零。

**示例 1：**

```
输入：s = "010"
输出："001"
解释：因为字符串 s 中仅有一个 '1' ，其必须出现在最后一位上。所以答案是 "001" 。
```

**示例 2：**

```
输入：s = "0101"
输出："1001"
解释：其中一个 '1' 必须出现在最后一位上。而由剩下的数字可以生产的最大数字是 "100" 。所以答案是 "1001" 。
```

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由 `'0'` 和 `'1'` 组成
- `s` 中至少包含一个 `'1'`

## English Statement

You are given a **binary** string `s` that contains at least one `'1'`.

You have to **rearrange** the bits in such a way that the resulting binary number is the **maximum odd binary number** that can be created from this combination.

Return *a string representing the maximum odd binary number that can be created from the given combination.*

**Note** that the resulting string **can** have leading zeros.

**Example 1:**

```
Input: s = "010"
Output: "001"
Explanation: Because there is just one '1', it must be in the last position. So the answer is "001".
```

**Example 2:**

```
Input: s = "0101"
Output: "1001"
Explanation: One of the '1's must be in the last position. The maximum number that can be made with the remaining digits is "100". So the answer is "1001".
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of `'0'` and `'1'`.
- `s` contains at least one `'1'`.

## Hints

- The binary representation of an odd number contains `'1'` in the least significant place.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string maximumOddBinaryNumber(string s) {
        
    }
};
```
