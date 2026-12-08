---
id: "169"
slug: "majority-element"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","divide-and-conquer","counting","sorting","boyer-moore-majority-vote-algorithm"]
ac_rate: 67.43838424134611
likes: 2758
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/majority-element/"
leetcode_com_url: "https://leetcode.com/problems/majority-element/"
---

# 169. 多数元素 / Majority Element

## 中文题目

给定一个大小为 `n` 的数组 `nums` ，返回其中的多数元素。多数元素是指在数组中出现次数 **大于** `⌊ n/2 ⌋` 的元素。

你可以假设数组是非空的，并且给定的数组总是存在多数元素。

**示例 1：**

```
输入：nums = [3,2,3]
输出：3
```

**示例 2：**

```
输入：nums = [2,2,1,1,1,2,2]
输出：2
```

**提示：**

- `n == nums.length`
- `1 <= n <= 5 * 104`
- `-109 <= nums[i] <= 109`
- 输入保证数组中一定有一个多数元素。

**进阶：**尝试设计时间复杂度为 O(n)、空间复杂度为 O(1) 的算法解决此问题。

## English Statement

Given an array `nums` of size `n`, return *the majority element*.

The majority element is the element that appears more than `⌊n / 2⌋` times. You may assume that the majority element always exists in the array.

**Example 1:**

```
Input: nums = [3,2,3]
Output: 3
```

**Example 2:**

```
Input: nums = [2,2,1,1,1,2,2]
Output: 2
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 5 * 104`
- `-109 <= nums[i] <= 109`
- The input is generated such that a majority element will exist in the array.

**Follow-up:** Could you solve the problem in linear time and in `O(1)` space?

## Hints

_No hints available._

## Similar Questions

- [多数元素 II](https://leetcode.cn/problems/majority-element-ii/) (Medium)
- [检查一个数是否在数组中占绝大多数](https://leetcode.cn/problems/check-if-a-number-is-majority-element-in-a-sorted-array/) (Easy)
- [出现最频繁的偶数元素](https://leetcode.cn/problems/most-frequent-even-element/) (Easy)
- [合法分割的最小下标](https://leetcode.cn/problems/minimum-index-of-a-valid-split/) (Medium)
- [超过阈值的最少操作数 I](https://leetcode.cn/problems/minimum-operations-to-exceed-threshold-value-i/) (Easy)
- [找到最常见的回答](https://leetcode.cn/problems/find-the-most-common-response/) (Medium)
- [找到字符串中合法的相邻数字](https://leetcode.cn/problems/find-valid-pair-of-adjacent-digits-in-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int majorityElement(vector<int>& nums) {
        
    }
};
```
