---
id: "45"
slug: "jump-game-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","dynamic-programming"]
ac_rate: 46.23532536307094
likes: 3129
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/jump-game-ii/"
leetcode_com_url: "https://leetcode.com/problems/jump-game-ii/"
---

# 45. 跳跃游戏 II / Jump Game II

## 中文题目

给定一个长度为 `n` 的 **0 索引**整数数组 `nums`。初始位置在下标 0。

每个元素 `nums[i]` 表示从索引 `i` 向后跳转的最大长度。换句话说，如果你在索引 `i` 处，你可以跳转到任意 `(i + j)` 处：

- `0 <= j <= nums[i]` 且
- `i + j < n`

返回到达 `n - 1` 的最小跳跃次数。测试用例保证可以到达 `n - 1`。

**示例 1:**

```
输入: nums = [2,3,1,1,4]
输出: 2
解释: 跳到最后一个位置的最小跳跃数是 2。
     从下标为 0 跳到下标为 1 的位置，跳 1 步，然后跳 3 步到达数组的最后一个位置。
```

**示例 2:**

```
输入: nums = [2,3,0,1,4]
输出: 2
```

**提示:**

- `1 <= nums.length <= 104`
- `0 <= nums[i] <= 1000`
- 题目保证可以到达 `n - 1`

## English Statement

You are given a **0-indexed** array of integers `nums` of length `n`. You are initially positioned at index 0.

Each element `nums[i]` represents the maximum length of a forward jump from index `i`. In other words, if you are at index `i`, you can jump to any index `(i + j)` where:

- `0 <= j <= nums[i]` and
- `i + j < n`

Return *the minimum number of jumps to reach index* `n - 1`. The test cases are generated such that you can reach index `n - 1`.

**Example 1:**

```
Input: nums = [2,3,1,1,4]
Output: 2
Explanation: The minimum number of jumps to reach the last index is 2. Jump 1 step from index 0 to 1, then 3 steps to the last index.
```

**Example 2:**

```
Input: nums = [2,3,0,1,4]
Output: 2
```

**Constraints:**

- `1 <= nums.length <= 104`
- `0 <= nums[i] <= 1000`
- It's guaranteed that you can reach `nums[n - 1]`.

## Hints

_No hints available._

## Similar Questions

- [跳跃游戏](https://leetcode.cn/problems/jump-game/) (Medium)
- [跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii/) (Medium)
- [跳跃游戏 VII](https://leetcode.cn/problems/jump-game-vii/) (Medium)
- [跳跃游戏 VIII](https://leetcode.cn/problems/jump-game-viii/) (Medium)
- [网格图中最少访问的格子数](https://leetcode.cn/problems/minimum-number-of-visited-cells-in-a-grid/) (Hard)
- [达到末尾下标所需的最大跳跃次数](https://leetcode.cn/problems/maximum-number-of-jumps-to-reach-the-last-index/) (Medium)
- [访问数组中的位置使分数最大](https://leetcode.cn/problems/visit-array-positions-to-maximize-score/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def jump(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int jump(vector<int>& nums) {
        
    }
};
```
