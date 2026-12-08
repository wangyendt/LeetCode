---
id: "2081"
slug: "sum-of-k-mirror-numbers"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 57.71321371879359
likes: 58
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-k-mirror-numbers/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-k-mirror-numbers/"
---

# 2081. k 镜像数字的和 / Sum of k-Mirror Numbers

## 中文题目

一个 **k 镜像数字** 指的是一个在十进制和 k 进制下从前往后读和从后往前读都一样的 **没有前导 0** 的 **正** 整数。

- 比方说，`9` 是一个 2 镜像数字。`9` 在十进制下为 `9` ，二进制下为 `1001` ，两者从前往后读和从后往前读都一样。
- 相反地，`4` 不是一个 2 镜像数字。`4` 在二进制下为 `100` ，从前往后和从后往前读不相同。

给你进制 `k` 和一个数字 `n` ，请你返回 k 镜像数字中 **最小** 的 `n` 个数 **之和** 。

**示例 1：**

```
输入：k = 2, n = 5
输出：25
解释：
最小的 5 个 2 镜像数字和它们的二进制表示如下：
  十进制       二进制
    1          1
    3          11
    5          101
    7          111
    9          1001
它们的和为 1 + 3 + 5 + 7 + 9 = 25 。
```

**示例 2：**

```
输入：k = 3, n = 7
输出：499
解释：
7 个最小的 3 镜像数字和它们的三进制表示如下：
  十进制       三进制
    1          1
    2          2
    4          11
    8          22
    121        11111
    151        12121
    212        21212
它们的和为 1 + 2 + 4 + 8 + 121 + 151 + 212 = 499 。
```

**示例 3：**

```
输入：k = 7, n = 17
输出：20379000
解释：17 个最小的 7 镜像数字分别为：
1, 2, 3, 4, 5, 6, 8, 121, 171, 242, 292, 16561, 65656, 2137312, 4602064, 6597956, 6958596
```

**提示：**

- `2 <= k <= 9`
- `1 <= n <= 30`

## English Statement

A **k-mirror number** is a **positive** integer **without leading zeros** that reads the same both forward and backward in base-10 **as well as** in base-k.

- For example, `9` is a 2-mirror number. The representation of `9` in base-10 and base-2 are `9` and `1001` respectively, which read the same both forward and backward.
- On the contrary, `4` is not a 2-mirror number. The representation of `4` in base-2 is `100`, which does not read the same both forward and backward.

Given the base `k` and the number `n`, return *the **sum** of the* `n` ***smallest** k-mirror numbers*.

**Example 1:**

```
Input: k = 2, n = 5
Output: 25
Explanation:
The 5 smallest 2-mirror numbers and their representations in base-2 are listed as follows:
  base-10    base-2
    1          1
    3          11
    5          101
    7          111
    9          1001
Their sum = 1 + 3 + 5 + 7 + 9 = 25. 
```

**Example 2:**

```
Input: k = 3, n = 7
Output: 499
Explanation:
The 7 smallest 3-mirror numbers are and their representations in base-3 are listed as follows:
  base-10    base-3
    1          1
    2          2
    4          11
    8          22
    121        11111
    151        12121
    212        21212
Their sum = 1 + 2 + 4 + 8 + 121 + 151 + 212 = 499.
```

**Example 3:**

```
Input: k = 7, n = 17
Output: 20379000
Explanation: The 17 smallest 7-mirror numbers are:
1, 2, 3, 4, 5, 6, 8, 121, 171, 242, 292, 16561, 65656, 2137312, 4602064, 6597956, 6958596
```

**Constraints:**

- `2 <= k <= 9`
- `1 <= n <= 30`

## Hints

- Since we need to reduce search space, instead of checking if every number is a palindrome in base-10, can we try to "generate" the palindromic numbers?
- If you are provided with a d digit number, how can you generate a palindrome with 2\*d or 2\*d - 1 digit?
- Try brute-forcing and checking if the palindrome you generated is a "k-Mirror" number.

## Similar Questions

- [中心对称数 II](https://leetcode.cn/problems/strobogrammatic-number-ii/) (Medium)
- [回文质数](https://leetcode.cn/problems/prime-palindrome/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kMirror(self, k: int, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long kMirror(int k, int n) {
        
    }
};
```
