---
id: "397"
slug: "integer-replacement"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","memoization","dynamic-programming"]
ac_rate: 42.412513026398564
likes: 340
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/integer-replacement/"
leetcode_com_url: "https://leetcode.com/problems/integer-replacement/"
---

# 397. 整数替换 / Integer Replacement

## 中文题目

给定一个正整数 `n` ，你可以做如下操作：

1. 如果 `n` 是偶数，则用 `n / 2`替换 `n` 。
2. 如果 `n` 是奇数，则可以用 `n + 1`或`n - 1`替换 `n` 。

返回 `n` 变为 `1` 所需的 *最小替换次数* 。

**示例 1：**

```
输入：n = 8
输出：3
解释：8 -> 4 -> 2 -> 1
```

**示例 2：**

```
输入：n = 7
输出：4
解释：7 -> 8 -> 4 -> 2 -> 1
或 7 -> 6 -> 3 -> 2 -> 1
```

**示例 3：**

```
输入：n = 4
输出：2
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

Given a positive integer `n`, you can apply one of the following operations:

1. If `n` is even, replace `n` with `n / 2`.
2. If `n` is odd, replace `n` with either `n + 1` or `n - 1`.

Return *the minimum number of operations needed for* `n` *to become* `1`.

**Example 1:**

```
Input: n = 8
Output: 3
Explanation: 8 -> 4 -> 2 -> 1
```

**Example 2:**

```
Input: n = 7
Output: 4
Explanation: 7 -> 8 -> 4 -> 2 -> 1
or 7 -> 6 -> 3 -> 2 -> 1
```

**Example 3:**

```
Input: n = 4
Output: 2
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def integerReplacement(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int integerReplacement(int n) {
        
    }
};
```
