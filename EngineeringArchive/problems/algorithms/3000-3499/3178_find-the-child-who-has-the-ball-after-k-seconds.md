---
id: "3178"
slug: "find-the-child-who-has-the-ball-after-k-seconds"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 69.34493035703424
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-child-who-has-the-ball-after-k-seconds/"
leetcode_com_url: "https://leetcode.com/problems/find-the-child-who-has-the-ball-after-k-seconds/"
---

# 3178. 找出 K 秒后拿着球的孩子 / Find the Child Who Has the Ball After K Seconds

## 中文题目

给你两个 **正整数** `n` 和 `k`。有 `n` 个编号从 `0` 到 `n - 1` 的孩子按顺序从左到右站成一队。

最初，编号为 0 的孩子拿着一个球，并且向右传球。每过一秒，拿着球的孩子就会将球传给他旁边的孩子。一旦球到达队列的 **任一端** ，即编号为 0 的孩子或编号为 `n - 1` 的孩子处，传球方向就会 **反转** 。

返回 `k` 秒后接到球的孩子的编号。

**示例 1：**

**输入：**n = 3, k = 5

**输出：**1

**解释：**

| 经过的时间 | 孩子队列 |
| --- | --- |
| `0` | `[0, 1, 2]` |
| `1` | `[0, 1, 2]` |
| `2` | `[0, 1, 2]` |
| `3` | `[0, 1, 2]` |
| `4` | `[0, 1, 2]` |
| `5` | `[0, 1, 2]` |

**示例 2：**

**输入：**n = 5, k = 6

**输出：**2

**解释：**

| 经过的时间 | 孩子队列 |
| --- | --- |
| `0` | `[0, 1, 2, 3, 4]` |
| `1` | `[0, 1, 2, 3, 4]` |
| `2` | `[0, 1, 2, 3, 4]` |
| `3` | `[0, 1, 2, 3, 4]` |
| `4` | `[0, 1, 2, 3, 4]` |
| `5` | `[0, 1, 2, 3, 4]` |
| `6` | `[0, 1, 2, 3, 4]` |

**示例 3：**

**输入：**n = 4, k = 2

**输出：**2

**解释：**

| 经过的时间 | 孩子队列 |
| --- | --- |
| `0` | `[0, 1, 2, 3]` |
| `1` | `[0, 1, 2, 3]` |
| `2` | `[0, 1, 2, 3]` |

**提示：**

- `2 <= n <= 50`
- `1 <= k <= 50`

**注意：**此问题与 [2582. 递枕头](https://leetcode.cn/problems/pass-the-pillow/) 一致。

## English Statement

You are given two **positive** integers `n` and `k`. There are `n` children numbered from `0` to `n - 1` standing in a queue *in order* from left to right.

Initially, child 0 holds a ball and the direction of passing the ball is towards the right direction. After each second, the child holding the ball passes it to the child next to them. Once the ball reaches **either** end of the line, i.e. child 0 or child `n - 1`, the direction of passing is **reversed**.

Return the number of the child who receives the ball after `k` seconds.

**Example 1:**

**Input:** n = 3, k = 5

**Output:** 1

**Explanation:**

| Time elapsed | Children |
| --- | --- |
| `0` | `[0, 1, 2]` |
| `1` | `[0, 1, 2]` |
| `2` | `[0, 1, 2]` |
| `3` | `[0, 1, 2]` |
| `4` | `[0, 1, 2]` |
| `5` | `[0, 1, 2]` |

**Example 2:**

**Input:** n = 5, k = 6

**Output:** 2

**Explanation:**

| Time elapsed | Children |
| --- | --- |
| `0` | `[0, 1, 2, 3, 4]` |
| `1` | `[0, 1, 2, 3, 4]` |
| `2` | `[0, 1, 2, 3, 4]` |
| `3` | `[0, 1, 2, 3, 4]` |
| `4` | `[0, 1, 2, 3, 4]` |
| `5` | `[0, 1, 2, 3, 4]` |
| `6` | `[0, 1, 2, 3, 4]` |

**Example 3:**

**Input:** n = 4, k = 2

**Output:** 2

**Explanation:**

| Time elapsed | Children |
| --- | --- |
| `0` | `[0, 1, 2, 3]` |
| `1` | `[0, 1, 2, 3]` |
| `2` | `[0, 1, 2, 3]` |

**Constraints:**

- `2 <= n <= 50`
- `1 <= k <= 50`

**Note:** This question is the same as [2582: Pass the Pillow.](https://leetcode.com/problems/pass-the-pillow/description/)

## Hints

- The ball will go back to child 0 after `2 * (n - 1)` seconds and everything is the same as time 0.
- So the answer for `k` is the same as the answer for `k % (2 * (n - 1))`.

## Similar Questions

- [找出转圈游戏输家](https://leetcode.cn/problems/find-the-losers-of-the-circular-game/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfChild(int n, int k) {
        
    }
};
```
