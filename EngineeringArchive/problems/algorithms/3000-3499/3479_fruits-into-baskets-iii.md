---
id: "3479"
slug: "fruits-into-baskets-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["segment-tree","array","binary-search","ordered-set"]
ac_rate: 46.52944133912992
likes: 67
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/fruits-into-baskets-iii/"
leetcode_com_url: "https://leetcode.com/problems/fruits-into-baskets-iii/"
---

# 3479. 水果成篮 III / Fruits Into Baskets III

## 中文题目

给你两个长度为 `n` 的整数数组，`fruits` 和 `baskets`，其中 `fruits[i]` 表示第 `i` 种水果的 **数量**，`baskets[j]` 表示第 `j` 个篮子的 **容量**。

你需要对 `fruits` 数组从左到右按照以下规则放置水果：

- 每种水果必须放入第一个 **容量大于等于** 该水果数量的 **最左侧可用篮子** 中。
- 每个篮子只能装 **一种** 水果。
- 如果一种水果 **无法放入** 任何篮子，它将保持 **未放置**。

返回所有可能分配完成后，剩余未放置的水果种类的数量。

**示例 1**

**输入：** fruits = \[4,2,5\], baskets = \[3,5,4\]

**输出：** 1

**解释：**

- `fruits[0] = 4` 放入 `baskets[1] = 5`。
- `fruits[1] = 2` 放入 `baskets[0] = 3`。
- `fruits[2] = 5` 无法放入 `baskets[2] = 4`。

由于有一种水果未放置，我们返回 1。

**示例 2**

**输入：** fruits = \[3,6,1\], baskets = \[6,4,7\]

**输出：** 0

**解释：**

- `fruits[0] = 3` 放入 `baskets[0] = 6`。
- `fruits[1] = 6` 无法放入 `baskets[1] = 4`（容量不足），但可以放入下一个可用的篮子 `baskets[2] = 7`。
- `fruits[2] = 1` 放入 `baskets[1] = 4`。

由于所有水果都已成功放置，我们返回 0。

**提示：**

- `n == fruits.length == baskets.length`
- `1 <= n <= 105`
- `1 <= fruits[i], baskets[i] <= 109`

## English Statement

You are given two arrays of integers, `fruits` and `baskets`, each of length `n`, where `fruits[i]` represents the **quantity** of the `ith` type of fruit, and `baskets[j]` represents the **capacity** of the `jth` basket.

From left to right, place the fruits according to these rules:

- Each fruit type must be placed in the **leftmost available basket** with a capacity **greater than or equal** to the quantity of that fruit type.
- Each basket can hold **only one** type of fruit.
- If a fruit type **cannot be placed** in any basket, it remains **unplaced**.

Return the number of fruit types that remain unplaced after all possible allocations are made.

**Example 1:**

**Input:** fruits = \[4,2,5\], baskets = \[3,5,4\]

**Output:** 1

**Explanation:**

- `fruits[0] = 4` is placed in `baskets[1] = 5`.
- `fruits[1] = 2` is placed in `baskets[0] = 3`.
- `fruits[2] = 5` cannot be placed in `baskets[2] = 4`.

Since one fruit type remains unplaced, we return 1.

**Example 2:**

**Input:** fruits = \[3,6,1\], baskets = \[6,4,7\]

**Output:** 0

**Explanation:**

- `fruits[0] = 3` is placed in `baskets[0] = 6`.
- `fruits[1] = 6` cannot be placed in `baskets[1] = 4` (insufficient capacity) but can be placed in the next available basket, `baskets[2] = 7`.
- `fruits[2] = 1` is placed in `baskets[1] = 4`.

Since all fruits are successfully placed, we return 0.

**Constraints:**

- `n == fruits.length == baskets.length`
- `1 <= n <= 105`
- `1 <= fruits[i], baskets[i] <= 109`

## Hints

- Sort the baskets by the pair of `(basket[i], i)` in the array.
- For each fruit from left to right, use binary search to find the first index in the sorted array such that `basket[i] >= fruit`.
- Use a segment tree to maintain the smallest original indices where `basket[i] >= fruit`.
- When a valid index is found, set the corresponding point to infinity to mark it as used.

## Similar Questions

- [物块放置查询](https://leetcode.cn/problems/block-placement-queries/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numOfUnplacedFruits(vector<int>& fruits, vector<int>& baskets) {
        
    }
};
```
