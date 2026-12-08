---
id: "1424"
slug: "diagonal-traverse-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sorting","heap-priority-queue"]
ac_rate: 44.355345911949684
likes: 114
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/diagonal-traverse-ii/"
leetcode_com_url: "https://leetcode.com/problems/diagonal-traverse-ii/"
---

# 1424. 对角线遍历 II / Diagonal Traverse II

## 中文题目

给你一个列表 `nums` ，里面每一个元素都是一个整数列表。请你依照下面各图的规则，按顺序返回 `nums` 中对角线上的整数。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/04/23/sample_1_1784.png)**

```
输入：nums = [[1,2,3],[4,5,6],[7,8,9]]
输出：[1,4,2,7,5,3,8,6,9]
```

**示例 2：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/04/23/sample_2_1784.png)**

```
输入：nums = [[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16]]
输出：[1,6,2,8,7,3,9,4,12,10,5,13,11,14,15,16]
```

**示例 3：**

```
输入：nums = [[1,2,3],[4],[5,6,7],[8],[9,10,11]]
输出：[1,4,2,5,3,8,6,9,7,10,11]
```

**示例 4：**

```
输入：nums = [[1,2,3,4,5,6]]
输出：[1,2,3,4,5,6]
```

**提示：**

- `1 <= nums.length <= 10^5`
- `1 <= nums[i].length <= 10^5`
- `1 <= nums[i][j] <= 10^9`
- `nums` 中最多有 `10^5` 个数字。

## English Statement

Given a 2D integer array `nums`, return *all elements of* `nums` *in diagonal order as shown in the below images*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/04/08/sample_1_1784.png)

```
Input: nums = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,4,2,7,5,3,8,6,9]
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/04/08/sample_2_1784.png)

```
Input: nums = [[1,2,3,4,5],[6,7],[8],[9,10,11],[12,13,14,15,16]]
Output: [1,6,2,8,7,3,9,4,12,10,5,13,11,14,15,16]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i].length <= 105`
- `1 <= sum(nums[i].length) <= 105`
- `1 <= nums[i][j] <= 105`

## Hints

- Notice that numbers with equal sums of row and column indexes belong to the same diagonal.
- Store them in tuples (sum, row, val), sort them, and then regroup the answer.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findDiagonalOrder(self, nums: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findDiagonalOrder(vector<vector<int>>& nums) {
        
    }
};
```
