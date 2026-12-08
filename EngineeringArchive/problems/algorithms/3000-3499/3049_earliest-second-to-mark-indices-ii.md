---
id: "3049"
slug: "earliest-second-to-mark-indices-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","binary-search","heap-priority-queue"]
ac_rate: 26.897060632148566
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/earliest-second-to-mark-indices-ii/"
leetcode_com_url: "https://leetcode.com/problems/earliest-second-to-mark-indices-ii/"
---

# 3049. 标记所有下标的最早秒数 II / Earliest Second to Mark Indices II

## 中文题目

给你两个下标从 **1** 开始的整数数组 `nums` 和 `changeIndices` ，数组的长度分别为 `n` 和 `m` 。

一开始，`nums` 中所有下标都是未标记的，你的任务是标记 `nums` 中 **所有** 下标。

从第 `1` 秒到第 `m` 秒（**包括** 第 `m` 秒），对于每一秒 `s` ，你可以执行以下操作 **之一** ：

- 选择范围 `[1, n]` 中的一个下标 `i` ，并且将 `nums[i]` **减少** `1` 。
- 将 `nums[changeIndices[s]]` 设置成任意的 **非负** 整数。
- 选择范围 `[1, n]` 中的一个下标 `i` ， 满足 `nums[i]` **等于** `0`, 并 **标记** 下标 `i` 。
- 什么也不做。

请你返回范围 `[1, m]` 中的一个整数，表示最优操作下，标记 `nums` 中 **所有** 下标的 **最早秒数** ，如果无法标记所有下标，返回 `-1` 。

**示例 1：**

```
输入：nums = [3,2,3], changeIndices = [1,3,2,2,2,2,3]
输出：6
解释：这个例子中，我们总共有 7 秒。按照以下操作标记所有下标：
第 1 秒：将 nums[changeIndices[1]] 变为 0 。nums 变为 [0,2,3] 。
第 2 秒：将 nums[changeIndices[2]] 变为 0 。nums 变为 [0,2,0] 。
第 3 秒：将 nums[changeIndices[3]] 变为 0 。nums 变为 [0,0,0] 。
第 4 秒：标记下标 1 ，因为 nums[1] 等于 0 。
第 5 秒：标记下标 2 ，因为 nums[2] 等于 0 。
第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
现在所有下标已被标记。
最早可以在第 6 秒标记所有下标。
所以答案是 6 。
```

**示例 2：**

```
输入：nums = [0,0,1,2], changeIndices = [1,2,1,2,1,2,1,2]
输出：7
解释：这个例子中，我们总共有 8 秒。按照以下操作标记所有下标：
第 1 秒：标记下标 1 ，因为 nums[1] 等于 0 。
第 2 秒：标记下标 2 ，因为 nums[2] 等于 0 。
第 3 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,1] 。
第 4 秒：将 nums[4] 减少 1 。nums 变为 [0,0,1,0] 。
第 5 秒：将 nums[3] 减少 1 。nums 变为 [0,0,0,0] 。
第 6 秒：标记下标 3 ，因为 nums[3] 等于 0 。
第 7 秒：标记下标 4 ，因为 nums[4] 等于 0 。
现在所有下标已被标记。
最早可以在第 7 秒标记所有下标。
所以答案是 7 。
```

**示例 3：**

```
输入：nums = [1,2,3], changeIndices = [1,2,3]
输出：-1
解释：这个例子中，无法标记所有下标，因为我们没有足够的秒数。
所以答案是 -1 。
```

**提示：**

- `1 <= n == nums.length <= 5000`
- `0 <= nums[i] <= 109`
- `1 <= m == changeIndices.length <= 5000`
- `1 <= changeIndices[i] <= n`

## English Statement

You are given two **1-indexed** integer arrays, `nums` and, `changeIndices`, having lengths `n` and `m`, respectively.

Initially, all indices in `nums` are unmarked. Your task is to mark **all** indices in `nums`.

In each second, `s`, in order from `1` to `m` (**inclusive**), you can perform **one** of the following operations:

- Choose an index `i` in the range `[1, n]` and **decrement** `nums[i]` by `1`.
- Set `nums[changeIndices[s]]` to any **non-negative** value.
- Choose an index `i` in the range `[1, n]`, where `nums[i]` is **equal** to `0`, and **mark** index `i`.
- Do nothing.

