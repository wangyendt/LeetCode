---
id: "1493"
slug: "longest-subarray-of-1s-after-deleting-one-element"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","sliding-window"]
ac_rate: 68.74478998703962
likes: 252
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-subarray-of-1s-after-deleting-one-element/"
leetcode_com_url: "https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/"
---

# 1493. 删掉一个元素以后全为 1 的最长子数组 / Longest Subarray of 1's After Deleting One Element

## 中文题目

给你一个二进制数组 `nums`，你需要从中删除**一个**元素。

请你返回删除操作后，数组中仅包含 1 的 **最长非空子数组** 的长度。如果不存在这样的 **子数组**，请返回 0。

**示例 1：**

```
输入：nums = [1,1,0,1]
输出：3
解释：删除下标为 2 的元素后，得到 [1,1,1]，其中包含 3 个值为 1 的元素。
```

**示例 2：**

```
输入：nums = [0,1,1,1,0,1,1,0,1]
输出：5
解释：删除下标为 4 的元素后，得到 [0,1,1,1,1,1,0,1]，其中仅包含 1 的最长子数组为 [1,1,1,1,1]。
```

**示例 3：**

```
输入：nums = [1,1,1]
输出：2
解释：你必须删除一个元素。
```

**提示：**

- `1 <= nums.length <= 105`
- `nums[i]` 的值为 0 或 1。

## English Statement

You are given a binary array `nums`, you should delete **one** element from it.

Return the size of the **longest non-empty subarray** containing only 1's in the resulting array. Return 0 if there is no such **subarray**.

**Example 1:**

```
Input: nums = [1,1,0,1]
Output: 3
Explanation: After deleting the number in position 2, [1,1,1] contains 3 numbers with value of 1's.
```

**Example 2:**

```
Input: nums = [0,1,1,1,0,1,1,0,1]
Output: 5
Explanation: After deleting the number in position 4, [0,1,1,1,1,1,0,1] longest subarray with value of 1's is [1,1,1,1,1].
```

**Example 3:**

```
Input: nums = [1,1,1]
Output: 2
Explanation: You must delete one element.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is either 0 or 1.

## Hints

- Maintain a sliding window where there is at most one zero in it.

## Similar Questions

- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        
    }
};
```
