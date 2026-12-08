---
id: "3048"
slug: "earliest-second-to-mark-indices-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 49.12693592468873
likes: 51
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/earliest-second-to-mark-indices-i/"
leetcode_com_url: "https://leetcode.com/problems/earliest-second-to-mark-indices-i/"
---

# 3048. 标记所有下标的最早秒数 I / Earliest Second to Mark Indices I

## 中文题目

给你两个下标从 **1** 开始的整数数组 `nums` 和 `changeIndices` ，数组的长度分别为 `n` 和 `m` 。

一开始，`nums` 中所有下标都是未标记的，你的任务是标记 `nums` 中 **所有** 下标。

从第 `1` 秒到第 `m` 秒（**包括** 第 `m` 秒），对于每一秒 `s` ，你可以执行以下操作 **之一** ：

- 选择范围 `[1, n]` 中的一个下标 `i` ，并且将 `nums[i]` **减少** `1` 。
- 如果 `nums[changeIndices[s]]` **等于** `0` ，**标记** 下标 `changeIndices[s]` 。
- 什么也不做。

请你返回范围 `[1, m]` 中的一个整数，表示最优操作下，标记 `nums` 中 **所有** 下标的 **最早秒数** ，如果无法标记所有下标，返回 `-1` 。

**示例 1：**

```
输入：nums = [2,2,0], changeIndices = [2,2,2,2,3,2,2,1]
输出：8
解释：这个例子中，我们总共有 8 秒。按照以下操作标记所有下标：
第 1 秒：选择下标 1 ，将 nums[1] 减少 1 。nums 变为 [1,2,0] 。
第 2 秒：选择下标 1 ，将 nums[1] 减少 1 。nums 变为 [0,2,0] 。
第 3 秒：选择下标 2 ，将 nums[2] 减少 1 。nums 变为 [0,1,0] 。
第 4 秒：选择下标 2 ，将 nums[2] 减少 1 。nums 变为 [0,0,0] 。
第 5 秒，标​​​​​记 changeIndices[5] ，也就是标记下标 3 ，因为 nums[3] 等于 0 。
第 6 秒，标​​​​​记 changeIndices[6] ，也就是标记下标 2 ，因为 nums[2] 等于 0 。
第 7 秒，什么也不做。
第 8 秒，标记 changeIndices[8] ，也就是标记下标 1 ，因为 nums[1] 等于 0 。
现在所有下标已被标记。
最早可以在第 8 秒标记所有下标。
所以答案是 8 。
```

**示例 2：**

```
输入：nums = [1,3], changeIndices = [1,1,1,2,1,1,1]
输出：6
解释：这个例子中，我们总共有 7 秒。按照以下操作标记所有下标：
第 1 秒：选择下标 2 ，将 nums[2] 减少 1 。nums 变为 [1,2] 。
第 2 秒：选择下标 2 ，将 nums[2] 减少 1 。nums 变为 [1,1] 。
第 3 秒：选择下标 2 ，将 nums[2] 减少 1 。nums 变为 [1,0] 。
第 4 秒：标​​​​​记 changeIndices[4] ，也就是标记下标 2 ，因为 nums[2] 等于 0 。
第 5 秒：选择下标 1 ，将 nums[1] 减少 1 。nums 变为 [0,0] 。
第 6 秒：标​​​​​记 changeIndices[6] ，也就是标记下标 1 ，因为 nums[1] 等于 0 。
现在所有下标已被标记。
最早可以在第 6 秒标记所有下标。
所以答案是 6 。
```

**示例 3：**

```
Input: nums = [0,1], changeIndices = [2,2,2]
Output: -1
Explanation: 这个例子中，无法标记所有下标，因为下标 1 不在 changeIndices 中。
所以答案是 -1 。
```

**提示：**

- `1 <= n == nums.length <= 2000`
- `0 <= nums[i] <= 109`
- `1 <= m == changeIndices.length <= 2000`
- `1 <= changeIndices[i] <= n`

## English Statement

You are given two **1-indexed** integer arrays, `nums` and, `changeIndices`, having lengths `n` and `m`, respectively.

Initially, all indices in `nums` are unmarked. Your task is to mark **all** indices in `nums`.

In each second, `s`, in order from `1` to `m` (**inclusive**), you can perform **one** of the following operations:

- Choose an index `i` in the range `[1, n]` and **decrement** `nums[i]` by `1`.
- If `nums[changeIndices[s]]` is **equal** to `0`, **mark** the index `changeIndices[s]`.
- Do nothing.

Return *an integer denoting the **earliest second** in the range* `[1, m]` *when **all** indices in* `nums` *can be marked by choosing operations optimally, or* `-1` *if it is impossible.*

**Example 1:**

```
Input: nums = [2,2,0], changeIndices = [2,2,2,2,3,2,2,1]
Output: 8
Explanation: In this example, we have 8 seconds. The following operations can be performed to mark all indices:
Second 1: Choose index 1 and decrement nums[1] by one. nums becomes [1,2,0].
Second 2: Choose index 1 and decrement nums[1] by one. nums becomes [0,2,0].
Second 3: Choose index 2 and decrement nums[2] by one. nums becomes [0,1,0].
Second 4: Choose index 2 and decrement nums[2] by one. nums becomes [0,0,0].
Second 5: Mark the index changeIndices[5], which is marking index 3, since nums[3] is equal to 0.
Second 6: Mark the index changeIndices[6], which is marking index 2, since nums[2] is equal to 0.
Second 7: Do nothing.
Second 8: Mark the index changeIndices[8], which is marking index 1, since nums[1] is equal to 0.
Now all indices have been marked.
It can be shown that it is not possible to mark all indices earlier than the 8th second.
Hence, the answer is 8.
```

**Example 2:**

```
Input: nums = [1,3], changeIndices = [1,1,1,2,1,1,1]
Output: 6
Explanation: In this example, we have 7 seconds. The following operations can be performed to mark all indices:
Second 1: Choose index 2 and decrement nums[2] by one. nums becomes [1,2].
Second 2: Choose index 2 and decrement nums[2] by one. nums becomes [1,1].
Second 3: Choose index 2 and decrement nums[2] by one. nums becomes [1,0].
Second 4: Mark the index changeIndices[4], which is marking index 2, since nums[2] is equal to 0.
Second 5: Choose index 1 and decrement nums[1] by one. nums becomes [0,0].
Second 6: Mark the index changeIndices[6], which is marking index 1, since nums[1] is equal to 0.
Now all indices have been marked.
It can be shown that it is not possible to mark all indices earlier than the 6th second.
Hence, the answer is 6.
```

**Example 3:**

```
Input: nums = [0,1], changeIndices = [2,2,2]
Output: -1
Explanation: In this example, it is impossible to mark all indices because index 1 isn't in changeIndices.
Hence, the answer is -1.
```

**Constraints:**

- `1 <= n == nums.length <= 2000`
- `0 <= nums[i] <= 109`
- `1 <= m == changeIndices.length <= 2000`
- `1 <= changeIndices[i] <= n`

## Hints

- Consider using binary search.
- Suppose the `answer <= x`; we can mark each index as late as possible. Namely, mark each index at the last occurrence in the array `changeIndices[1..x]`.
- When marking an index, which is the last occurrence at the second `i`, we check whether we have a sufficient number of decrement operations to mark all the previous indices whose last occurrences have already been marked, and the current index, i.e., `i - sum_of_marked_indices_values - cnt_of_marked_indices >= nums[changeIndices[i]]`.
- The answer is the earliest second when all indices can be marked after running the binary search or `-1` if there is no such second.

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