Return *an integer denoting the **earliest second** in the range* `[1, m]` *when **all** indices in* `nums` *can be marked by choosing operations optimally, or* `-1` *if it is impossible.*

**Example 1:**

```
Input: nums = [3,2,3], changeIndices = [1,3,2,2,2,2,3]
Output: 6
Explanation: In this example, we have 7 seconds. The following operations can be performed to mark all indices:
Second 1: Set nums[changeIndices[1]] to 0. nums becomes [0,2,3].
Second 2: Set nums[changeIndices[2]] to 0. nums becomes [0,2,0].
Second 3: Set nums[changeIndices[3]] to 0. nums becomes [0,0,0].
Second 4: Mark index 1, since nums[1] is equal to 0.
Second 5: Mark index 2, since nums[2] is equal to 0.
Second 6: Mark index 3, since nums[3] is equal to 0.
Now all indices have been marked.
It can be shown that it is not possible to mark all indices earlier than the 6th second.
Hence, the answer is 6.
```

**Example 2:**

```
Input: nums = [0,0,1,2], changeIndices = [1,2,1,2,1,2,1,2]
Output: 7
Explanation: In this example, we have 8 seconds. The following operations can be performed to mark all indices:
Second 1: Mark index 1, since nums[1] is equal to 0.
Second 2: Mark index 2, since nums[2] is equal to 0.
Second 3: Decrement index 4 by one. nums becomes [0,0,1,1].
Second 4: Decrement index 4 by one. nums becomes [0,0,1,0].
Second 5: Decrement index 3 by one. nums becomes [0,0,0,0].
Second 6: Mark index 3, since nums[3] is equal to 0.
Second 7: Mark index 4, since nums[4] is equal to 0.
Now all indices have been marked.
It can be shown that it is not possible to mark all indices earlier than the 7th second.
Hence, the answer is 7.
```

**Example 3:**

```
Input: nums = [1,2,3], changeIndices = [1,2,3]
Output: -1
Explanation: In this example, it can be shown that it is impossible to mark all indices, as we don't have enough seconds. 
Hence, the answer is -1.
```

**Constraints:**

- `1 <= n == nums.length <= 5000`
- `0 <= nums[i] <= 109`
- `1 <= m == changeIndices.length <= 5000`
- `1 <= changeIndices[i] <= n`

## Hints

- We need at least `n` seconds, and at most `sum(nums[i]) + n` seconds.
- We can binary search the earliest second where all indices can be marked.
- If there is an operation where we change `nums[changeIndices[i]]` to a non-negative value, it is best for it to satisfy the following constraints:

  - `nums[changeIndices[i]]` should not be equal to `0`.
  - `nums[changeIndices[i]]` should be changed to `0`.
  - It should be the first position where `changeIndices[i]` occurs in `changeIndices`.
  - There should be another second, `j`, where `changeIndices[i]` will be marked. `j` is in the range `[i + 1, m]`.
- Let `time_needed = sum(nums[i]) + n`. To check if we can mark all indices at some second `x`, we need to make `time_needed <= x`, using non-negative change operations as described previously.
- Using a non-negative change operation on some `nums[changeIndices[i]]` that satisfies the constraints described previously reduces `time_needed` by `nums[changeIndices[i]] - 1`. So, we need to maximize the sum of `(nums[changeIndices[i]] - 1)` while ensuring that the non-negative change operations still satisfy the constraints.
- Maximizing the sum of `(nums[changeIndices[i]] - 1)` can be done greedily using a min-priority queue and going in reverse starting from second `x` to second `1`, maximizing the sum of the values in the priority queue and ensuring that for every non-negative change operation on `nums[changeIndices[i]]` chosen, there is another second `j` in the range `[i + 1, x]` where `changeIndices[i]` can be marked.
- The answer is the first value of `x` in the range `[1, m]` where it is possible to make `time_needed <= x`, or `-1` if there is no such second.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def earliestSecondToMarkIndices(self, nums: List[int], changeIndices: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int earliestSecondToMarkIndices(vector<int>& nums, vector<int>& changeIndices) {
        
    }
};
```
