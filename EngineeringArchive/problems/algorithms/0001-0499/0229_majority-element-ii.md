---
id: "229"
slug: "majority-element-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting","sorting","boyer-moore-majority-vote-algorithm"]
ac_rate: 54.92668364211081
likes: 789
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/majority-element-ii/"
leetcode_com_url: "https://leetcode.com/problems/majority-element-ii/"
---

# 229. 多数元素 II / Majority Element II

## 中文题目

给定一个大小为 *n* 的整数数组，找出其中所有出现超过 `⌊n / 3⌋` 次的元素。

**示例 1：**

```
输入：nums = [3,2,3]
输出：[3]
```

**示例 2：**

```
输入：nums = [1]
输出：[1]
```

**示例 3：**

```
输入：nums = [1,2]
输出：[1,2]
```

**提示：**

- `1 <= nums.length <= 5 * 104`
- `-109 <= nums[i] <= 109`

**进阶：**尝试设计时间复杂度为 O(n)、空间复杂度为 O(1)的算法解决此问题。

## English Statement

Given an integer array of size `n`, find all elements that appear more than `⌊n / 3⌋` times.

**Example 1:**

```
Input: nums = [3,2,3]
Output: [3]
```

**Example 2:**

```
Input: nums = [1]
Output: [1]
```

**Example 3:**

```
Input: nums = [1,2]
Output: [1,2]
```

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `-109 <= nums[i] <= 109`

**Follow up:** Could you solve the problem in linear time and in `O(1)` space?

## Hints

- Think about the possible number of elements that can appear more than ⌊ n/3 ⌋ times in the array.
- It can be at most two. Why?
- Consider using Boyer-Moore Voting Algorithm, which is efficient for finding elements that appear more than a certain threshold.

## Similar Questions

- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)
- [检查一个数是否在数组中占绝大多数](https://leetcode.cn/problems/check-if-a-number-is-majority-element-in-a-sorted-array/) (Easy)
- [出现最频繁的偶数元素](https://leetcode.cn/problems/most-frequent-even-element/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        
    }
};
```
