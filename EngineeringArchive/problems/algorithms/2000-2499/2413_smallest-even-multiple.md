---
id: "2413"
slug: "smallest-even-multiple"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","number-theory"]
ac_rate: 81.86285864820795
likes: 180
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/smallest-even-multiple/"
leetcode_com_url: "https://leetcode.com/problems/smallest-even-multiple/"
---

# 2413. 最小偶倍数 / Smallest Even Multiple

## 中文题目

给你一个正整数 `n` ，返回 `2` 和 `n` 的最小公倍数（正整数）。

**示例 1：**

```
输入：n = 5
输出：10
解释：5 和 2 的最小公倍数是 10 。
```

**示例 2：**

```
输入：n = 6
输出：6
解释：6 和 2 的最小公倍数是 6 。注意数字会是它自身的倍数。
```

**提示：**

- `1 <= n <= 150`

## English Statement

Given a **positive** integer `n`, return *the smallest positive integer that is a multiple of **both*** `2` *and* `n`.

**Example 1:**

```
Input: n = 5
Output: 10
Explanation: The smallest multiple of both 5 and 2 is 10.
```

**Example 2:**

```
Input: n = 6
Output: 6
Explanation: The smallest multiple of both 6 and 2 is 6. Note that a number is a multiple of itself.
```

**Constraints:**

- `1 <= n <= 150`

## Hints

- A guaranteed way to find a multiple of 2 and n is to multiply them together. When is this the answer, and when is there a smaller answer?
- There is a smaller answer when n is even.

## Similar Questions

- [字符串的最大公因子](https://leetcode.cn/problems/greatest-common-divisor-of-strings/) (Easy)
- [三除数](https://leetcode.cn/problems/three-divisors/) (Easy)
- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)
- [温度转换](https://leetcode.cn/problems/convert-the-temperature/) (Easy)
- [分割圆的最少切割次数](https://leetcode.cn/problems/minimum-cuts-to-divide-a-circle/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestEvenMultiple(int n) {
        
    }
};
```
