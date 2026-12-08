---
id: "2786"
slug: "visit-array-positions-to-maximize-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 51.01704545454545
likes: 81
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/visit-array-positions-to-maximize-score/"
leetcode_com_url: "https://leetcode.com/problems/visit-array-positions-to-maximize-score/"
---

# 2786. 访问数组中的位置使分数最大 / Visit Array Positions to Maximize Score

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个正整数 `x` 。

你 **一开始** 在数组的位置 `0` 处，你可以按照下述规则访问数组中的其他位置：

- 如果你当前在位置 `i` ，那么你可以移动到满足 `i < j` 的 **任意** 位置 `j` 。
- 对于你访问的位置 `i` ，你可以获得分数 `nums[i]` 。
- 如果你从位置 `i` 移动到位置 `j` 且 `nums[i]` 和 `nums[j]` 的 **奇偶性** 不同，那么你将失去分数 `x` 。

请你返回你能得到的 **最大** 得分之和。

**注意** ，你一开始的分数为 `nums[0]` 。

**示例 1：**

```
输入：nums = [2,3,6,1,9,2], x = 5
输出：13
解释：我们可以按顺序访问数组中的位置：0 -> 2 -> 3 -> 4 。
对应位置的值为 2 ，6 ，1 和 9 。因为 6 和 1 的奇偶性不同，所以下标从 2 -> 3 让你失去 x = 5 分。
总得分为：2 + 6 + 1 + 9 - 5 = 13 。
```

**示例 2：**

```
输入：nums = [2,4,6,8], x = 3
输出：20
解释：数组中的所有元素奇偶性都一样，所以我们可以将每个元素都访问一次，而且不会失去任何分数。
总得分为：2 + 4 + 6 + 8 = 20 。
```

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i], x <= 106`

## English Statement

You are given a **0-indexed** integer array `nums` and a positive integer `x`.

You are **initially** at position `0` in the array and you can visit other positions according to the following rules:

- If you are currently in position `i`, then you can move to **any** position `j` such that `i < j`.
- For each position `i` that you visit, you get a score of `nums[i]`.
- If you move from a position `i` to a position `j` and the **parities** of `nums[i]` and `nums[j]` differ, then you lose a score of `x`.

Return *the **maximum** total score you can get*.

**Note** that initially you have `nums[0]` points.

**Example 1:**

```
Input: nums = [2,3,6,1,9,2], x = 5
Output: 13
Explanation: We can visit the following positions in the array: 0 -> 2 -> 3 -> 4.
The corresponding values are 2, 6, 1 and 9. Since the integers 6 and 1 have different parities, the move 2 -> 3 will make you lose a score of x = 5.
The total score will be: 2 + 6 + 1 + 9 - 5 = 13.
```

**Example 2:**

```
Input: nums = [2,4,6,8], x = 3
Output: 20
Explanation: All the integers in the array have the same parities, so we can visit all of them without losing any score.
The total score is: 2 + 4 + 6 + 8 = 20.
```

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i], x <= 106`

## Hints

- How can we use dynamic programming to solve the problem?
- Let dp\[i\] be the answer to the subarray nums\[0…i\]. What are the transitions of this dp?

## Similar Questions

- [跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii/) (Medium)
- [石子游戏](https://leetcode.cn/problems/stone-game/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, nums: List[int], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(vector<int>& nums, int x) {
        
    }
};
```
