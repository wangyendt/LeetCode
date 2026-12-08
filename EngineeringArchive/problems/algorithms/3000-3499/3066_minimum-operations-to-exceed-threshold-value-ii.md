---
id: "3066"
slug: "minimum-operations-to-exceed-threshold-value-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","simulation","heap-priority-queue"]
ac_rate: 47.41306949082921
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-exceed-threshold-value-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-exceed-threshold-value-ii/"
---

# 3066. 超过阈值的最少操作数 II / Minimum Operations to Exceed Threshold Value II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。

你可以对 `nums` 执行一些操作，在一次操作中，你可以：

- 选择 `nums` 中 **最小** 的两个整数 `x` 和 `y` 。
- 将 `x` 和 `y` 从 `nums` 中删除。
- 将 `min(x, y) * 2 + max(x, y)` 添加到数组中的任意位置。

**注意，**只有当 `nums` **至少** 包含两个元素时，你才可以执行以上操作。

你需要使数组中的所有元素都 **大于或等于** `k` ，请你返回需要的 **最少** 操作次数。

**示例 1：**

**输入：**nums = \[2,11,10,1,3\], k = 10

**输出：**2

**解释：**

1. 第一次操作中，我们删除元素 1 和 2 ，然后添加 `1 * 2 + 2` 到 `nums` 中，`nums` 变为 `[4, 11, 10, 3]` 。
2. 第二次操作中，我们删除元素 3 和 4 ，然后添加 `3 * 2 + 4` 到 `nums` 中，`nums` 变为 `[10, 11, 10]` 。

此时，数组中的所有元素都大于等于 10 ，所以我们停止操作。

可以证明使数组中所有元素都大于等于 10 需要的最少操作次数为 2 。

**示例 2：**

**输入：**nums = \[1,1,2,4,9\], k = 20

**输出：**4

**解释：**

1. 第一次操作后，`nums` 变为 `[2, 4, 9, 3]`。
2. 第二次操作后，`nums` 变为 `[7, 4, 9]`。
3. 第三次操作后，`nums` 变为 `[15, 9]`。
4. 第四次操作后，`nums` 变为 `[33]`。

此时，`nums` 中的所有元素都大于等于 20 ，所以我们停止操作。

可以证明使数组中所有元素都大于等于 20 需要的最少操作次数为 4 。

**提示：**

- `2 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- 输入保证答案一定存在，也就是说，在进行某些次数的操作后，数组中所有元素都大于等于 `k` 。

## English Statement

You are given a **0-indexed** integer array `nums`, and an integer `k`.

You are allowed to perform some operations on `nums`, where in a single operation, you can:

- Select the two **smallest** integers `x` and `y` from `nums`.
- Remove `x` and `y` from `nums`.
- Insert `(min(x, y) * 2 + max(x, y))` at any position in the array.

**Note** that you can only apply the described operation if `nums` contains **at least** two elements.

Return the **minimum** number of operations needed so that all elements of the array are **greater than or equal to** `k`.

**Example 1:**

**Input:** nums = \[2,11,10,1,3\], k = 10

**Output:** 2

**Explanation:**

1. In the first operation, we remove elements 1 and 2, then add `1 * 2 + 2` to `nums`. `nums` becomes equal to `[4, 11, 10, 3]`.
2. In the second operation, we remove elements 3 and 4, then add `3 * 2 + 4` to `nums`. `nums` becomes equal to `[10, 11, 10]`.

At this stage, all the elements of nums are greater than or equal to 10 so we can stop.

It can be shown that 2 is the minimum number of operations needed so that all elements of the array are greater than or equal to 10.

**Example 2:**

**Input:** nums = \[1,1,2,4,9\], k = 20

**Output:** 4

**Explanation:**

1. After one operation, `nums` becomes equal to `[2, 4, 9, 3]`.
2. After two operations, `nums` becomes equal to `[7, 4, 9]`.
3. After three operations, `nums` becomes equal to `[15, 9]`.
4. After four operations, `nums` becomes equal to `[33]`.

At this stage, all the elements of `nums` are greater than 20 so we can stop.

It can be shown that 4 is the minimum number of operations needed so that all elements of the array are greater than or equal to 20.

**Constraints:**

- `2 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- The input is generated such that an answer always exists. That is, after performing some number of operations, all elements of the array are greater than or equal to `k`.

## Hints

- Use priority queue to keep track of minimum elements.
- Remove the minimum two elements, perform the operation, and insert the resulting number into the priority queue.

## Similar Questions

- [将数组和减半的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-halve-array-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums, int k) {
        
    }
};
```
