---
id: "3761"
slug: "minimum-absolute-distance-between-mirror-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math"]
ac_rate: 61.53734379540831
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-absolute-distance-between-mirror-pairs/"
leetcode_com_url: "https://leetcode.com/problems/minimum-absolute-distance-between-mirror-pairs/"
---

# 3761. 镜像对之间最小绝对距离 / Minimum Absolute Distance Between Mirror Pairs

## 中文题目

给你一个整数数组 `nums`。

**镜像对** 是指一对满足下述条件的下标 `(i, j)`：

- `0 <= i < j < nums.length`，并且
- `reverse(nums[i]) == nums[j]`，其中 `reverse(x)` 表示将整数 `x` 的数字反转后形成的整数。反转后会忽略前导零，例如 `reverse(120) = 21`。

返回任意镜像对的下标之间的 **最小绝对距离**。下标 `i` 和 `j` 之间的绝对距离为 `abs(i - j)`。

如果不存在镜像对，返回 `-1`。

**示例 1：**

**输入：** nums = \[12,21,45,33,54\]

**输出：** 1

**解释：**

镜像对为：

- (0, 1)，因为 `reverse(nums[0]) = reverse(12) = 21 = nums[1]`，绝对距离为 `abs(0 - 1) = 1`。
- (2, 4)，因为 `reverse(nums[2]) = reverse(45) = 54 = nums[4]`，绝对距离为 `abs(2 - 4) = 2`。

所有镜像对中的最小绝对距离是 1。

**示例 2：**

**输入：** nums = \[120,21\]

**输出：** 1

**解释：**

只有一个镜像对 (0, 1)，因为 `reverse(nums[0]) = reverse(120) = 21 = nums[1]`。

最小绝对距离是 1。

**示例 3：**

**输入：** nums = \[21,120\]

**输出：** -1

**解释：**

数组中不存在镜像对。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

A **mirror pair** is a pair of indices `(i, j)` such that:

- `0 <= i < j < nums.length`, and
- `reverse(nums[i]) == nums[j]`, where `reverse(x)` denotes the integer formed by reversing the digits of `x`. Leading zeros are omitted after reversing, for example `reverse(120) = 21`.

Return the **minimum** absolute distance between the indices of any mirror pair. The absolute distance between indices `i` and `j` is `abs(i - j)`.

If no mirror pair exists, return `-1`.

**Example 1:**

**Input:** nums = \[12,21,45,33,54\]

**Output:** 1

**Explanation:**

The mirror pairs are:

- (0, 1) since `reverse(nums[0]) = reverse(12) = 21 = nums[1]`, giving an absolute distance `abs(0 - 1) = 1`.
- (2, 4) since `reverse(nums[2]) = reverse(45) = 54 = nums[4]`, giving an absolute distance `abs(2 - 4) = 2`.

The minimum absolute distance among all pairs is 1.

**Example 2:**

**Input:** nums = \[120,21\]

**Output:** 1

**Explanation:**

There is only one mirror pair (0, 1) since `reverse(nums[0]) = reverse(120) = 21 = nums[1]`.

The minimum absolute distance is 1.

**Example 3:**

**Input:** nums = \[21,120\]

**Output:** -1

**Explanation:**

There are no mirror pairs in the array.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`​​​​​​​

## Hints

- Scan left to right with a hash map: for each `nums[i]`, if the map contains key `nums[i]` then set `ans = min(ans, i - map[nums[i]])`.
- Store/update the current index under key `reverse(nums[i])`, so future matches use the most recent index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMirrorPairDistance(vector<int>& nums) {
        
    }
};
```
