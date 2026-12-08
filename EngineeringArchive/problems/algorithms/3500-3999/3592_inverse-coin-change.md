---
id: "3592"
slug: "inverse-coin-change"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 67.33897202342226
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/inverse-coin-change/"
leetcode_com_url: "https://leetcode.com/problems/inverse-coin-change/"
---

# 3592. 硬币面值还原 / Inverse Coin Change

## 中文题目

给你一个 **从 1 开始计数** 的整数数组 `numWays`，其中 `numWays[i]` 表示使用某些 **固定** 面值的硬币（每种面值可以使用无限次）凑出总金额 `i` 的方法数。每种面值都是一个 **正整数** ，并且其值 **最多** 为 `numWays.length`。

然而，具体的硬币面值已经 **丢失** 。你的任务是还原出可能生成这个 `numWays` 数组的面值集合。

返回一个按从小到大顺序排列的数组，其中包含所有可能的 **唯一** 整数面值。

如果不存在这样的集合，返回一个 **空** 数组。

**示例 1：**

**输入：** numWays = \[0,1,0,2,0,3,0,4,0,5\]

**输出：** \[2,4,6\]

**解释：**

| 金额 | 方法数 | 解释 |
| --- | --- | --- |
| 1 | 0 | 无法用硬币凑出总金额 1。 |
| 2 | 1 | 唯一的方法是 `[2]`。 |
| 3 | 0 | 无法用硬币凑出总金额 3。 |
| 4 | 2 | 可以用 `[2, 2]` 或 `[4]`。 |
| 5 | 0 | 无法用硬币凑出总金额 5。 |
| 6 | 3 | 可以用 `[2, 2, 2]`、`[2, 4]` 或 `[6]`。 |
| 7 | 0 | 无法用硬币凑出总金额 7。 |
| 8 | 4 | 可以用 `[2, 2, 2, 2]`、`[2, 2, 4]`、`[2, 6]` 或 `[4, 4]`。 |
| 9 | 0 | 无法用硬币凑出总金额 9。 |
| 10 | 5 | 可以用 `[2, 2, 2, 2, 2]`、`[2, 2, 2, 4]`、`[2, 4, 4]`、`[2, 2, 6]` 或 `[4, 6]`。 |

**示例 2：**

**输入：** numWays = \[1,2,2,3,4\]

**输出：** \[1,2,5\]

**解释：**

| 金额 | 方法数 | 解释 |
| --- | --- | --- |
| 1 | 1 | 唯一的方法是 `[1]`。 |
| 2 | 2 | 可以用 `[1, 1]` 或 `[2]`。 |
| 3 | 2 | 可以用 `[1, 1, 1]` 或 `[1, 2]`。 |
| 4 | 3 | 可以用 `[1, 1, 1, 1]`、`[1, 1, 2]` 或 `[2, 2]`。 |
| 5 | 4 | 可以用 `[1, 1, 1, 1, 1]`、`[1, 1, 1, 2]`、`[1, 2, 2]` 或 `[5]`。 |

**示例 3：**

**输入：** numWays = \[1,2,3,4,15\]

**输出：** \[\]

**解释：**

没有任何面值集合可以生成该数组。

**提示：**

- `1 <= numWays.length <= 100`
- `0 <= numWays[i] <= 2 * 108`

## English Statement

You are given a **1-indexed** integer array `numWays`, where `numWays[i]` represents the number of ways to select a total amount `i` using an **infinite** supply of some *fixed* coin denominations. Each denomination is a **positive** integer with value **at most** `numWays.length`.

However, the exact coin denominations have been *lost*. Your task is to recover the set of denominations that could have resulted in the given `numWays` array.

Return a **sorted** array containing **unique** integers which represents this set of denominations.

If no such set exists, return an **empty** array.

**Example 1:**

**Input:** numWays = \[0,1,0,2,0,3,0,4,0,5\]

**Output:** \[2,4,6\]

**Explanation:**

| Amount | Number of ways | Explanation |
| --- | --- | --- |
| 1 | 0 | There is no way to select coins with total value 1. |
| 2 | 1 | The only way is `[2]`. |
| 3 | 0 | There is no way to select coins with total value 3. |
| 4 | 2 | The ways are `[2, 2]` and `[4]`. |
| 5 | 0 | There is no way to select coins with total value 5. |
| 6 | 3 | The ways are `[2, 2, 2]`, `[2, 4]`, and `[6]`. |
| 7 | 0 | There is no way to select coins with total value 7. |
| 8 | 4 | The ways are `[2, 2, 2, 2]`, `[2, 2, 4]`, `[2, 6]`, and `[4, 4]`. |
| 9 | 0 | There is no way to select coins with total value 9. |
| 10 | 5 | The ways are `[2, 2, 2, 2, 2]`, `[2, 2, 2, 4]`, `[2, 4, 4]`, `[2, 2, 6]`, and `[4, 6]`. |

**Example 2:**

**Input:** numWays = \[1,2,2,3,4\]

**Output:** \[1,2,5\]

**Explanation:**

| Amount | Number of ways | Explanation |
| --- | --- | --- |
| 1 | 1 | The only way is `[1]`. |
| 2 | 2 | The ways are `[1, 1]` and `[2]`. |
| 3 | 2 | The ways are `[1, 1, 1]` and `[1, 2]`. |
| 4 | 3 | The ways are `[1, 1, 1, 1]`, `[1, 1, 2]`, and `[2, 2]`. |
| 5 | 4 | The ways are `[1, 1, 1, 1, 1]`, `[1, 1, 1, 2]`, `[1, 2, 2]`, and `[5]`. |

**Example 3:**

**Input:** numWays = \[1,2,3,4,15\]

**Output:** \[\]

**Explanation:**

No set of denomination satisfies this array.

**Constraints:**

- `1 <= numWays.length <= 100`
- `0 <= numWays[i] <= 2 * 108`

## Hints

- Observe that for the smallest denomination `c`, you must have `numWays[c] == 1`.
- Find the smallest `c > 0` with `numWays[c] == 1` and append `c` to your `ans` list.
- "Remove" that coin’s contribution by doing, for each `s` from `c` up to `n`: numWays\[s\] -= numWays\[s - c\]
- Repeat: pick the next smallest `c` with `numWays[c] == 1`, remove it, and so on.
- At the end, if `numWays` is all zeros, your `ans` is valid; otherwise, return an empty array.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [零钱兑换 II](https://leetcode.cn/problems/coin-change-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findCoins(self, numWays: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findCoins(vector<int>& numWays) {
        
    }
};
```
