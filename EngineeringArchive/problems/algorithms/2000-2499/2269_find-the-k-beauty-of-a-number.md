---
id: "2269"
slug: "find-the-k-beauty-of-a-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","sliding-window"]
ac_rate: 68.23419633864566
likes: 70
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-k-beauty-of-a-number/"
leetcode_com_url: "https://leetcode.com/problems/find-the-k-beauty-of-a-number/"
---

# 2269. 找到一个数字的 K 美丽值 / Find the K-Beauty of a Number

## 中文题目

一个整数 `num` 的 **k** 美丽值定义为 `num` 中符合以下条件的 **子字符串** 数目：

- 子字符串长度为 `k` 。
- 子字符串能整除 `num` 。

给你整数 `num` 和 `k` ，请你返回 `num` 的 k 美丽值。

注意：

- 允许有 **前缀** **0** 。
- `0` 不能整除任何值。

一个 **子字符串** 是一个字符串里的连续一段字符序列。

**示例 1：**

```
输入：num = 240, k = 2
输出：2
解释：以下是 num 里长度为 k 的子字符串：
- "240" 中的 "24" ：24 能整除 240 。
- "240" 中的 "40" ：40 能整除 240 。
所以，k 美丽值为 2 。
```

**示例 2：**

```
输入：num = 430043, k = 2
输出：2
解释：以下是 num 里长度为 k 的子字符串：
- "430043" 中的 "43" ：43 能整除 430043 。
- "430043" 中的 "30" ：30 不能整除 430043 。
- "430043" 中的 "00" ：0 不能整除 430043 。
- "430043" 中的 "04" ：4 不能整除 430043 。
- "430043" 中的 "43" ：43 能整除 430043 。
所以，k 美丽值为 2 。
```

**提示：**

- `1 <= num <= 109`
- `1 <= k <= num.length` （将 `num` 视为字符串）

## English Statement

The **k-beauty** of an integer `num` is defined as the number of **substrings** of `num` when it is read as a string that meet the following conditions:

- It has a length of `k`.
- It is a divisor of `num`.

Given integers `num` and `k`, return *the k-beauty of* `num`.

Note:

- **Leading zeros** are allowed.
- `0` is not a divisor of any value.

A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: num = 240, k = 2
Output: 2
Explanation: The following are the substrings of num of length k:
- "24" from "240": 24 is a divisor of 240.
- "40" from "240": 40 is a divisor of 240.
Therefore, the k-beauty is 2.
```

**Example 2:**

```
Input: num = 430043, k = 2
Output: 2
Explanation: The following are the substrings of num of length k:
- "43" from "430043": 43 is a divisor of 430043.
- "30" from "430043": 30 is not a divisor of 430043.
- "00" from "430043": 0 is not a divisor of 430043.
- "04" from "430043": 4 is not a divisor of 430043.
- "43" from "430043": 43 is a divisor of 430043.
Therefore, the k-beauty is 2.
```

**Constraints:**

- `1 <= num <= 109`
- `1 <= k <= num.length` (taking `num` as a string)

## Hints

- We should check all the substrings of num with a length of k and see if it is a divisor of num.
- We can more easily obtain the substrings by converting num into a string and converting back to an integer to check for divisibility.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int divisorSubstrings(int num, int k) {
        
    }
};
```
