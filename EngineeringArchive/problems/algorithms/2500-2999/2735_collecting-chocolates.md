---
id: "2735"
slug: "collecting-chocolates"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 54.42581575626465
likes: 96
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/collecting-chocolates/"
leetcode_com_url: "https://leetcode.com/problems/collecting-chocolates/"
---

# 2735. 收集巧克力 / Collecting Chocolates

## 中文题目

给你一个长度为 `n`、下标从 **0** 开始的整数数组 `nums`，`nums[i]` 表示收集位于下标 `i` 处的巧克力成本。每个巧克力都对应一个不同的类型，最初，位于下标 `i` 的巧克力就对应第 `i` 个类型。

在一步操作中，你可以用成本 `x` 执行下述行为：

- 同时修改所有巧克力的类型，将巧克力的类型 `ith` 修改为类型 `((i + 1) mod n)th`。

假设你可以执行任意次操作，请返回收集所有类型巧克力所需的最小成本。

**示例 1：**

```
输入：nums = [20,1,15], x = 5
输出：13
解释：最开始，巧克力的类型分别是 [0,1,2] 。我们可以用成本 1 购买第 1 个类型的巧克力。
接着，我们用成本 5 执行一次操作，巧克力的类型变更为 [1,2,0] 。我们可以用成本 1 购买第 2 个类型的巧克力。
然后，我们用成本 5 执行一次操作，巧克力的类型变更为 [2,0,1] 。我们可以用成本 1 购买第 0 个类型的巧克力。
因此，收集所有类型的巧克力需要的总成本是 (1 + 5 + 1 + 5 + 1) = 13 。可以证明这是一种最优方案。
```

**示例 2：**

```
输入：nums = [1,2,3], x = 4
输出：6
解释：我们将会按最初的成本收集全部三个类型的巧克力，而不需执行任何操作。因此，收集所有类型的巧克力需要的总成本是 1 + 2 + 3 = 6 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- `1 <= x <= 109`

## English Statement

You are given a **0-indexed** integer array `nums` of size `n` representing the cost of collecting different chocolates. The cost of collecting the chocolate at the index `i` is `nums[i]`. Each chocolate is of a different type, and initially, the chocolate at the index `i` is of `ith` type.

In one operation, you can do the following with an incurred **cost** of `x`:

- Simultaneously change the chocolate of `ith` type to `((i + 1) mod n)th` type for all chocolates.

Return *the minimum cost to collect chocolates of all types, given that you can perform as many operations as you would like.*

**Example 1:**

```
Input: nums = [20,1,15], x = 5
Output: 13
Explanation: Initially, the chocolate types are [0,1,2]. We will buy the 1st type of chocolate at a cost of 1.
Now, we will perform the operation at a cost of 5, and the types of chocolates will become [1,2,0]. We will buy the 2nd type of chocolate at a cost of 1.
Now, we will again perform the operation at a cost of 5, and the chocolate types will become [2,0,1]. We will buy the 0th type of chocolate at a cost of 1. 
Thus, the total cost will become (1 + 5 + 1 + 5 + 1) = 13. We can prove that this is optimal.
```

**Example 2:**

```
Input: nums = [1,2,3], x = 4
Output: 6
Explanation: We will collect all three types of chocolates at their own price without performing any operations. Therefore, the total cost is 1 + 2 + 3 = 6.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 109`
- `1 <= x <= 109`

## Hints

- How many maximum rotations will be needed?
- The array will be rotated for a max of N times, so try all possibilities as N = 1000.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums: List[int], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(vector<int>& nums, int x) {
        
    }
};
```
