---
id: "476"
slug: "number-complement"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 68.818559673176
likes: 383
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-complement/"
leetcode_com_url: "https://leetcode.com/problems/number-complement/"
---

# 476. 数字的补数 / Number Complement

## 中文题目

对整数的二进制表示取反（`0` 变 `1` ，`1` 变 `0`）后，再转换为十进制表示，可以得到这个整数的补数。

- 例如，整数 `5` 的二进制表示是 `"101"` ，取反后得到 `"010"` ，再转回十进制表示得到补数 `2` 。

给你一个整数 `num` ，输出它的补数。

**示例 1：**

```
输入：num = 5
输出：2
解释：5 的二进制表示为 101（没有前导零位），其补数为 010。所以你需要输出 2 。
```

**示例 2：**

```
输入：num = 1
输出：0
解释：1 的二进制表示为 1（没有前导零位），其补数为 0。所以你需要输出 0 。
```

**提示：**

- `1 <= num < 231`

**注意：**本题与 1009 [https://leetcode.cn/problems/complement-of-base-10-integer/](https://leetcode.cn/problems/complement-of-base-10-integer/) 相同

## English Statement

The **complement** of an integer is the integer you get when you flip all the `0`'s to `1`'s and all the `1`'s to `0`'s in its binary representation.

- For example, The integer `5` is `"101"` in binary and its **complement** is `"010"` which is the integer `2`.

Given an integer `num`, return *its complement*.

**Example 1:**

```
Input: num = 5
Output: 2
Explanation: The binary representation of 5 is 101 (no leading zero bits), and its complement is 010. So you need to output 2.
```

**Example 2:**

```
Input: num = 1
Output: 0
Explanation: The binary representation of 1 is 1 (no leading zero bits), and its complement is 0. So you need to output 0.
```

**Constraints:**

- `1 <= num < 231`

**Note:** This question is the same as 1009: [https://leetcode.com/problems/complement-of-base-10-integer/](https://leetcode.com/problems/complement-of-base-10-integer/)

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findComplement(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findComplement(int num) {
        
    }
};
```
