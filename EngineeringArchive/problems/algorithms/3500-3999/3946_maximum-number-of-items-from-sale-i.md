---
id: "3946"
slug: "maximum-number-of-items-from-sale-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming"]
ac_rate: 57.57756056098597
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-items-from-sale-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-items-from-sale-i/"
---

# 3946. 购买最多物品数目 I / Maximum Number of Items From Sale I

## 中文题目

给你一个二维整数数组 `items`，其中 `items[i] = [factori, pricei]` 表示下标为 `i` 的物品。同时给你一个整数 `budget`。

每种物品都有无限个可供购买。你可以购买任意数量的任意物品，但购买物品的总花费最多为 `budget`。

购买物品后，你可以根据以下规则获得免费的物品：

- 如果你购买了若干个物品 `i`，所有满足 `j != i` 且 `factori` 可以整除 `factorj` 的物品 `j` ，你都能 **免费** 获得一份。
- 重复购买物品 `i` **不能** 再获取额外的免费物品。
- 如果免费物品 `j` 是通过购买不同种类的物品获得的，那么同一种物品 `j` 可以被免费获得多次。

返回你在购买物品花费最多为 `budget` 的前提下，能够获得的 **物品最大总数** ，包括购买的物品和免费的物品。

**示例 1：**

**输入：** items = \[\[6,2\],\[2,6\],\[3,4\]\], budget = 9

**输出：** 4

**解释：**

- 你可以购买 2 个物品 0 和 1 个物品 2，总花费为 `2 * 2 + 4 = 8`，不超过 `budget = 9`。
- 购买物品 2 可以免费获得 1 个物品 0，因为 `factor2 = 3` 可以整除 `factor0 = 6`。
- 你最终拥有 3 个购买的物品和 1 个免费物品，总共 4 个物品。

**示例 2：**

**输入：** items = \[\[2,4\],\[3,2\],\[4,1\],\[6,4\],\[12,4\]\], budget = 8

**输出：** 10

**解释：**

- 你可以购买 1 个物品 0、1 个物品 1 以及 2 个物品 2，总花费为 `4 + 2 + 2 * 1 = 8`。
- 购买物品 0 可以免费获得物品 2、3 和 4 各 1 个。
- 购买物品 1 可以免费获得物品 3 和 4 各 1 个。
- 购买物品 2 可以免费获得 1 个物品 4。
- 因此，你获得了 6 个免费物品。你最终拥有 4 个购买的物品和 6 个免费物品，总共 10 个物品。

**提示：**

- `1 <= items.length <= 1000`
- `items[i] = [factori, pricei]`
- `1 <= factori, pricei <= 1500`
- `1 <= budget <= 1500`

## English Statement

You are given a 2D integer array `items`, where `items[i] = [factori, pricei]` represents the `ith` item. You are also given an integer `budget`.

There are unlimited copies of each item available for purchase. You may buy any number of copies of any items such that the total cost of the purchased copies is at most `budget`.

After buying items, you may receive free copies according to the following rules:

- For each item `i` that you bought **at least one copy** of, you receive **one free copy** of every item `j` such that `j != i` and `factori` divides `factorj`.
- Buying multiple copies of the same item `i` does **not** give additional free copies through item `i`.
- The same item `j` can be received multiple times for free if it is received from purchases of different item types.

Return the **maximum total number of item copies** you can obtain, including both purchased copies and free copies, while spending at most `budget` on purchased items.

**Example 1:**

**Input:** items = \[\[6,2\],\[2,6\],\[3,4\]\], budget = 9

**Output:** 4

**Explanation:**

- You can buy 2 copies of item 0 and 1 copy of item 2 for a total cost of `2 * 2 + 4 = 8`, which is not greater than `budget = 9`.
- Buying item 2 gives 1 free copy of item 0, because `factor2 = 3` divides `factor0 = 6`.
- You leave with 3 purchased copies and 1 free copy, for a total of 4 item copies.

**Example 2:**

**Input:** items = \[\[2,4\],\[3,2\],\[4,1\],\[6,4\],\[12,4\]\], budget = 8

**Output:** 10

**Explanation:**

- You can buy 1 copy of item 0, 1 copy of item 1, and 2 copies of item 2 for a total cost of `4 + 2 + 2 * 1 = 8`.
- Buying item 0 gives 1 free copy of items 2, 3, and 4.
- Buying item 1 gives 1 free copy of items 3 and 4.
- Buying item 2 gives 1 free copy of item 4.
- Thus, you receive 6 free copies. You leave with 4 purchased copies and 6 free copies, for a total of 10 item copies.

**Constraints:**

- `1 <= items.length <= 1000`
- `items[i] = [factori, pricei]`
- `1 <= factori, pricei <= 1500`
- `1 <= budget <= 1500`

## Hints

- Precompute for every possible factor `f`, how many items have a factor divisible by `f`.
- Buying the first copy of item `i` is special: it gives the purchased copy plus one free copy of every other item whose factor is divisible by `factor_i`.
- Buying more copies of the same item does not create more free copies, so after the first copy, each extra purchase only adds one item copy.
- This suggests a knapsack-style DP over item types and remaining budget, where each item can either be skipped, bought for the first time, or bought additional times after it has already been activated.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSaleItems(vector<vector<int>>& items, int budget) {
        
    }
};
```
