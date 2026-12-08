---
id: "483"
slug: "smallest-good-base"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 58.719995713673384
likes: 175
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-good-base/"
leetcode_com_url: "https://leetcode.com/problems/smallest-good-base/"
---

# 483. 最小好进制 / Smallest Good Base

## 中文题目

以字符串的形式给出 `n` , 以字符串的形式返回 *`n` 的最小 **好进制***  。

如果 `n` 的 `k(k>=2)` 进制数的所有数位全为1，则称 `k(k>=2)` 是 `n` 的一个 **好进制** 。

**示例 1：**

```
输入：n = "13"
输出："3"
解释：13 的 3 进制是 111。
```

**示例 2：**

```
输入：n = "4681"
输出："8"
解释：4681 的 8 进制是 11111。
```

**示例 3：**

```
输入：n = "1000000000000000000"
输出："999999999999999999"
解释：1000000000000000000 的 999999999999999999 进制是 11。
```

**提示：**

- `n` 的取值范围是 `[3, 1018]`
- `n` 没有前导 0

## English Statement

Given an integer `n` represented as a string, return *the smallest **good base** of* `n`.

We call `k >= 2` a **good base** of `n`, if all digits of `n` base `k` are `1`'s.

**Example 1:**

```
Input: n = "13"
Output: "3"
Explanation: 13 base 3 is 111.
```

**Example 2:**

```
Input: n = "4681"
Output: "8"
Explanation: 4681 base 8 is 11111.
```

**Example 3:**

```
Input: n = "1000000000000000000"
Output: "999999999999999999"
Explanation: 1000000000000000000 base 999999999999999999 is 11.
```

**Constraints:**

- `n` is an integer in the range `[3, 1018]`.
- `n` does not contain any leading zeros.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestGoodBase(self, n: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestGoodBase(string n) {
        
    }
};
```
