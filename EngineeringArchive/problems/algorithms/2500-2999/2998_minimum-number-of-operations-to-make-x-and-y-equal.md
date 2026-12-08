---
id: "2998"
slug: "minimum-number-of-operations-to-make-x-and-y-equal"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","memoization","dynamic-programming"]
ac_rate: 51.4027378739226
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-make-x-and-y-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-make-x-and-y-equal/"
---

# 2998. 使 X 和 Y 相等的最少操作次数 / Minimum Number of Operations to Make X and Y Equal

## 中文题目

给你两个正整数 `x` 和 `y` 。

一次操作中，你可以执行以下四种操作之一：

1. 如果 `x` 是 `11` 的倍数，将 `x` 除以 `11` 。
2. 如果 `x` 是 `5` 的倍数，将 `x` 除以 `5` 。
3. 将 `x` 减 `1` 。
4. 将 `x` 加 `1` 。

请你返回让 `x` 和 `y` 相等的 **最少** 操作次数。

**示例 1：**

```
输入：x = 26, y = 1
输出：3
解释：我们可以通过以下操作将 26 变为 1 ：
1. 将 x 减 1
2. 将 x 除以 5
3. 将 x 除以 5
将 26 变为 1 最少需要 3 次操作。
```

**示例 2：**

```
输入：x = 54, y = 2
输出：4
解释：我们可以通过以下操作将 54 变为 2 ：
1. 将 x 加 1
2. 将 x 除以 11
3. 将 x 除以 5
4. 将 x 加 1
将 54 变为 2 最少需要 4 次操作。
```

**示例 3：**

```
输入：x = 25, y = 30
输出：5
解释：我们可以通过以下操作将 25 变为 30 ：
1. 将 x 加 1
2. 将 x 加 1
3. 将 x 加 1
4. 将 x 加 1
5. 将 x 加 1
将 25 变为 30 最少需要 5 次操作。
```

**提示：**

- `1 <= x, y <= 104`

## English Statement

You are given two positive integers `x` and `y`.

In one operation, you can do one of the four following operations:

1. Divide `x` by `11` if `x` is a multiple of `11`.
2. Divide `x` by `5` if `x` is a multiple of `5`.
3. Decrement `x` by `1`.
4. Increment `x` by `1`.

Return *the **minimum** number of operations required to make*  `x` *and* `y` equal.

**Example 1:**

```
Input: x = 26, y = 1
Output: 3
Explanation: We can make 26 equal to 1 by applying the following operations: 
1. Decrement x by 1
2. Divide x by 5
3. Divide x by 5
It can be shown that 3 is the minimum number of operations required to make 26 equal to 1.
```

**Example 2:**

```
Input: x = 54, y = 2
Output: 4
Explanation: We can make 54 equal to 2 by applying the following operations: 
1. Increment x by 1
2. Divide x by 11 
3. Divide x by 5
4. Increment x by 1
It can be shown that 4 is the minimum number of operations required to make 54 equal to 2.
```

**Example 3:**

```
Input: x = 25, y = 30
Output: 5
Explanation: We can make 25 equal to 30 by applying the following operations: 
1. Increment x by 1
2. Increment x by 1
3. Increment x by 1
4. Increment x by 1
5. Increment x by 1
It can be shown that 5 is the minimum number of operations required to make 25 equal to 30.
```

**Constraints:**

- `1 <= x, y <= 104`

## Hints

- The only way to make `x` larger is to increase it by `1` so if `y >= x` the answer is `y - x`.
- For `y < x`, `x - y` is always a candidate answer since we can repeatedly decrease `x` by one to reach `y`.
- We can also increase `x` and then use the division operations. For example, if `x = 10` and `y = 1`, we can increment `x` by `1` then divide it by `11`.
- Find an upper bound `U` on the maximum value of `x` we will reach an optimal solution. Since all values of `x` will be in the range `[1, U]`, we can use BFS to find the answer.
- One possible upper bound on `x` is ` U = x + (x - y)  `. To reach any number strictly greater than `U` from `x`, we will need more than `x - y` operations which is not optimal since we can always reach `y` in `x - y` operations.

## Similar Questions

- [最短的桥](https://leetcode.cn/problems/shortest-bridge/) (Medium)
- [将石头分散到网格图的最少移动次数](https://leetcode.cn/problems/minimum-moves-to-spread-stones-over-grid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumOperationsToMakeEqual(self, x: int, y: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperationsToMakeEqual(int x, int y) {
        
    }
};
```
