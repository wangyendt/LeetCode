---
id: "338"
slug: "counting-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","dynamic-programming"]
ac_rate: 78.8936742576082
likes: 1448
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/counting-bits/"
leetcode_com_url: "https://leetcode.com/problems/counting-bits/"
---

# 338. 比特位计数 / Counting Bits

## 中文题目

给你一个整数 `n` ，对于 `0 <= i <= n` 中的每个 `i` ，计算其二进制表示中 **`1` 的个数** ，返回一个长度为 `n + 1` 的数组 `ans` 作为答案。

不要使用内置函数来解决（例如，C++ 中的 `__builtin_popcount`）。

**示例 1：**

```
输入：n = 2
输出：[0,1,1]
解释：
0 --> 0
1 --> 1
2 --> 10
```

**示例 2：**

```
输入：n = 5
输出：[0,1,1,2,1,2]
解释：
0 --> 0
1 --> 1
2 --> 10
3 --> 11
4 --> 100
5 --> 101
```

**提示：**

- `0 <= n <= 105`

**进阶：**

- 很容易就能实现时间复杂度为 `O(n log n)` 的解决方案，你可以在线性时间复杂度 `O(n)` 内用一趟扫描解决此问题吗？

## English Statement

Given an integer `n`, return *an array* `ans` *of length* `n + 1` *such that for each* `i` (`0 <= i <= n`)*,* `ans[i]` *is the **number of*** `1`***'s** in the binary representation of* `i`.

Do not solve it with built-in functions (i.e., like `__builtin_popcount` in C++).

**Example 1:**

```
Input: n = 2
Output: [0,1,1]
Explanation:
0 --> 0
1 --> 1
2 --> 10
```

**Example 2:**

```
Input: n = 5
Output: [0,1,1,2,1,2]
Explanation:
0 --> 0
1 --> 1
2 --> 10
3 --> 11
4 --> 100
5 --> 101
```

**Constraints:**

- `0 <= n <= 105`

**Follow up:**

- It is very easy to come up with a solution with a runtime of `O(n log n)`. Can you do it in linear time `O(n)` and possibly in a single pass?

## Hints

- You should make use of what you have produced already.
- Divide the numbers in ranges like \[2-3\], \[4-7\], \[8-15\] and so on. And try to generate new range from previous.
- Or does the odd/even status of the number help you in calculating the number of 1s?

## Similar Questions

- [位1的个数](https://leetcode.cn/problems/number-of-1-bits/) (Easy)
- [计算 K 置位下标对应元素的和](https://leetcode.cn/problems/sum-of-values-at-indices-with-k-set-bits/) (Easy)
- [找出数组中的 K-or 值](https://leetcode.cn/problems/find-the-k-or-of-an-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countBits(self, n: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countBits(int n) {
        
    }
};
```
