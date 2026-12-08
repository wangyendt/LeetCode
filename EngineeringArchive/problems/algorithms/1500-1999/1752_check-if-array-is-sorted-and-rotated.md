---
id: "1752"
slug: "check-if-array-is-sorted-and-rotated"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 58.97216159397973
likes: 127
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-array-is-sorted-and-rotated/"
leetcode_com_url: "https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/"
---

# 1752. 检查数组是否经排序和轮转得到 / Check if Array Is Sorted and Rotated

## 中文题目

给你一个数组 `nums` 。`nums` 的源数组中，所有元素与 `nums` 相同，但按非递减顺序排列。

如果 `nums` 能够由源数组轮转若干位置（包括 0 个位置）得到，则返回 `true` ；否则，返回 `false` 。

源数组中可能存在 **重复项** 。

**注意：**数组 `A` 在轮转 `x` 个位置后得到长度相同的数组 `B` ，使得对于每一个有效的下标 `i`，满足 `B[i] == A[(i+x) % A.length]`。

**示例 1：**

```
输入：nums = [3,4,5,1,2]
输出：true
解释：[1,2,3,4,5] 为有序的源数组。
可以轮转 x = 2 个位置，使新数组从值为 3 的元素开始：[3,4,5,1,2] 。
```

**示例 2：**

```
输入：nums = [2,1,3,4]
输出：false
解释：源数组无法经轮转得到 nums 。
```

**示例 3：**

```
输入：nums = [1,2,3]
输出：true
解释：[1,2,3] 为有序的源数组。
可以轮转 x = 0 个位置（即不轮转）得到 nums 。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

Given an array `nums`, return `true` *if the array was originally sorted in non-decreasing order, then rotated **some** number of positions (including zero)*. Otherwise, return `false`.

There may be **duplicates** in the original array.

**Note:** An array `A` rotated by `x` positions results in an array `B` of the same length such that `B[i] == A[(i+x) % A.length]` for every valid index `i`.

**Example 1:**

```
Input: nums = [3,4,5,1,2]
Output: true
Explanation: [1,2,3,4,5] is the original sorted array.
You can rotate the array by x = 2 positions to begin on the element of value 3: [3,4,5,1,2].
```

**Example 2:**

```
Input: nums = [2,1,3,4]
Output: false
Explanation: There is no sorted array once rotated that can make nums.
```

**Example 3:**

```
Input: nums = [1,2,3]
Output: true
Explanation: [1,2,3] is the original sorted array.
You can rotate the array by x = 0 positions (i.e. no rotation) to make nums.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Brute force and check if it is possible for a sorted array to start from each position.

## Similar Questions

- [检查是否所有 A 都在 B 之前](https://leetcode.cn/problems/check-if-all-as-appears-before-all-bs/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def check(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool check(vector<int>& nums) {
        
    }
};
```
