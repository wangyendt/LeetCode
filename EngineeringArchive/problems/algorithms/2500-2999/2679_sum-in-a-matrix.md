---
id: "2679"
slug: "sum-in-a-matrix"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","sorting","simulation","heap-priority-queue"]
ac_rate: 77.31352027908711
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-in-a-matrix/"
leetcode_com_url: "https://leetcode.com/problems/sum-in-a-matrix/"
---

# 2679. 矩阵中的和 / Sum in a Matrix

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `nums` 。一开始你的分数为 `0` 。你需要执行以下操作直到矩阵变为空：

1. 矩阵中每一行选取最大的一个数，并删除它。如果一行中有多个最大的数，选择任意一个并删除。
2. 在步骤 1 删除的所有数字中找到最大的一个数字，将它添加到你的 **分数** 中。

请你返回最后的 **分数** 。

**示例 1：**

```
输入：nums = [[7,2,1],[6,4,2],[6,5,3],[3,2,1]]
输出：15
解释：第一步操作中，我们删除 7 ，6 ，6 和 3 ，将分数增加 7 。下一步操作中，删除 2 ，4 ，5 和 2 ，将分数增加 5 。最后删除 1 ，2 ，3 和 1 ，将分数增加 3 。所以总得分为 7 + 5 + 3 = 15 。
```

**示例 2：**

```
输入：nums = [[1]]
输出：1
解释：我们删除 1 并将分数增加 1 ，所以返回 1 。
```

**提示：**

- `1 <= nums.length <= 300`
- `1 <= nums[i].length <= 500`
- `0 <= nums[i][j] <= 103`

## English Statement

You are given a **0-indexed** 2D integer array `nums`. Initially, your score is `0`. Perform the following operations until the matrix becomes empty:

1. From each row in the matrix, select the largest number and remove it. In the case of a tie, it does not matter which number is chosen.
2. Identify the highest number amongst all those removed in step 1. Add that number to your **score**.

Return *the final **score**.*

**Example 1:**

```
Input: nums = [[7,2,1],[6,4,2],[6,5,3],[3,2,1]]
Output: 15
Explanation: In the first operation, we remove 7, 6, 6, and 3. We then add 7 to our score. Next, we remove 2, 4, 5, and 2. We add 5 to our score. Lastly, we remove 1, 2, 3, and 1. We add 3 to our score. Thus, our final score is 7 + 5 + 3 = 15.
```

**Example 2:**

```
Input: nums = [[1]]
Output: 1
Explanation: We remove 1 and add it to the answer. We return 1.
```

**Constraints:**

- `1 <= nums.length <= 300`
- `1 <= nums[i].length <= 500`
- `0 <= nums[i][j] <= 103`

## Hints

- Sort the numbers in each row in decreasing order.
- The answer is the summation of the max number in every column after sorting the rows.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def matrixSum(self, nums: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int matrixSum(vector<vector<int>>& nums) {
        
    }
};
```
