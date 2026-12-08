---
id: "1770"
slug: "maximum-score-from-performing-multiplication-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 46.25608632714831
likes: 131
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-score-from-performing-multiplication-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-score-from-performing-multiplication-operations/"
---

# 1770. 执行乘法运算的最大分数 / Maximum Score from Performing Multiplication Operations

## 中文题目

给你两个长度分别 `n` 和 `m` 的整数数组 `nums` 和 `multipliers` ，其中 `n >= m` ，数组下标 **从 1 开始** 计数。

初始时，你的分数为 `0` 。你需要执行恰好 `m` 步操作。在第 `i` 步操作（**从 1 开始** 计数）中，需要：

- 选择数组 `nums` **开头处或者末尾处** 的整数 `x` 。
- 你获得 `multipliers[i] * x` 分，并累加到你的分数中。
- 将 `x` 从数组 `nums` 中移除。

在执行 `m` 步操作后，返回 **最大** 分数*。*

**示例 1：**

```
输入：nums = [1,2,3], multipliers = [3,2,1]
输出：14
解释：一种最优解决方案如下：
- 选择末尾处的整数 3 ，[1,2,3] ，得 3 * 3 = 9 分，累加到分数中。
- 选择末尾处的整数 2 ，[1,2] ，得 2 * 2 = 4 分，累加到分数中。
- 选择末尾处的整数 1 ，[1] ，得 1 * 1 = 1 分，累加到分数中。
总分数为 9 + 4 + 1 = 14 。
```

**示例 2：**

```
输入：nums = [-5,-3,-3,-2,7,1], multipliers = [-10,-5,3,4,6]
输出：102
解释：一种最优解决方案如下：
- 选择开头处的整数 -5 ，[-5,-3,-3,-2,7,1] ，得 -5 * -10 = 50 分，累加到分数中。
- 选择开头处的整数 -3 ，[-3,-3,-2,7,1] ，得 -3 * -5 = 15 分，累加到分数中。
- 选择开头处的整数 -3 ，[-3,-2,7,1] ，得 -3 * 3 = -9 分，累加到分数中。
- 选择末尾处的整数 1 ，[-2,7,1] ，得 1 * 4 = 4 分，累加到分数中。
- 选择末尾处的整数 7 ，[-2,7] ，得 7 * 6 = 42 分，累加到分数中。
总分数为 50 + 15 - 9 + 4 + 42 = 102 。
```

**提示：**

- `n == nums.length`
- `m == multipliers.length`
- `1 <= m <= 103`
- `m <= n <= 105`
- `-1000 <= nums[i], multipliers[i] <= 1000`

## English Statement

You are given two **0-indexed** integer arrays `nums` and `multipliers` of size `n` and `m` respectively, where `n >= m`.

You begin with a score of `0`. You want to perform **exactly** `m` operations. On the `ith` operation (**0-indexed**) you will:

- Choose one integer `x` from **either the start or the end** of the array `nums`.
- Add `multipliers[i] * x` to your score.

  - Note that `multipliers[0]` corresponds to the first operation, `multipliers[1]` to the second operation, and so on.
- Remove `x` from `nums`.

Return *the **maximum** score after performing* `m` *operations.*

**Example 1:**

```
Input: nums = [1,2,3], multipliers = [3,2,1]
Output: 14
Explanation: An optimal solution is as follows:
- Choose from the end, [1,2,3], adding 3 * 3 = 9 to the score.
- Choose from the end, [1,2], adding 2 * 2 = 4 to the score.
- Choose from the end, [1], adding 1 * 1 = 1 to the score.
The total score is 9 + 4 + 1 = 14.
```

**Example 2:**

```
Input: nums = [-5,-3,-3,-2,7,1], multipliers = [-10,-5,3,4,6]
Output: 102
Explanation: An optimal solution is as follows:
- Choose from the start, [-5,-3,-3,-2,7,1], adding -5 * -10 = 50 to the score.
- Choose from the start, [-3,-3,-2,7,1], adding -3 * -5 = 15 to the score.
- Choose from the start, [-3,-2,7,1], adding -3 * 3 = -9 to the score.
- Choose from the end, [-2,7,1], adding 1 * 4 = 4 to the score.
- Choose from the end, [-2,7], adding 7 * 6 = 42 to the score. 
The total score is 50 + 15 - 9 + 4 + 42 = 102.
```

**Constraints:**

- `n == nums.length`
- `m == multipliers.length`
- `1 <= m <= 300`
- `m <= n <= 105`
- `-1000 <= nums[i], multipliers[i] <= 1000`

## Hints

- At first glance, the solution seems to be greedy, but if you try to greedily take the largest value from the beginning or the end, this will not be optimal.
- You should try all scenarios but this will be costly.
- Memoizing the pre-visited states while trying all the possible scenarios will reduce the complexity, and hence dp is a perfect choice here.

## Similar Questions

- [可获得的最大点数](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards/) (Medium)
- [石子游戏 VII](https://leetcode.cn/problems/stone-game-vii/) (Medium)
- [购买物品的最大开销](https://leetcode.cn/problems/maximum-spending-after-buying-items/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, nums: List[int], multipliers: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumScore(vector<int>& nums, vector<int>& multipliers) {
        
    }
};
```
