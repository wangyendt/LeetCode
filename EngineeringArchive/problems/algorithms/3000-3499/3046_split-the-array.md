---
id: "3046"
slug: "split-the-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 71.63604121441894
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-the-array/"
leetcode_com_url: "https://leetcode.com/problems/split-the-array/"
---

# 3046. 分割数组 / Split the Array

## 中文题目

给你一个长度为 **偶数** 的整数数组 `nums` 。你需要将这个数组分割成 `nums1` 和 `nums2` 两部分，要求：

- `nums1.length == nums2.length == nums.length / 2` 。
- `nums1` 应包含 **互不相同** 的元素。
- `nums2`也应包含 **互不相同** 的元素。

如果能够分割数组就返回 `true` ，否则返回 `false` 。

**示例 1：**

```
输入：nums = [1,1,2,2,3,4]
输出：true
解释：分割 nums 的可行方案之一是 nums1 = [1,2,3] 和 nums2 = [1,2,4] 。
```

**示例 2：**

```
输入：nums = [1,1,1,1]
输出：false
解释：分割 nums 的唯一可行方案是 nums1 = [1,1] 和 nums2 = [1,1] 。但 nums1 和 nums2 都不是由互不相同的元素构成。因此，返回 false 。
```

**提示：**

- `1 <= nums.length <= 100`
- `nums.length % 2 == 0`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of **even** length. You have to split the array into two parts `nums1` and `nums2` such that:

- `nums1.length == nums2.length == nums.length / 2`.
- `nums1` should contain **distinct** elements.
- `nums2` should also contain **distinct** elements.

Return `true` *if it is possible to split the array, and* `false` *otherwise**.*

**Example 1:**

```
Input: nums = [1,1,2,2,3,4]
Output: true
Explanation: One of the possible ways to split nums is nums1 = [1,2,3] and nums2 = [1,2,4].
```

**Example 2:**

```
Input: nums = [1,1,1,1]
Output: false
Explanation: The only possible way to split nums is nums1 = [1,1] and nums2 = [1,1]. Both nums1 and nums2 do not contain distinct elements. Therefore, we return false.
```

**Constraints:**

- `1 <= nums.length <= 100`
- ` nums.length % 2 == 0  `
- `1 <= nums[i] <= 100`

## Hints

- It’s impossible if the same number occurs more than twice. So just check the frequency of each value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossibleToSplit(vector<int>& nums) {
        
    }
};
```
