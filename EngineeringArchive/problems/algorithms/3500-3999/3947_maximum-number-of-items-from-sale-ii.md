---
id: "3947"
slug: "maximum-number-of-items-from-sale-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 58.36315364192543
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-items-from-sale-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-items-from-sale-ii/"
---

# 3947. 购买最多物品数目 II / Maximum Number of Items From Sale II

## 中文题目

给你一个二维整数数组 `items`，其中 `items[i] = [factori, pricei]` 表示下标为 `i` 的物品。同时给你一个整数 `budget`。

每种物品都有无限个可供购买。你可以购买任意数量的任意物品，但购买物品的总花费最多为 `budget`。

购买物品后，你可以根据以下规则获得免费的物品：

- 购买的每一份物品 `i` **最多** 可以让你获得 **一份** 免费的其他物品 `j`。
- 免费物品必须满足 `i != j` 且 `factori` 可以整除 `factorj`。
- 对于每个有序对 `(i, j)`，无论你购买了多少个物品 `i`，你从物品 `i` 的购买中 **最多只能一次** 免费获得物品 `j`。
- 如果免费物品 `j` 是通过购买不同种类的物品获得的，那么同一种物品 `j` 可以被免费获得多次。

返回你在购买物品花费最多为 `budget` 的前提下，能够获得的 **物品最大总数** ，包括购买的物品和免费的物品。

**示例 1：**

**输入：** items = \[\[1,6\],\[2,4\],\[3,5\]\], budget = 19

**输出：** 5

**解释：**

- 你可以购买 2 个物品 0 和 1 个物品 1，总花费为 `2 * 6 + 4 = 16`，不超过 `budget = 19`。
- 购买的其中 1 个物品 0 可以免费获得 1 个物品 1，因为 `factor0 = 1` 可以整除 `factor1 = 2`。
- 购买的另一个物品 0 可以免费获得 1 个物品 2，因为 `factor0 = 1` 可以整除 `factor2 = 3`。
- 你最终拥有 3 个购买的物品和 2 个免费物品，总共 5 个物品。

**示例 2：**

**输入：** items = \[\[2,8\],\[1,10\],\[6,6\],\[4,12\],\[5,20\],\[5,17\]\], budget = 35

**输出：** 7

**解释：**

- 你可以购买 2 个物品 0、1 个物品 1 以及 1 个物品 2，总花费为 `2 * 8 + 10 + 6 = 32`，不超过 `budget = 35`。
- 购买的其中 1 个物品 0 可以免费获得 1 个物品 2，因为 `factor0 = 2` 可以整除 `factor2 = 6`。
- 购买的另一个物品 0 可以免费获得 1 个物品 3，因为 `factor0 = 2` 可以整除 `factor3 = 4`。
- 购买的 1 个物品 1 可以免费获得 1 个物品 2，因为 `factor1 = 1` 可以整除 `factor2 = 6`。
- 购买物品 2 没有获得免费物品，因为 `factor2 = 6` 不能整除任何其他物品的 factor。
- 你最终拥有 4 个购买的物品和 3 个免费物品，总共 7 个物品。

**提示：**

- `1 <= items.length <= 105`
- `items[i] = [factori, pricei]`
- `1 <= factori <= items.length`
- `1 <= pricei <= 109`
- `1 <= budget <= 109`

## English Statement

You are given a 2D integer array `items`, where `items[i] = [factori, pricei]` represents the `ith` item. You are also given an integer `budget`.

There are unlimited copies of each item available for purchase. You may buy any number of copies of any items such that the total cost of the purchased copies is at most `budget`.

After buying items, you may receive free copies according to the following rules:

- Each purchased copy of item `i` can give you **at most one** free copy of another item `j`.
- The free item must satisfy `i != j` and `factori` divides `factorj`.
- For each ordered pair `(i, j)`, you can receive a free copy of item `j` from purchases of item `i` **at most once**, regardless of how many copies of item `i` you buy.
- The same item `j` can be received multiple times for free if it is received from purchases of different item types.

Return the **maximum total number of item copies** you can obtain, including both purchased copies and free copies, while spending at most `budget` on purchased items.

**Example 1:**

**Input:** items = \[\[1,6\],\[2,4\],\[3,5\]\], budget = 19

**Output:** 5

**Explanation:**

- You can buy 2 copies of item 0 and 1 copy of item 1 for a total cost of `2 * 6 + 4 = 16`, which is not greater than `budget = 19`.
- One purchased copy of item 0 gives 1 free copy of item 1, because `factor0 = 1` divides `factor1 = 2`.
- The other purchased copy of item 0 gives 1 free copy of item 2, because `factor0 = 1` divides `factor2 = 3`.
- You leave with 3 purchased copies and 2 free copies, for a total of 5 item copies.

**Example 2:**

**Input:** items = \[\[2,8\],\[1,10\],\[6,6\],\[4,12\],\[5,20\],\[5,17\]\], budget = 35

**Output:** 7

**Explanation:**

- You can buy 2 copies of item 0, 1 copy of item 1, and 1 copy of item 2 for a total cost of `2 * 8 + 10 + 6 = 32`, which is not greater than `budget = 35`.
- One purchased copy of item 0 gives 1 free copy of item 2, because `factor0 = 2` divides `factor2 = 6`.
- The other purchased copy of item 0 gives 1 free copy of item 3, because `factor0 = 2` divides `factor3 = 4`.
- The purchased copy of item 1 gives 1 free copy of item 2, because `factor1 = 1` divides `factor2 = 6`.
- Buying item 2 gives no free copy, because `factor2 = 6` does not divide the factor of any other item.
- You leave with 4 purchased copies and 3 free copies, for a total of 7 item copies.

**Constraints:**

- `1 <= items.length <= 105`
- `items[i] = [factori, pricei]`
- `1 <= factori <= items.length`
- `1 <= pricei <= 109`
- `1 <= budget <= 109`

## Hints

- For each item `i`, compute `gain[i]` = number of other items `j` such that `factor[i]` divides `factor[j]`. This can be done by counting factors and iterating over multiples.
- If you buy `c` copies of item `i`, it contributes `c + min(c, gain[i])` total copies, because only the first `gain[i]` purchased copies can be matched to distinct free items.
- View purchases as marginal units: for item `i`, the first `gain[i]` copies have value `2` each, and all later copies have value `1` each.
- Since extra value-1 copies should always be bought from the cheapest item, the main task is to choose the cheapest useful value-2 marginal units. Sort item types by price and process their `gain[i]` boosted copies in batches rather than expanding them one by one.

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
