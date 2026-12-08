---
id: "1529"
slug: "minimum-suffix-flips"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string"]
ac_rate: 72.53350707371557
likes: 71
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-suffix-flips/"
leetcode_com_url: "https://leetcode.com/problems/minimum-suffix-flips/"
---

# 1529. 最少的后缀翻转次数 / Minimum Suffix Flips

## 中文题目

给你一个长度为 `n` 、下标从 **0** 开始的二进制字符串 `target` 。你自己有另一个长度为 `n` 的二进制字符串 `s` ，最初每一位上都是 0 。你想要让 `s` 和 `target` 相等。

在一步操作，你可以选择下标 `i`（`0 <= i < n`）并翻转在 **闭区间** `[i, n - 1]` 内的所有位。翻转意味着 `'0'` 变为 `'1'` ，而 `'1'` 变为 `'0'` 。

返回使 `s` 与 `target` 相等需要的最少翻转次数。

**示例 1：**

```
输入：target = "10111"
输出：3
解释：最初，s = "00000" 。
选择下标 i = 2: "00000" -> "00111"
选择下标 i = 0: "00111" -> "11000"
选择下标 i = 1: "11000" -> "10111"
要达成目标，需要至少 3 次翻转。
```

**示例 2：**

```
输入：target = "101"
输出：3
解释：最初，s = "000" 。
选择下标 i = 0: "000" -> "111"
选择下标 i = 1: "111" -> "100"
选择下标 i = 2: "100" -> "101"
要达成目标，需要至少 3 次翻转。
```

**示例 3：**

```
输入：target = "00000"
输出：0
解释：由于 s 已经等于目标，所以不需要任何操作
```

**提示：**

- `n == target.length`
- `1 <= n <= 105`
- `target[i]` 为 `'0'` 或 `'1'`

## English Statement

You are given a **0-indexed** binary string `target` of length `n`. You have another binary string `s` of length `n` that is initially set to all zeros. You want to make `s` equal to `target`.

In one operation, you can pick an index `i` where `0 <= i < n` and flip all bits in the **inclusive** range `[i, n - 1]`. Flip means changing `'0'` to `'1'` and `'1'` to `'0'`.

Return *the minimum number of operations needed to make* `s` *equal to* `target`.

**Example 1:**

```
Input: target = "10111"
Output: 3
Explanation: Initially, s = "00000".
Choose index i = 2: "00000" -> "00111"
Choose index i = 0: "00111" -> "11000"
Choose index i = 1: "11000" -> "10111"
We need at least 3 flip operations to form target.
```

**Example 2:**

```
Input: target = "101"
Output: 3
Explanation: Initially, s = "000".
Choose index i = 0: "000" -> "111"
Choose index i = 1: "111" -> "100"
Choose index i = 2: "100" -> "101"
We need at least 3 flip operations to form target.
```

**Example 3:**

```
Input: target = "00000"
Output: 0
Explanation: We do not need any operations since the initial s already equals target.
```

**Constraints:**

- `n == target.length`
- `1 <= n <= 105`
- `target[i]` is either `'0'` or `'1'`.

## Hints

- Consider a strategy where the choice of bulb with number i is increasing. In such a strategy, you no longer need to worry about bulbs that have been set to the left.

## Similar Questions

- [使二进制数组全部等于 1 的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minFlips(self, target: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlips(string target) {
        
    }
};
```
