---
id: "2770"
slug: "maximum-number-of-jumps-to-reach-the-last-index"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 47.554064993639415
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-jumps-to-reach-the-last-index/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-jumps-to-reach-the-last-index/"
---

# 2770. 达到末尾下标所需的最大跳跃次数 / Maximum Number of Jumps to Reach the Last Index

## 中文题目

给你一个下标从 **0** 开始、由 `n` 个整数组成的数组 `nums` 和一个整数 `target` 。

你的初始位置在下标 `0` 。在一步操作中，你可以从下标 `i` 跳跃到任意满足下述条件的下标 `j` ：

- `0 <= i < j < n`
- `-target <= nums[j] - nums[i] <= target`

返回到达下标 `n - 1` 处所需的 **最大跳跃次数** 。

如果无法到达下标 `n - 1` ，返回 `-1` 。

**示例 1：**

```
输入：nums = [1,3,6,4,1,2], target = 2
输出：3
解释：要想以最大跳跃次数从下标 0 到下标 n - 1 ，可以按下述跳跃序列执行操作：
- 从下标 0 跳跃到下标 1 。 
- 从下标 1 跳跃到下标 3 。 
- 从下标 3 跳跃到下标 5 。 
可以证明，从 0 到 n - 1 的所有方案中，不存在比 3 步更长的跳跃序列。因此，答案是 3 。 
```

**示例 2：**

```
输入：nums = [1,3,6,4,1,2], target = 3
输出：5
解释：要想以最大跳跃次数从下标 0 到下标 n - 1 ，可以按下述跳跃序列执行操作：
- 从下标 0 跳跃到下标 1 。 
- 从下标 1 跳跃到下标 2 。 
- 从下标 2 跳跃到下标 3 。 
- 从下标 3 跳跃到下标 4 。 
- 从下标 4 跳跃到下标 5 。 
可以证明，从 0 到 n - 1 的所有方案中，不存在比 5 步更长的跳跃序列。因此，答案是 5 。 
```

**示例 3：**

```
输入：nums = [1,3,6,4,1,2], target = 0
输出：-1
解释：可以证明不存在从 0 到 n - 1 的跳跃序列。因此，答案是 -1 。 
```

**提示：**

- `2 <= nums.length == n <= 1000`
- `-109 <= nums[i] <= 109`
- `0 <= target <= 2 * 109`

## English Statement

You are given a **0-indexed** array `nums` of `n` integers and an integer `target`.

You are initially positioned at index `0`. In one step, you can jump from index `i` to any index `j` such that:

- `0 <= i < j < n`
- `-target <= nums[j] - nums[i] <= target`

Return *the **maximum number of jumps** you can make to reach index* `n - 1`.

If there is no way to reach index `n - 1`, return `-1`.

**Example 1:**

```
Input: nums = [1,3,6,4,1,2], target = 2
Output: 3
Explanation: To go from index 0 to index n - 1 with the maximum number of jumps, you can perform the following jumping sequence:
- Jump from index 0 to index 1. 
- Jump from index 1 to index 3.
- Jump from index 3 to index 5.
It can be proven that there is no other jumping sequence that goes from 0 to n - 1 with more than 3 jumps. Hence, the answer is 3. 
```

**Example 2:**

```
Input: nums = [1,3,6,4,1,2], target = 3
Output: 5
Explanation: To go from index 0 to index n - 1 with the maximum number of jumps, you can perform the following jumping sequence:
- Jump from index 0 to index 1.
- Jump from index 1 to index 2.
- Jump from index 2 to index 3.
- Jump from index 3 to index 4.
- Jump from index 4 to index 5.
It can be proven that there is no other jumping sequence that goes from 0 to n - 1 with more than 5 jumps. Hence, the answer is 5. 
```

**Example 3:**

```
Input: nums = [1,3,6,4,1,2], target = 0
Output: -1
Explanation: It can be proven that there is no jumping sequence that goes from 0 to n - 1. Hence, the answer is -1. 
```

**Constraints:**

- `2 <= nums.length == n <= 1000`
- `-109 <= nums[i] <= 109`
- `0 <= target <= 2 * 109`

## Hints

- Use a dynamic programming approach.
- Define a dynamic programming array dp of size n, where dp\[i\] represents the maximum number of jumps from index 0 to index i.
- For each j iterate over all i < j. Set dp\[j\] = max(dp\[j\], dp\[i\] + 1) if -target <= nums\[j\] - nums\[i\] <= target.

## Similar Questions

- [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) (Medium)
- [青蛙过河](https://leetcode.cn/problems/frog-jump/) (Hard)
- [跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii/) (Medium)
- [跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv/) (Hard)
- [到家的最少跳跃次数](https://leetcode.cn/problems/minimum-jumps-to-reach-home/) (Medium)
- [跳跃游戏 VII](https://leetcode.cn/problems/jump-game-vii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumJumps(self, nums: List[int], target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumJumps(vector<int>& nums, int target) {
        
    }
};
```
