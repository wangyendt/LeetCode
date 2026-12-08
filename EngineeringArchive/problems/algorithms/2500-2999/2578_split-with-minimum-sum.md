---
id: "2578"
slug: "split-with-minimum-sum"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math","sorting"]
ac_rate: 80.82345545977012
likes: 96
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-with-minimum-sum/"
leetcode_com_url: "https://leetcode.com/problems/split-with-minimum-sum/"
---

# 2578. 最小和分割 / Split With Minimum Sum

## 中文题目

给你一个正整数 `num` ，请你将它分割成两个非负整数 `num1` 和 `num2` ，满足：

- `num1` 和 `num2` 直接连起来，得到 `num` 各数位的一个排列。

  - 换句话说，`num1` 和 `num2` 中所有数字出现的次数之和等于 `num` 中所有数字出现的次数。
- `num1` 和 `num2` 可以包含前导 0 。

请你返回 `num1` 和 `num2` 可以得到的和的 **最小** 值。

**注意：**

- `num` 保证没有前导 0 。
- `num1` 和 `num2` 中数位顺序可以与 `num` 中数位顺序不同。

**示例 1：**

```
输入：num = 4325
输出：59
解释：我们可以将 4325 分割成 num1 = 24 和 num2 = 35 ，和为 59 ，59 是最小和。
```

**示例 2：**

```
输入：num = 687
输出：75
解释：我们可以将 687 分割成 num1 = 68 和 num2 = 7 ，和为最优值 75 。
```

**提示：**

- `10 <= num <= 109`

## English Statement

Given a positive integer `num`, split it into two non-negative integers `num1` and `num2` such that:

- The concatenation of `num1` and `num2` is a permutation of `num`.

  - In other words, the sum of the number of occurrences of each digit in `num1` and `num2` is equal to the number of occurrences of that digit in `num`.
- `num1` and `num2` can contain leading zeros.

Return *the **minimum** possible sum of* `num1` *and* `num2`.

**Notes:**

- It is guaranteed that `num` does not contain any leading zeros.
- The order of occurrence of the digits in `num1` and `num2` may differ from the order of occurrence of `num`.

**Example 1:**

```
Input: num = 4325
Output: 59
Explanation: We can split 4325 so that num1 is 24 and num2 is 35, giving a sum of 59. We can prove that 59 is indeed the minimal possible sum.
```

**Example 2:**

```
Input: num = 687
Output: 75
Explanation: We can split 687 so that num1 is 68 and num2 is 7, which would give an optimal sum of 75.
```

**Constraints:**

- `10 <= num <= 109`

## Hints

- Sort the digits of num in non decreasing order.
- Assign digits to num1 and num2 alternatively.

## Similar Questions

- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [玩筹码](https://leetcode.cn/problems/minimum-cost-to-move-chips-to-the-same-position/) (Easy)
- [将数组分成两个数组并最小化数组和的差](https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) (Hard)
- [划分数组得到最小的值之和](https://leetcode.cn/problems/minimum-sum-of-values-by-dividing-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def splitNum(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int splitNum(int num) {
        
    }
};
```
