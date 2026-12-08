---
id: "2614"
slug: "prime-in-diagonal"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math","matrix","number-theory"]
ac_rate: 45.03996003996004
likes: 50
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/prime-in-diagonal/"
leetcode_com_url: "https://leetcode.com/problems/prime-in-diagonal/"
---

# 2614. 对角线上的质数 / Prime In Diagonal

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `nums` 。

返回位于 `nums` 至少一条 **对角线** 上的最大 **质数** 。如果任一对角线上均不存在质数，返回 *0 。*

注意：

- 如果某个整数大于 `1` ，且不存在除 `1` 和自身之外的正整数因子，则认为该整数是一个质数。
- 如果存在整数 `i` ，使得 `nums[i][i] = val` 或者 `nums[i][nums.length - i - 1]= val` ，则认为整数 `val` 位于 `nums` 的一条对角线上。

![](https://assets.leetcode.com/uploads/2023/03/06/screenshot-2023-03-06-at-45648-pm.png)

在上图中，一条对角线是 **\[1,5,9\]** ，而另一条对角线是 **\[3,5,7\]** 。

**示例 1：**

```
输入：nums = [[1,2,3],[5,6,7],[9,10,11]]
输出：11
解释：数字 1、3、6、9 和 11 是所有 "位于至少一条对角线上" 的数字。由于 11 是最大的质数，故返回 11 。
```

**示例 2：**

```
输入：nums = [[1,2,3],[5,17,7],[9,11,10]]
输出：17
解释：数字 1、3、9、10 和 17 是所有满足"位于至少一条对角线上"的数字。由于 17 是最大的质数，故返回 17 。
```

**提示：**

- `1 <= nums.length <= 300`
- `nums.length == numsi.length`
- `1 <= nums[i][j] <= 4*106`

## English Statement

You are given a 0-indexed two-dimensional integer array `nums`.

Return *the largest **prime** number that lies on at least one of the **diagonals** of* `nums`. In case, no prime is present on any of the diagonals, return *0.*

Note that:

- An integer is **prime** if it is greater than `1` and has no positive integer divisors other than `1` and itself.
- An integer `val` is on one of the **diagonals** of `nums` if there exists an integer `i` for which `nums[i][i] = val` or an `i` for which `nums[i][nums.length - i - 1] = val`.

![](https://assets.leetcode.com/uploads/2023/03/06/screenshot-2023-03-06-at-45648-pm.png)

In the above diagram, one diagonal is **\[1,5,9\]** and another diagonal is **\[3,5,7\]**.

**Example 1:**

```
Input: nums = [[1,2,3],[5,6,7],[9,10,11]]
Output: 11
Explanation: The numbers 1, 3, 6, 9, and 11 are the only numbers present on at least one of the diagonals. Since 11 is the largest prime, we return 11.
```

**Example 2:**

```
Input: nums = [[1,2,3],[5,17,7],[9,11,10]]
Output: 17
Explanation: The numbers 1, 3, 9, 10, and 17 are all present on at least one of the diagonals. 17 is the largest prime, so we return 17.
```

**Constraints:**

- `1 <= nums.length <= 300`
- `nums.length == numsi.length`
- `1 <= nums[i][j] <= 4*106`

## Hints

- Iterate over the diagonals of the matrix and check for each element.
- Check if the element is prime or not in O(sqrt(n)) time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def diagonalPrime(self, nums: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int diagonalPrime(vector<vector<int>>& nums) {
        
    }
};
```
