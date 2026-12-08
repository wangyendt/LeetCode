---
id: "2952"
slug: "minimum-number-of-coins-to-be-added"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 64.6982273494654
likes: 109
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-coins-to-be-added/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-coins-to-be-added/"
---

# 2952. 需要添加的硬币的最小数量 / Minimum Number of Coins to be Added

## 中文题目

给你一个下标从 **0** 开始的整数数组 `coins`，表示可用的硬币的面值，以及一个整数 `target` 。

如果存在某个 `coins` 的子序列总和为 `x`，那么整数 `x` 就是一个 **可取得的金额** 。

返回需要添加到数组中的 **任意面值** 硬币的 **最小数量** ，使范围 `[1, target]` 内的每个整数都属于 **可取得的金额** 。

数组的 **子序列** 是通过删除原始数组的一些（**可能不删除**）元素而形成的新的 **非空** 数组，删除过程不会改变剩余元素的相对位置。

**示例 1：**

```
输入：coins = [1,4,10], target = 19
输出：2
解释：需要添加面值为 2 和 8 的硬币各一枚，得到硬币数组 [1,2,4,8,10] 。
可以证明从 1 到 19 的所有整数都可由数组中的硬币组合得到，且需要添加到数组中的硬币数目最小为 2 。
```

**示例 2：**

```
输入：coins = [1,4,10,5,7,19], target = 19
输出：1
解释：只需要添加一枚面值为 2 的硬币，得到硬币数组 [1,2,4,5,7,10,19] 。
可以证明从 1 到 19 的所有整数都可由数组中的硬币组合得到，且需要添加到数组中的硬币数目最小为 1 。
```

**示例 3：**

```
输入：coins = [1,1,1], target = 20
输出：3
解释：
需要添加面值为 4 、8 和 16 的硬币各一枚，得到硬币数组 [1,1,1,4,8,16] 。 
可以证明从 1 到 20 的所有整数都可由数组中的硬币组合得到，且需要添加到数组中的硬币数目最小为 3 。
```

**提示：**

- `1 <= target <= 105`
- `1 <= coins.length <= 105`
- `1 <= coins[i] <= target`

## English Statement

You are given a **0-indexed** integer array `coins`, representing the values of the coins available, and an integer `target`.

An integer `x` is **obtainable** if there exists a subsequence of `coins` that sums to `x`.

Return *the **minimum** number of coins **of any value** that need to be added to the array so that every integer in the range* `[1, target]` *is **obtainable***.

A **subsequence** of an array is a new **non-empty** array that is formed from the original array by deleting some (**possibly none**) of the elements without disturbing the relative positions of the remaining elements.

**Example 1:**

```
Input: coins = [1,4,10], target = 19
Output: 2
Explanation: We need to add coins 2 and 8. The resulting array will be [1,2,4,8,10].
It can be shown that all integers from 1 to 19 are obtainable from the resulting array, and that 2 is the minimum number of coins that need to be added to the array. 
```

**Example 2:**

```
Input: coins = [1,4,10,5,7,19], target = 19
Output: 1
Explanation: We only need to add the coin 2. The resulting array will be [1,2,4,5,7,10,19].
It can be shown that all integers from 1 to 19 are obtainable from the resulting array, and that 1 is the minimum number of coins that need to be added to the array. 
```

**Example 3:**

```
Input: coins = [1,1,1], target = 20
Output: 3
Explanation: We need to add coins 4, 8, and 16. The resulting array will be [1,1,1,4,8,16].
It can be shown that all integers from 1 to 20 are obtainable from the resulting array, and that 3 is the minimum number of coins that need to be added to the array.
```

**Constraints:**

- `1 <= target <= 105`
- `1 <= coins.length <= 105`
- `1 <= coins[i] <= target`

## Hints

- Sort the coins array and maintain the smallest sum that is unobtainable by induction.
- If we don’t use any coins, the smallest integer that we cannot obtain by sum is `1`. Suppose currently, for a fixed set of the first several coins the smallest integer that we cannot obtain is `x + 1`, namely we can form all integers in the range `[1, x]` but not `x + 1`.
- If the next unused coin’s value is NOT `x + 1` (note the array is sorted), we have to add `x + 1` to the array. After this addition, we can form all values from `x + 1` to `2 * x + 1` by adding `x + 1` in `[1, x]`'s formations. So now we can form all the numbers of `[1, 2 * x + 1]`. After this iteration the new value of `x` becomes `2 * x + 1`.

## Similar Questions

- [零钱兑换](https://leetcode.cn/problems/coin-change/) (Medium)
- [最贵的无法购买的商品](https://leetcode.cn/problems/most-expensive-item-that-can-not-be-bought/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumAddedCoins(self, coins: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumAddedCoins(vector<int>& coins, int target) {
        
    }
};
```
