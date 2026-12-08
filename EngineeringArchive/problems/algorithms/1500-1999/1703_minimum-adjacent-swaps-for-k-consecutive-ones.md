---
id: "1703"
slug: "minimum-adjacent-swaps-for-k-consecutive-ones"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","prefix-sum","sliding-window"]
ac_rate: 55.47729532648326
likes: 178
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-adjacent-swaps-for-k-consecutive-ones/"
leetcode_com_url: "https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/"
---

# 1703. 得到连续 K 个 1 的最少相邻交换次数 / Minimum Adjacent Swaps for K Consecutive Ones

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。 `nums` 仅包含 `0` 和 `1` 。每一次移动，你可以选择 **相邻** 两个数字并将它们交换。

请你返回使 `nums` 中包含 `k` 个 **连续** `1` 的 **最少** 交换次数。

**示例 1：**

```
输入：nums = [1,0,0,1,0,1], k = 2
输出：1
解释：在第一次操作时，nums 可以变成 [1,0,0,0,1,1] 得到连续两个 1 。
```

**示例 2：**

```
输入：nums = [1,0,0,0,0,0,1,1], k = 3
输出：5
解释：通过 5 次操作，最左边的 1 可以移到右边直到 nums 变为 [0,0,0,0,0,1,1,1] 。
```

**示例 3：**

```
输入：nums = [1,1,0,1], k = 2
输出：0
解释：nums 已经有连续 2 个 1 了。
```

**提示：**

- `1 <= nums.length <= 105`
- `nums[i]` 要么是 `0` ，要么是 `1` 。
- `1 <= k <= sum(nums)`

## English Statement

You are given an integer array, `nums`, and an integer `k`. `nums` comprises of only `0`'s and `1`'s. In one move, you can choose two **adjacent** indices and swap their values.

Return *the **minimum** number of moves required so that* `nums` *has* `k` ***consecutive*** `1`*'s*.

**Example 1:**

```
Input: nums = [1,0,0,1,0,1], k = 2
Output: 1
Explanation: In 1 move, nums could be [1,0,0,0,1,1] and have 2 consecutive 1's.
```

**Example 2:**

```
Input: nums = [1,0,0,0,0,0,1,1], k = 3
Output: 5
Explanation: In 5 moves, the leftmost 1 can be shifted right until nums = [0,0,0,0,0,1,1,1].
```

**Example 3:**

```
Input: nums = [1,1,0,1], k = 2
Output: 0
Explanation: nums already has 2 consecutive 1's.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is `0` or `1`.
- `1 <= k <= sum(nums)`

## Hints

- Choose k 1s and determine how many steps are required to move them into 1 group.
- Maintain a sliding window of k 1s, and maintain the steps required to group them.
- When you slide the window across, should you move the group to the right? Once you move the group to the right, it will never need to slide to the left again.

## Similar Questions

- [最少交换次数来组合所有的 1](https://leetcode.cn/problems/minimum-swaps-to-group-all-1s-together/) (Medium)
- [使数组连续的最少操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-continuous/) (Hard)
- [生成有效数组的最少交换次数](https://leetcode.cn/problems/minimum-adjacent-swaps-to-make-a-valid-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMoves(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMoves(vector<int>& nums, int k) {
        
    }
};
```
