---
id: "2806"
slug: "account-balance-after-rounded-purchase"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 69.0072813784154
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/account-balance-after-rounded-purchase/"
leetcode_com_url: "https://leetcode.com/problems/account-balance-after-rounded-purchase/"
---

# 2806. 取整购买后的账户余额 / Account Balance After Rounded Purchase

## 中文题目

一开始，你的银行账户里有 `100` 块钱。

给你一个整数`purchaseAmount` ，它表示你在一次购买中愿意支出的金额。

在一个商店里，你进行一次购买，实际支出的金额会向 **最近** 的 `10` 的 **倍数** 取整。换句话说，你实际会支付一个 **非负** 金额 `roundedAmount` ，满足 `roundedAmount` 是 `10` 的倍数且 `abs(roundedAmount - purchaseAmount)` 的值 **最小** 。

如果存在多于一个最接近的 `10` 的倍数，**较大的倍数** 是你的实际支出金额。

请你返回一个整数，表示你在愿意支出金额为 `purchaseAmount` 块钱的前提下，购买之后剩下的余额。

**注意：** `0` 也是 `10` 的倍数。

**示例 1：**

```
输入：purchaseAmount = 9
输出：90
解释：这个例子中，最接近 9 的 10 的倍数是 10 。所以你的账户余额为 100 - 10 = 90 。
```

**示例 2：**

```
输入：purchaseAmount = 15
输出：80
解释：这个例子中，有 2 个最接近 15 的 10 的倍数：10 和 20，较大的数 20 是你的实际开销。
所以你的账户余额为 100 - 20 = 80 。
```

**提示：**

- `0 <= purchaseAmount <= 100`

## English Statement

Initially, you have a bank account balance of **100** dollars.

You are given an integer `purchaseAmount` representing the amount you will spend on a purchase in dollars, in other words, its price.

When making the purchase, first the `purchaseAmount` **is rounded to the nearest multiple of 10**. Let us call this value `roundedAmount`. Then, `roundedAmount` dollars are removed from your bank account.

Return an integer denoting your final bank account balance after this purchase.

**Notes:**

- 0 is considered to be a multiple of 10 in this problem.
- When rounding, 5 is rounded upward (5 is rounded to 10, 15 is rounded to 20, 25 to 30, and so on).

**Example 1:**

**Input:** purchaseAmount = 9

**Output:** 90

**Explanation:**

The nearest multiple of 10 to 9 is 10. So your account balance becomes 100 - 10 = 90.

**Example 2:**

**Input:** purchaseAmount = 15

**Output:** 80

**Explanation:**

The nearest multiple of 10 to 15 is 20. So your account balance becomes 100 - 20 = 80.

**Example 3:**

**Input:** purchaseAmount = 10

**Output:** 90

**Explanation:**

10 is a multiple of 10 itself. So your account balance becomes 100 - 10 = 90.

**Constraints:**

- `0 <= purchaseAmount <= 100`

## Hints

- To determine the nearest multiple of 10, we can brute force the rounded amount since there are at most 100 options. In case of multiple nearest multiples, choose the largest.
- Another solution is observing that the rounded amount is floor((purchaseAmount + 5) / 10) \* 10. Using this formula, we can calculate the account balance without having to brute force the rounded amount.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def accountBalanceAfterPurchase(self, purchaseAmount: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int accountBalanceAfterPurchase(int purchaseAmount) {
        
    }
};
```
