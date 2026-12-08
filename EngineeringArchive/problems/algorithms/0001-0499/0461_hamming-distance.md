---
id: "461"
slug: "hamming-distance"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation"]
ac_rate: 82.12382959378142
likes: 791
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/hamming-distance/"
leetcode_com_url: "https://leetcode.com/problems/hamming-distance/"
---

# 461. 汉明距离 / Hamming Distance

## 中文题目

两个整数之间的 [汉明距离](https://baike.baidu.com/item/%E6%B1%89%E6%98%8E%E8%B7%9D%E7%A6%BB) 指的是这两个数字对应二进制位不同的位置的数目。

给你两个整数 `x` 和 `y`，计算并返回它们之间的汉明距离。

**示例 1：**

```
输入：x = 1, y = 4
输出：2
解释：
1   (0 0 0 1)
4   (0 1 0 0)
       ↑   ↑
上面的箭头指出了对应二进制位不同的位置。
```

**示例 2：**

```
输入：x = 3, y = 1
输出：1
```

**提示：**

- `0 <= x, y <= 231 - 1`

**注意：**本题与 [2220. 转换数字的最少位翻转次数](https://leetcode.cn/problems/minimum-bit-flips-to-convert-number/) 相同。

## English Statement

The [Hamming distance](https://en.wikipedia.org/wiki/Hamming_distance) between two integers is the number of positions at which the corresponding bits are different.

Given two integers `x` and `y`, return *the **Hamming distance** between them*.

**Example 1:**

```
Input: x = 1, y = 4
Output: 2
Explanation:
1   (0 0 0 1)
4   (0 1 0 0)
       ↑   ↑
The above arrows point to positions where the corresponding bits are different.
```

**Example 2:**

```
Input: x = 3, y = 1
Output: 1
```

**Constraints:**

- `0 <= x, y <= 231 - 1`

**Note:** This question is the same as [2220: Minimum Bit Flips to Convert Number.](https://leetcode.com/problems/minimum-bit-flips-to-convert-number/description/)

## Hints

_No hints available._

## Similar Questions

- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)
- [汉明距离总和](https://leetcode.cn/problems/total-hamming-distance/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int hammingDistance(int x, int y) {
        
    }
};
```
