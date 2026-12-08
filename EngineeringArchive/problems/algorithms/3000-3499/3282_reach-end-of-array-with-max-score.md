---
id: "3282"
slug: "reach-end-of-array-with-max-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 38.87431612081241
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/reach-end-of-array-with-max-score/"
leetcode_com_url: "https://leetcode.com/problems/reach-end-of-array-with-max-score/"
---

# 3282. 到达数组末尾的最大得分 / Reach End of Array With Max Score

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 。

你的目标是从下标 `0` 出发，到达下标 `n - 1` 处。每次你只能移动到 **更大** 的下标处。

从下标 `i` 跳到下标 `j` 的得分为 `(j - i) * nums[i]` 。

请你返回你到达最后一个下标处能得到的 **最大总得分** 。

**示例 1：**

**输入：**nums = \[1,3,1,5\]

**输出：**7

**解释：**

一开始跳到下标 1 处，然后跳到最后一个下标处。总得分为 `1 * 1 + 2 * 3 = 7` 。

**示例 2：**

**输入：**nums = \[4,3,1,3,2\]

**输出：**16

**解释：**

直接跳到最后一个下标处。总得分为 `4 * 4 = 16` 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums` of length `n`.

Your goal is to start at index `0` and reach index `n - 1`. You can only jump to indices **greater** than your current index.

The score for a jump from index `i` to index `j` is calculated as `(j - i) * nums[i]`.

Return the **maximum** possible **total score** by the time you reach the last index.

**Example 1:**

**Input:** nums = \[1,3,1,5\]

**Output:** 7

**Explanation:**

First, jump to index 1 and then jump to the last index. The final score is `1 * 1 + 2 * 3 = 7`.

**Example 2:**

**Input:** nums = \[4,3,1,3,2\]

**Output:** 16

**Explanation:**

Jump directly to the last index. The final score is `4 * 4 = 16`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- It can be proven that from each index `i`, the optimal solution is to jump to the nearest index `j > i` such that `nums[j] > nums[i]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMaximumScore(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long findMaximumScore(vector<int>& nums) {
        
    }
};
```
