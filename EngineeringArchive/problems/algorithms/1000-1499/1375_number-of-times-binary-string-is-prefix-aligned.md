---
id: "1375"
slug: "number-of-times-binary-string-is-prefix-aligned"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 68.34041023567208
likes: 145
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-times-binary-string-is-prefix-aligned/"
leetcode_com_url: "https://leetcode.com/problems/number-of-times-binary-string-is-prefix-aligned/"
---

# 1375. 二进制字符串前缀一致的次数 / Number of Times Binary String Is Prefix-Aligned

## 中文题目

给你一个长度为 `n` 、下标从 **1** 开始的二进制字符串，所有位最开始都是 `0` 。我们会按步翻转该二进制字符串的所有位（即，将 `0` 变为 `1`）。

给你一个下标从 **1** 开始的整数数组 `flips` ，其中 `flips[i]` 表示对应下标 `i` 的位将会在第 `i` 步翻转。

二进制字符串 **前缀一致** 需满足：在第 `i` 步之后，在 **闭** 区间 `[1, i]` 内的所有位都是 1 ，而其他位都是 0 。

返回二进制字符串在翻转过程中 **前缀一致** 的次数。

**示例 1：**

```
输入：flips = [3,2,4,1,5]
输出：2
解释：二进制字符串最开始是 "00000" 。
执行第 1 步：字符串变为 "00100" ，不属于前缀一致的情况。
执行第 2 步：字符串变为 "01100" ，不属于前缀一致的情况。
执行第 3 步：字符串变为 "01110" ，不属于前缀一致的情况。
执行第 4 步：字符串变为 "11110" ，属于前缀一致的情况。
执行第 5 步：字符串变为 "11111" ，属于前缀一致的情况。
在翻转过程中，前缀一致的次数为 2 ，所以返回 2 。
```

**示例 2：**

```
输入：flips = [4,1,2,3]
输出：1
解释：二进制字符串最开始是 "0000" 。
执行第 1 步：字符串变为 "0001" ，不属于前缀一致的情况。
执行第 2 步：字符串变为 "1001" ，不属于前缀一致的情况。
执行第 3 步：字符串变为 "1101" ，不属于前缀一致的情况。
执行第 4 步：字符串变为 "1111" ，属于前缀一致的情况。
在翻转过程中，前缀一致的次数为 1 ，所以返回 1 。
```

**提示：**

- `n == flips.length`
- `1 <= n <= 5 * 104`
- `flips` 是范围 `[1, n]` 中所有整数构成的一个排列

## English Statement

You have a **1-indexed** binary string of length `n` where all the bits are `0` initially. We will flip all the bits of this binary string (i.e., change them from `0` to `1`) one by one. You are given a **1-indexed** integer array `flips` where `flips[i]` indicates that the bit at index `flips[i]` will be flipped in the `ith` step.

A binary string is **prefix-aligned** if, after the `ith` step, all the bits in the **inclusive** range `[1, i]` are ones and all the other bits are zeros.

Return *the number of times the binary string is **prefix-aligned** during the flipping process*.

**Example 1:**

```
Input: flips = [3,2,4,1,5]
Output: 2
Explanation: The binary string is initially "00000".
After applying step 1: The string becomes "00100", which is not prefix-aligned.
After applying step 2: The string becomes "01100", which is not prefix-aligned.
After applying step 3: The string becomes "01110", which is not prefix-aligned.
After applying step 4: The string becomes "11110", which is prefix-aligned.
After applying step 5: The string becomes "11111", which is prefix-aligned.
We can see that the string was prefix-aligned 2 times, so we return 2.
```

**Example 2:**

```
Input: flips = [4,1,2,3]
Output: 1
Explanation: The binary string is initially "0000".
After applying step 1: The string becomes "0001", which is not prefix-aligned.
After applying step 2: The string becomes "1001", which is not prefix-aligned.
After applying step 3: The string becomes "1101", which is not prefix-aligned.
After applying step 4: The string becomes "1111", which is prefix-aligned.
We can see that the string was prefix-aligned 1 time, so we return 1.
```

**Constraints:**

- `n == flips.length`
- `1 <= n <= 5 * 104`
- `flips` is a permutation of the integers in the range `[1, n]`.

## Hints

- If in the step x all bulb shines then bulbs 1,2,3,..,x should shines too.

## Similar Questions

- [灯泡开关](https://leetcode.cn/problems/bulb-switcher/) (Medium)
- [灯泡开关 Ⅱ](https://leetcode.cn/problems/bulb-switcher-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numTimesAllBlue(self, flips: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numTimesAllBlue(vector<int>& flips) {
        
    }
};
```
