---
id: "3740"
slug: "minimum-distance-between-three-equal-elements-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 74.61468721668177
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-distance-between-three-equal-elements-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-distance-between-three-equal-elements-i/"
---

# 3740. 三个相等元素之间的最小距离 I / Minimum Distance Between Three Equal Elements I

## 中文题目

给你一个整数数组 `nums`。

如果满足 `nums[i] == nums[j] == nums[k]`，且 `(i, j, k)` 是 3 个 **不同** 下标，那么三元组 `(i, j, k)` 被称为 **有效三元组** 。

**有效三元组** 的 **距离** 被定义为 `abs(i - j) + abs(j - k) + abs(k - i)`，其中 `abs(x)` 表示 `x` 的 **绝对值** 。

返回一个整数，表示 **有效三元组** 的 **最小** 可能距离。如果不存在 **有效三元组** ，返回 `-1`。

**示例 1：**

**输入：** nums = \[1,2,1,1,3\]

**输出：** 6

**解释：**

最小距离对应的有效三元组是 `(0, 2, 3)` 。

`(0, 2, 3)` 是一个有效三元组，因为 `nums[0] == nums[2] == nums[3] == 1`。它的距离为 `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`。

**示例 2：**

**输入：** nums = \[1,1,2,3,2,1,2\]

**输出：** 8

**解释：**

最小距离对应的有效三元组是 `(2, 4, 6)` 。

`(2, 4, 6)` 是一个有效三元组，因为 `nums[2] == nums[4] == nums[6] == 2`。它的距离为 `abs(2 - 4) + abs(4 - 6) + abs(6 - 2) = 2 + 2 + 4 = 8`。

**示例 3：**

**输入：** nums = \[1\]

**输出：** -1

**解释：**

不存在有效三元组，因此答案为 -1。

**提示：**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= n`

## English Statement

You are given an integer array `nums`.

A tuple `(i, j, k)` of 3 **distinct** indices is **good** if `nums[i] == nums[j] == nums[k]`.

The **distance** of a **good** tuple is `abs(i - j) + abs(j - k) + abs(k - i)`, where `abs(x)` denotes the **absolute value** of `x`.

Return an integer denoting the **minimum** possible **distance** of a **good** tuple. If no **good** tuples exist, return `-1`.

**Example 1:**

**Input:** nums = \[1,2,1,1,3\]

**Output:** 6

**Explanation:**

The minimum distance is achieved by the good tuple `(0, 2, 3)`.

`(0, 2, 3)` is a good tuple because `nums[0] == nums[2] == nums[3] == 1`. Its distance is `abs(0 - 2) + abs(2 - 3) + abs(3 - 0) = 2 + 1 + 3 = 6`.

**Example 2:**

**Input:** nums = \[1,1,2,3,2,1,2\]

**Output:** 8

**Explanation:**

The minimum distance is achieved by the good tuple `(2, 4, 6)`.

`(2, 4, 6)` is a good tuple because `nums[2] == nums[4] == nums[6] == 2`. Its distance is `abs(2 - 4) + abs(4 - 6) + abs(6 - 2) = 2 + 2 + 4 = 8`.

**Example 3:**

**Input:** nums = \[1\]

**Output:** -1

**Explanation:**

There are no good tuples. Therefore, the answer is -1.

**Constraints:**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= n`

## Hints

- Use bruteforce

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumDistance(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumDistance(vector<int>& nums) {
        
    }
};
```
