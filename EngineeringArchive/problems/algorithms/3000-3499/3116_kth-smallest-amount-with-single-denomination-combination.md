---
id: "3116"
slug: "kth-smallest-amount-with-single-denomination-combination"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math","binary-search","combinatorics","number-theory"]
ac_rate: 37.533512064343164
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/kth-smallest-amount-with-single-denomination-combination/"
leetcode_com_url: "https://leetcode.com/problems/kth-smallest-amount-with-single-denomination-combination/"
---

# 3116. 单面值组合的第 K 小金额 / Kth Smallest Amount With Single Denomination Combination

## 中文题目

给你一个整数数组 `coins` 表示不同面额的硬币，另给你一个整数 `k` 。

你有无限量的每种面额的硬币。但是，你 **不能** 组合使用不同面额的硬币。

返回使用这些硬币能制造的 **第** `kth` **小** 金额。

**示例 1：**

**输入：** coins = \[3,6,9\], k = 3

**输出：** 9

**解释：**给定的硬币可以制造以下金额：  
 3元硬币产生3的倍数：3, 6, 9, 12, 15等。  
 6元硬币产生6的倍数：6, 12, 18, 24等。  
 9元硬币产生9的倍数：9, 18, 27, 36等。  
 所有硬币合起来可以产生：3, 6, **9**, 12, 15等。

**示例 2：**

**输入：**coins = \[5,2\], k = 7

**输出：**12

**解释：**给定的硬币可以制造以下金额：  
 5元硬币产生5的倍数：5, 10, 15, 20等。  
 2元硬币产生2的倍数：2, 4, 6, 8, 10, 12等。  
 所有硬币合起来可以产生：2, 4, 5, 6, 8, 10, **12**, 14, 15等。

**提示：**

- `1 <= coins.length <= 15`
- `1 <= coins[i] <= 25`
- `1 <= k <= 2 * 109`
- `coins` 包含两两不同的整数。

## English Statement

You are given an integer array `coins` representing coins of different denominations and an integer `k`.

You have an infinite number of coins of each denomination. However, you are **not allowed** to combine coins of different denominations.

Return the `kth` **smallest** amount that can be made using these coins.

**Example 1:**

**Input:** coins = \[3,6,9\], k = 3

**Output:**  9

**Explanation:** The given coins can make the following amounts:  
 Coin 3 produces multiples of 3: 3, 6, 9, 12, 15, etc.  
 Coin 6 produces multiples of 6: 6, 12, 18, 24, etc.  
 Coin 9 produces multiples of 9: 9, 18, 27, 36, etc.  
 All of the coins combined produce: 3, 6, **9**, 12, 15, etc.

**Example 2:**

**Input:** coins = \[5,2\], k = 7

**Output:** 12

**Explanation:** The given coins can make the following amounts:  
 Coin 5 produces multiples of 5: 5, 10, 15, 20, etc.  
 Coin 2 produces multiples of 2: 2, 4, 6, 8, 10, 12, etc.  
 All of the coins combined produce: 2, 4, 5, 6, 8, 10, **12**, 14, 15, etc.

**Constraints:**

- `1 <= coins.length <= 15`
- `1 <= coins[i] <= 25`
- `1 <= k <= 2 * 109`
- `coins` contains pairwise distinct integers.

## Hints

- Binary search the answer `x`.
- Use the inclusion-exclusion principle to count the number of distinct amounts that can be made up to `x`.

## Similar Questions

- [乘法表中第k小的数](https://leetcode.cn/problems/kth-smallest-number-in-multiplication-table/) (Hard)
- [安排活动的方案数](https://leetcode.cn/problems/find-the-number-of-possible-ways-for-an-event/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findKthSmallest(self, coins: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long findKthSmallest(vector<int>& coins, int k) {
        
    }
};
```
