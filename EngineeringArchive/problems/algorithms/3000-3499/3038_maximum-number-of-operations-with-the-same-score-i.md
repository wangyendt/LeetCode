---
id: "3038"
slug: "maximum-number-of-operations-with-the-same-score-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 66.65847934064735
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-operations-with-the-same-score-i/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-i/"
---

# 3038. 相同分数的最大操作数目 I / Maximum Number of Operations With the Same Score I

## 中文题目

给你一个整数数组 `nums` ，如果 `nums` **至少** 包含 `2` 个元素，你可以执行以下操作：

- 选择 `nums` 中的前两个元素并将它们删除。

一次操作的 **分数** 是被删除元素的和。

在确保 **所有操作分数相同** 的前提下，请你求出 **最多** 能进行多少次操作。

请你返回按照上述要求 **最多** 可以进行的操作次数。

**示例 1：**

```
输入：nums = [3,2,1,4,5]
输出：2
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [1,4,5] 。
- 删除前两个元素，分数为 1 + 4 = 5 ，nums = [5] 。
由于只剩下 1 个元素，我们无法继续进行任何操作。
```

**示例 2：**

```
输入：nums = [3,2,6,1,4]
输出：1
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [6,1,4] 。
由于下一次操作的分数与前一次不相等，我们无法继续进行任何操作。
```

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an array of integers `nums`. Consider the following operation:

- Delete the first two elements `nums` and define the *score* of the operation as the sum of these two elements.

You can perform this operation until `nums` contains fewer than two elements. Additionally, the **same** *score* must be achieved in **all** operations.

Return the **maximum** number of operations you can perform.

**Example 1:**

**Input:** nums = \[3,2,1,4,5\]

**Output:** 2

**Explanation:**

- We can perform the first operation with the score `3 + 2 = 5`. After this operation, `nums = [1,4,5]`.
- We can perform the second operation as its score is `4 + 1 = 5`, the same as the previous operation. After this operation, `nums = [5]`.
- As there are fewer than two elements, we can't perform more operations.

**Example 2:**

**Input:** nums = \[1,5,3,3,4,1,3,2,2,3\]

**Output:** 2

**Explanation:**

- We can perform the first operation with the score `1 + 5 = 6`. After this operation, `nums = [3,3,4,1,3,2,2,3]`.
- We can perform the second operation as its score is `3 + 3 = 6`, the same as the previous operation. After this operation, `nums = [4,1,3,2,2,3]`.
- We cannot perform the next operation as its score is `4 + 1 = 5`, which is different from the previous scores.

**Example 3:**

**Input:** nums = \[5,3\]

**Output:** 1

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 1000`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxOperations(vector<int>& nums) {
        
    }
};
```
