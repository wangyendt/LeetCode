---
id: "2221"
slug: "find-triangular-sum-of-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","combinatorics","number-theory","simulation"]
ac_rate: 79.56594031679356
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-triangular-sum-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-triangular-sum-of-an-array/"
---

# 2221. 数组的三角和 / Find Triangular Sum of an Array

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，其中 `nums[i]` 是 `0` 到 `9` 之间（两者都包含）的一个数字。

`nums` 的 **三角和** 是执行以下操作以后最后剩下元素的值：

1. `nums` 初始包含 `n` 个元素。如果 `n == 1` ，**终止** 操作。否则，**创建** 一个新的下标从 **0** 开始的长度为 `n - 1` 的整数数组 `newNums` 。
2. 对于满足 `0 <= i < n - 1` 的下标 `i` ，`newNums[i]` **赋值** 为 `(nums[i] + nums[i+1]) % 10` ，`%` 表示取余运算。
3. 将 `newNums` **替换** 数组 `nums` 。
4. 从步骤 1 开始 **重复** 整个过程。

请你返回 `nums` 的三角和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/02/22/ex1drawio.png)

```
输入：nums = [1,2,3,4,5]
输出：8
解释：
上图展示了得到数组三角和的过程。
```

**示例 2：**

```
输入：nums = [5]
输出：5
解释：
由于 nums 中只有一个元素，数组的三角和为这个元素自己。
```

**提示：**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 9`

## English Statement

You are given a **0-indexed** integer array `nums`, where `nums[i]` is a digit between `0` and `9` (**inclusive**).

The **triangular sum** of `nums` is the value of the only element present in `nums` after the following process terminates:

1. Let `nums` comprise of `n` elements. If `n == 1`, **end** the process. Otherwise, **create** a new **0-indexed** integer array `newNums` of length `n - 1`.
2. For each index `i`, where `0 <= i < n - 1`, **assign** the value of `newNums[i]` as `(nums[i] + nums[i+1]) % 10`, where `%` denotes modulo operator.
3. **Replace** the array `nums` with `newNums`.
4. **Repeat** the entire process starting from step 1.

Return *the triangular sum of* `nums`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/02/22/ex1drawio.png)

```
Input: nums = [1,2,3,4,5]
Output: 8
Explanation:
The above diagram depicts the process from which we obtain the triangular sum of the array.
```

**Example 2:**

```
Input: nums = [5]
Output: 5
Explanation:
Since there is only one element in nums, the triangular sum is the value of that element itself.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `0 <= nums[i] <= 9`

## Hints

- Try simulating the entire process.
- To reduce space, use a temporary array to update nums in every step instead of creating a new array at each step.

## Similar Questions

- [杨辉三角 II](https://leetcode.cn/problems/pascals-triangle-ii/) (Easy)
- [计算字符串的数字和](https://leetcode.cn/problems/calculate-digit-sum-of-a-string/) (Easy)
- [极大极小游戏](https://leetcode.cn/problems/min-max-game/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def triangularSum(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int triangularSum(vector<int>& nums) {
        
    }
};
```
