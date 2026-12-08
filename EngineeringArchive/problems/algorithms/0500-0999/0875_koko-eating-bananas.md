---
id: "875"
slug: "koko-eating-bananas"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 50.595990442010866
likes: 772
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/koko-eating-bananas/"
leetcode_com_url: "https://leetcode.com/problems/koko-eating-bananas/"
---

# 875. 爱吃香蕉的珂珂 / Koko Eating Bananas

## 中文题目

珂珂喜欢吃香蕉。这里有 `n` 堆香蕉，第 `i` 堆中有 `piles[i]` 根香蕉。警卫已经离开了，将在 `h` 小时后回来。

珂珂可以决定她吃香蕉的速度 `k` （单位：根/小时）。每个小时，她将会选择一堆香蕉，从中吃掉 `k` 根。如果这堆香蕉少于 `k` 根，她将吃掉这堆的所有香蕉，然后这一小时内不会再吃更多的香蕉。

珂珂喜欢慢慢吃，但仍然想在警卫回来前吃掉所有的香蕉。

返回她可以在 `h` 小时 **内** 吃掉所有香蕉的 **最小** 速度 `k`（`k` 为整数）。

**示例 1：**

**输入：**piles = \[3,6,7,11\], h = 8

**输出：**4

**解释：**

以每小时 4 根香蕉的速度，珂珂吃完各堆香蕉分别需要 1、2、2 和 3 小时，总共需要 8 小时。

**示例 2：**

**输入：**piles = \[30,11,23,4,20\], h = 5

**输出：**30

**解释：**

珂珂必须恰好在 1 小时内吃完每堆香蕉，因此她吃香蕉的最小速度必须为每小时 30 根。

**示例 3：**

**输入：**piles = \[30,11,23,4,20\], h = 6

**输出：**23

**解释：**

以每小时 23 根香蕉的速度，珂珂吃完第一堆香蕉需要 2 小时，吃完其余每堆香蕉各需要 1 小时，总共需要 6 小时。

**提示：**

- `1 <= piles.length <= 104`
- `piles.length <= h <= 109`
- `1 <= piles[i] <= 109`

## English Statement

Koko loves to eat bananas. There are `n` piles of bananas, the `ith` pile has `piles[i]` bananas. The guards have gone and will come back in `h` hours.

Koko can decide her bananas-per-hour eating speed of `k`. Each hour, she chooses some pile of bananas and eats `k` bananas from that pile. If the pile has less than `k` bananas, she eats all of them instead and will not eat any more bananas during this hour.

Koko likes to eat slowly but still wants to finish eating all the bananas before the guards return.

Return the **minimum** integer `k` such that she can eat all the bananas **within** `h` hours.

**Example 1:**

**Input:** piles = \[3,6,7,11\], h = 8

**Output:** 4

**Explanation:**

At a speed of 4 bananas per hour, Koko takes 1, 2, 2, and 3 hours to finish the respective piles, totaling 8 hours.

**Example 2:**

**Input:** piles = \[30,11,23,4,20\], h = 5

**Output:** 30

**Explanation:**

Koko must finish each pile in exactly 1 hour, so her minimum eating speed must be 30 bananas per hour.

**Example 3:**

**Input:** piles = \[30,11,23,4,20\], h = 6

**Output:** 23

**Explanation:**

At a speed of 23 bananas per hour, Koko takes 2 hours for the first pile and 1 hour for each remaining pile, totaling 6 hours.

**Constraints:**

- `1 <= piles.length <= 104`
- `piles.length <= h <= 109`
- `1 <= piles[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [最小化去加油站的最大距离](https://leetcode.cn/problems/minimize-max-distance-to-gas-station/) (Hard)
- [每个小孩最多能分到多少糖果](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/) (Medium)
- [分配给商店的最多商品的最小值](https://leetcode.cn/problems/minimized-maximum-of-products-distributed-to-any-store/) (Medium)
- [青蛙过河 II](https://leetcode.cn/problems/frog-jump-ii/) (Medium)
- [修车的最少时间](https://leetcode.cn/problems/minimum-time-to-repair-cars/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        
    }
};
```
