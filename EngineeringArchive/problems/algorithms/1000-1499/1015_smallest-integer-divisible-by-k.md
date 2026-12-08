---
id: "1015"
slug: "smallest-integer-divisible-by-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","pigeonhole-principle"]
ac_rate: 50.439178445714035
likes: 219
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-integer-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/smallest-integer-divisible-by-k/"
---

# 1015. 可被 K 整除的最小整数 / Smallest Integer Divisible by K

## 中文题目

给定正整数 `k` ，你需要找出可以被 `k` 整除的、仅包含数字 `1` 的最 **小** 正整数 `n` 的长度。

返回 `n` 的长度。如果不存在这样的 `n` ，就返回-1。

**注意：** `n` 可能不符合 64 位带符号整数。

**示例 1：**

```
输入：k = 1
输出：1
解释：最小的答案是 n = 1，其长度为 1。
```

**示例 2：**

```
输入：k = 2
输出：-1
解释：不存在可被 2 整除的正整数 n 。
```

**示例 3：**

```
输入：k = 3
输出：3
解释：最小的答案是 n = 111，其长度为 3。
```

**提示：**

- `1 <= k <= 105`

## English Statement

Given a positive integer `k`, you need to find the **length** of the **smallest** positive integer `n` such that `n` is divisible by `k`, and `n` only contains the digit `1`.

Return *the **length** of* `n`. If there is no such `n`, return -1.

**Note:** `n` may not fit in a 64-bit signed integer.

**Example 1:**

```
Input: k = 1
Output: 1
Explanation: The smallest answer is n = 1, which has length 1.
```

**Example 2:**

```
Input: k = 2
Output: -1
Explanation: There is no such positive integer n divisible by 2.
```

**Example 3:**

```
Input: k = 3
Output: 3
Explanation: The smallest answer is n = 111, which has length 3.
```

**Constraints:**

- `1 <= k <= 105`

## Hints

- 11111 = 1111 \* 10 + 1 We only need to store remainders modulo K.
- If we never get a remainder of 0, why would that happen, and how would we know that?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestRepunitDivByK(int k) {
        
    }
};
```
