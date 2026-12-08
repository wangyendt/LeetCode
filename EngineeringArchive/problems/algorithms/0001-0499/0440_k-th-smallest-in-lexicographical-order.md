---
id: "440"
slug: "k-th-smallest-in-lexicographical-order"
difficulty: "Hard"
category: "Algorithms"
tags: ["trie"]
ac_rate: 43.20139748528053
likes: 661
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-th-smallest-in-lexicographical-order/"
leetcode_com_url: "https://leetcode.com/problems/k-th-smallest-in-lexicographical-order/"
---

# 440. 字典序的第K小数字 / K-th Smallest in Lexicographical Order

## 中文题目

给定整数 `n` 和 `k`，返回 `[1, n]` 中字典序第 `k` 小的数字。

**示例 1:**

```
输入: n = 13, k = 2
输出: 10
解释: 字典序的排列是 [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]，所以第二小的数字是 10。
```

**示例 2:**

```
输入: n = 1, k = 1
输出: 1
```

**提示:**

- `1 <= k <= n <= 109`

## English Statement

Given two integers `n` and `k`, return *the* `kth` *lexicographically smallest integer in the range* `[1, n]`.

**Example 1:**

```
Input: n = 13, k = 2
Output: 10
Explanation: The lexicographical order is [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9], so the second smallest number is 10.
```

**Example 2:**

```
Input: n = 1, k = 1
Output: 1
```

**Constraints:**

- `1 <= k <= n <= 109`

## Hints

_No hints available._

## Similar Questions

- [统计特殊整数](https://leetcode.cn/problems/count-special-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findKthNumber(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findKthNumber(int n, int k) {
        
    }
};
```
