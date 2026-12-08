---
id: "3492"
slug: "maximum-containers-on-a-ship"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 82.3658269441402
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-containers-on-a-ship/"
leetcode_com_url: "https://leetcode.com/problems/maximum-containers-on-a-ship/"
---

# 3492. 船上可以装载的最大集装箱数量 / Maximum Containers on a Ship

## 中文题目

给你一个正整数 `n`，表示船上的一个 `n x n` 的货物甲板。甲板上的每个单元格可以装载一个重量 **恰好** 为 `w` 的集装箱。

然而，如果将所有集装箱装载到甲板上，其总重量不能超过船的最大承载重量 `maxWeight`。

请返回可以装载到船上的 **最大** 集装箱数量。

**示例 1：**

**输入：** n = 2, w = 3, maxWeight = 15

**输出：** 4

**解释：**

甲板有 4 个单元格，每个集装箱的重量为 3。将所有集装箱装载后，总重量为 12，未超过 `maxWeight`。

**示例 2：**

**输入：** n = 3, w = 5, maxWeight = 20

**输出：** 4

**解释：**

甲板有 9 个单元格，每个集装箱的重量为 5。可以装载的最大集装箱数量为 4，此时总重量不超过 `maxWeight`。

**提示：**

- `1 <= n <= 1000`
- `1 <= w <= 1000`
- `1 <= maxWeight <= 109`

## English Statement

You are given a positive integer `n` representing an `n x n` cargo deck on a ship. Each cell on the deck can hold one container with a weight of **exactly** `w`.

However, the total weight of all containers, if loaded onto the deck, must not exceed the ship's maximum weight capacity, `maxWeight`.

Return the **maximum** number of containers that can be loaded onto the ship.

**Example 1:**

**Input:** n = 2, w = 3, maxWeight = 15

**Output:** 4

**Explanation:**

The deck has 4 cells, and each container weighs 3. The total weight of loading all containers is 12, which does not exceed `maxWeight`.

**Example 2:**

**Input:** n = 3, w = 5, maxWeight = 20

**Output:** 4

**Explanation:**

The deck has 9 cells, and each container weighs 5. The maximum number of containers that can be loaded without exceeding `maxWeight` is 4.

**Constraints:**

- `1 <= n <= 1000`
- `1 <= w <= 1000`
- `1 <= maxWeight <= 109`

## Hints

- What are the limits on the number of containers?
- We can load at most `min(n * n, maxWeight / w)` containers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxContainers(self, n: int, w: int, maxWeight: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxContainers(int n, int w, int maxWeight) {
        
    }
};
```
