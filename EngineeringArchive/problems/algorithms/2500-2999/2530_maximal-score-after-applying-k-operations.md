---
id: "2530"
slug: "maximal-score-after-applying-k-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","heap-priority-queue"]
ac_rate: 55.797027613211256
likes: 102
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximal-score-after-applying-k-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximal-score-after-applying-k-operations/"
---

# 2530. 执行 K 次操作后的最大分数 / Maximal Score After Applying K Operations

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。你的 **起始分数** 为 `0` 。

在一步 **操作** 中：

1. 选出一个满足 `0 <= i < nums.length` 的下标 `i` ，
2. 将你的 **分数** 增加 `nums[i]` ，并且
3. 将 `nums[i]` 替换为 `ceil(nums[i] / 3)` 。

返回在 **恰好** 执行 `k` 次操作后，你可能获得的最大分数。

向上取整函数 `ceil(val)` 的结果是大于或等于 `val` 的最小整数。

**示例 1：**

```
输入：nums = [10,10,10,10,10], k = 5
输出：50
解释：对数组中每个元素执行一次操作。最后分数是 10 + 10 + 10 + 10 + 10 = 50 。
```

**示例 2：**

```
输入：nums = [1,10,3,3,3], k = 3
输出：17
解释：可以执行下述操作：
第 1 步操作：选中 i = 1 ，nums 变为 [1,4,3,3,3] 。分数增加 10 。
第 2 步操作：选中 i = 1 ，nums 变为 [1,2,3,3,3] 。分数增加 4 。
第 3 步操作：选中 i = 2 ，nums 变为 [1,2,1,3,3] 。分数增加 3 。
最后分数是 10 + 4 + 3 = 17 。
```

**提示：**

- `1 <= nums.length, k <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `k`. You have a **starting score** of `0`.

In one **operation**:

1. choose an index `i` such that `0 <= i < nums.length`,
2. increase your **score** by `nums[i]`, and
3. replace `nums[i]` with `ceil(nums[i] / 3)`.

Return *the maximum possible **score** you can attain after applying **exactly*** `k` *operations*.

The ceiling function `ceil(val)` is the least integer greater than or equal to `val`.

**Example 1:**

```
Input: nums = [10,10,10,10,10], k = 5
Output: 50
Explanation: Apply the operation to each array element exactly once. The final score is 10 + 10 + 10 + 10 + 10 = 50.
```

**Example 2:**

```
Input: nums = [1,10,3,3,3], k = 3
Output: 17
Explanation: You can do the following operations:
Operation 1: Select i = 1, so nums becomes [1,4,3,3,3]. Your score increases by 10.
Operation 2: Select i = 1, so nums becomes [1,2,3,3,3]. Your score increases by 4.
Operation 3: Select i = 2, so nums becomes [1,2,1,3,3]. Your score increases by 3.
The final score is 10 + 4 + 3 = 17.
```

**Constraints:**

- `1 <= nums.length, k <= 105`
- `1 <= nums[i] <= 109`

## Hints

- It is always optimal to select the greatest element in the array.
- Use a heap to query for the maximum in O(log n) time.

## Similar Questions

- [滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum/) (Hard)
- [移除石子使总数最小](https://leetcode.cn/problems/remove-stones-to-minimize-the-total/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxKelements(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxKelements(vector<int>& nums, int k) {
        
    }
};
```
