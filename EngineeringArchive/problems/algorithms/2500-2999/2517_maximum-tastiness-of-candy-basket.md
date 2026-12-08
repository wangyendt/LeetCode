---
id: "2517"
slug: "maximum-tastiness-of-candy-basket"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","sorting"]
ac_rate: 72.97683608693825
likes: 212
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-tastiness-of-candy-basket/"
leetcode_com_url: "https://leetcode.com/problems/maximum-tastiness-of-candy-basket/"
---

# 2517. 礼盒的最大甜蜜度 / Maximum Tastiness of Candy Basket

## 中文题目

给你一个正整数数组 `price` ，其中 `price[i]` 表示第 `i` 类糖果的价格，另给你一个正整数 `k` 。

商店组合 `k` 类 **不同** 糖果打包成礼盒出售。礼盒的 **甜蜜度** 是礼盒中任意两种糖果 **价格** 绝对差的最小值。

返回礼盒的 **最大** 甜蜜度*。*

**示例 1：**

```
输入：price = [13,5,1,8,21,2], k = 3
输出：8
解释：选出价格分别为 [13,5,21] 的三类糖果。
礼盒的甜蜜度为 min(|13 - 5|, |13 - 21|, |5 - 21|) = min(8, 8, 16) = 8 。
可以证明能够取得的最大甜蜜度就是 8 。
```

**示例 2：**

```
输入：price = [1,3,1], k = 2
输出：2
解释：选出价格分别为 [1,3] 的两类糖果。 
礼盒的甜蜜度为 min(|1 - 3|) = min(2) = 2 。
可以证明能够取得的最大甜蜜度就是 2 。
```

**示例 3：**

```
输入：price = [7,7,7,7], k = 2
输出：0
解释：从现有的糖果中任选两类糖果，甜蜜度都会是 0 。
```

**提示：**

- `2 <= k <= price.length <= 105`
- `1 <= price[i] <= 109`

## English Statement

You are given an array of positive integers `price` where `price[i]` denotes the price of the `ith` candy and a positive integer `k`.

The store sells baskets of `k` **distinct** candies. The **tastiness** of a candy basket is the smallest absolute difference of the **prices** of any two candies in the basket.

Return *the **maximum** tastiness of a candy basket.*

**Example 1:**

```
Input: price = [13,5,1,8,21,2], k = 3
Output: 8
Explanation: Choose the candies with the prices [13,5,21].
The tastiness of the candy basket is: min(|13 - 5|, |13 - 21|, |5 - 21|) = min(8, 8, 16) = 8.
It can be proven that 8 is the maximum tastiness that can be achieved.
```

**Example 2:**

```
Input: price = [1,3,1], k = 2
Output: 2
Explanation: Choose the candies with the prices [1,3].
The tastiness of the candy basket is: min(|1 - 3|) = min(2) = 2.
It can be proven that 2 is the maximum tastiness that can be achieved.
```

**Example 3:**

```
Input: price = [7,7,7,7], k = 2
Output: 0
Explanation: Choosing any two distinct candies from the candies we have will result in a tastiness of 0.
```

**Constraints:**

- `2 <= k <= price.length <= 105`
- `1 <= price[i] <= 109`

## Hints

- The answer is binary searchable.
- For some x, we can use a greedy strategy to check if it is possible to pick k distinct candies with tastiness being at least x.
- Sort prices and iterate from left to right. For some price\[i\] check if the price difference between the last taken candy and price\[i\] is at least x. If so, add the candy i to the basket.
- So, a candy basket with tastiness x can be achieved if the basket size is bigger than or equal to k.

## Similar Questions

- [盛最多水的容器](https://leetcode.cn/problems/container-with-most-water/) (Medium)
- [滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumTastiness(self, price: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumTastiness(vector<int>& price, int k) {
        
    }
};
```
