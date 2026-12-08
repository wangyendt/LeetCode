---
id: "231"
slug: "power-of-two"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","recursion","math"]
ac_rate: 49.83903069390779
likes: 829
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/power-of-two/"
leetcode_com_url: "https://leetcode.com/problems/power-of-two/"
---

# 231. 2 的幂 / Power of Two

## 中文题目

给你一个整数 `n`，请你判断该整数是否是 2 的幂次方。如果是，返回 `true` ；否则，返回 `false` 。

如果存在一个整数 `x` 使得 `n == 2x` ，则认为 `n` 是 2 的幂次方。

**示例 1：**

```
输入：n = 1
输出：true
解释：20 = 1
```

**示例 2：**

```
输入：n = 16
输出：true
解释：24 = 16
```

**示例 3：**

```
输入：n = 3
输出：false
```

**提示：**

- `-231 <= n <= 231 - 1`

**进阶：**你能够不使用循环/递归解决此问题吗？

## English Statement

Given an integer `n`, return *`true` if it is a power of two. Otherwise, return `false`*.

An integer `n` is a power of two, if there exists an integer `x` such that `n == 2x`.

**Example 1:**

```
Input: n = 1
Output: true
Explanation: 20 = 1
```

**Example 2:**

```
Input: n = 16
Output: true
Explanation: 24 = 16
```

**Example 3:**

```
Input: n = 3
Output: false
```

**Constraints:**

- `-231 <= n <= 231 - 1`

**Follow up:** Could you solve it without loops/recursion?

## Hints

_No hints available._

## Similar Questions

- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)
- [3 的幂](https://leetcode.cn/problems/power-of-three/) (Easy)
- [4的幂](https://leetcode.cn/problems/power-of-four/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPowerOfTwo(int n) {
        
    }
};
```
