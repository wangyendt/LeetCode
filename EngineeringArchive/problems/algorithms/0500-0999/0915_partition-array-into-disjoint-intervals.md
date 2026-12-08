---
id: "915"
slug: "partition-array-into-disjoint-intervals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 50.50144924852066
likes: 270
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-into-disjoint-intervals/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-into-disjoint-intervals/"
---

# 915. 分割数组 / Partition Array into Disjoint Intervals

## 中文题目

给定一个数组 `nums` ，将其划分为两个连续子数组 `left` 和 `right`， 使得：

- `left` 中的每个元素都小于或等于 `right` 中的每个元素。
- `left` 和 `right` 都是非空的。
- `left` 的长度要尽可能小。

*在完成这样的分组后返回 `left` 的 **长度*** 。

用例可以保证存在这样的划分方法。

**示例 1：**

```
输入：nums = [5,0,3,8,6]
输出：3
解释：left = [5,0,3]，right = [8,6]
```

**示例 2：**

```
输入：nums = [1,1,1,0,6,12]
输出：4
解释：left = [1,1,1,0]，right = [6,12]
```

**提示：**

- `2 <= nums.length <= 105`
- `0 <= nums[i] <= 106`
- 可以保证至少有一种方法能够按题目所描述的那样对 `nums` 进行划分。

## English Statement

Given an integer array `nums`, partition it into two (contiguous) subarrays `left` and `right` so that:

- Every element in `left` is less than or equal to every element in `right`.
- `left` and `right` are non-empty.
- `left` has the smallest possible size.

Return *the length of* `left` *after such a partitioning*.

Test cases are generated such that partitioning exists.

**Example 1:**

```
Input: nums = [5,0,3,8,6]
Output: 3
Explanation: left = [5,0,3], right = [8,6]
```

**Example 2:**

```
Input: nums = [1,1,1,0,6,12]
Output: 4
Explanation: left = [1,1,1,0], right = [6,12]
```

**Constraints:**

- `2 <= nums.length <= 105`
- `0 <= nums[i] <= 106`
- There is at least one valid answer for the given input.

## Hints

_No hints available._

## Similar Questions

- [数组美丽值求和](https://leetcode.cn/problems/sum-of-beauty-in-the-array/) (Medium)
- [子字符串的最优划分](https://leetcode.cn/problems/optimal-partition-of-string/) (Medium)
- [合法分割的最小下标](https://leetcode.cn/problems/minimum-index-of-a-valid-split/) (Medium)
- [K 个不相交子数组的最大能量值](https://leetcode.cn/problems/maximum-strength-of-k-disjoint-subarrays/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def partitionDisjoint(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int partitionDisjoint(vector<int>& nums) {
        
    }
};
```
