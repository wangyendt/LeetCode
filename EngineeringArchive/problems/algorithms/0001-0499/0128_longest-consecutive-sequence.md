---
id: "128"
slug: "longest-consecutive-sequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["union-find","array","hash-table"]
ac_rate: 48.59415498267328
likes: 3035
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-consecutive-sequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-consecutive-sequence/"
---

# 128. 最长连续序列 / Longest Consecutive Sequence

## 中文题目

给定一个未排序的整数数组 `nums` ，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。

请你设计并实现时间复杂度为 `O(n)` 的算法解决此问题。

**示例 1：**

```
输入：nums = [100,4,200,1,3,2]
输出：4
解释：最长数字连续序列是 [1, 2, 3, 4]。它的长度为 4。
```

**示例 2：**

```
输入：nums = [0,3,7,2,5,8,4,6,0,1]
输出：9
```

**示例 3：**

```
输入：nums = [1,0,1,2]
输出：3
```

**提示：**

- `0 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

Given an unsorted array of integers `nums`, return *the length of the longest consecutive elements sequence.*

You must write an algorithm that runs in `O(n)` time.

**Example 1:**

```
Input: nums = [100,4,200,1,3,2]
Output: 4
Explanation: The longest consecutive elements sequence is [1, 2, 3, 4]. Therefore its length is 4.
```

**Example 2:**

```
Input: nums = [0,3,7,2,5,8,4,6,0,1]
Output: 9
```

**Example 3:**

```
Input: nums = [1,0,1,2]
Output: 3
```

**Constraints:**

- `0 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

- [二叉树最长连续序列](https://leetcode.cn/problems/binary-tree-longest-consecutive-sequence/) (Medium)
- [找到和为给定整数的三个连续整数](https://leetcode.cn/problems/find-three-consecutive-integers-that-sum-to-a-given-number/) (Medium)
- [不含特殊楼层的最大连续楼层数](https://leetcode.cn/problems/maximum-consecutive-floors-without-special-floors/) (Medium)
- [最长的字母序连续子字符串的长度](https://leetcode.cn/problems/length-of-the-longest-alphabetical-continuous-substring/) (Medium)
- [子集中元素的最大数量](https://leetcode.cn/problems/find-the-maximum-number-of-elements-in-subset/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestConsecutive(vector<int>& nums) {
        
    }
};
```
