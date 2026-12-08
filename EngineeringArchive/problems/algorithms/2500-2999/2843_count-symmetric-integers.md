---
id: "2843"
slug: "count-symmetric-integers"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 77.30072606222642
likes: 51
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-symmetric-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-symmetric-integers/"
---

# 2843. 统计对称整数的数目 /   Count Symmetric Integers

## 中文题目

给你两个正整数 `low` 和 `high` 。

对于一个由 `2 * n` 位数字组成的整数 `x` ，如果其前 `n` 位数字之和与后 `n` 位数字之和相等，则认为这个数字是一个对称整数。

返回在 `[low, high]` 范围内的 **对称整数的数目** 。

**示例 1：**

```
输入：low = 1, high = 100
输出：9
解释：在 1 到 100 范围内共有 9 个对称整数：11、22、33、44、55、66、77、88 和 99 。
```

**示例 2：**

```
输入：low = 1200, high = 1230
输出：4
解释：在 1200 到 1230 范围内共有 4 个对称整数：1203、1212、1221 和 1230 。
```

**提示：**

- `1 <= low <= high <= 104`

## English Statement

You are given two positive integers `low` and `high`.

An integer `x` consisting of `2 * n` digits is **symmetric** if the sum of the first `n` digits of `x` is equal to the sum of the last `n` digits of `x`. Numbers with an odd number of digits are never symmetric.

Return *the **number of symmetric** integers in the range* `[low, high]`.

**Example 1:**

```
Input: low = 1, high = 100
Output: 9
Explanation: There are 9 symmetric integers between 1 and 100: 11, 22, 33, 44, 55, 66, 77, 88, and 99.
```

**Example 2:**

```
Input: low = 1200, high = 1230
Output: 4
Explanation: There are 4 symmetric integers between 1200 and 1230: 1203, 1212, 1221, and 1230.
```

**Constraints:**

- `1 <= low <= high <= 104`

## Hints

- Iterate over all numbers from `low` to `high`
- Convert each number to a string and compare the sum of the first half with that of the second.

## Similar Questions

- [回文数](https://leetcode.cn/problems/palindrome-number/) (Easy)
- [K 进制表示下的各位数字总和](https://leetcode.cn/problems/sum-of-digits-in-base-k/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSymmetricIntegers(int low, int high) {
        
    }
};
```
