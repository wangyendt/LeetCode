---
id: "1636"
slug: "sort-array-by-increasing-frequency"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting"]
ac_rate: 75.24694107475044
likes: 188
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sort-array-by-increasing-frequency/"
leetcode_com_url: "https://leetcode.com/problems/sort-array-by-increasing-frequency/"
---

# 1636. 按照频率将数组升序排序 / Sort Array by Increasing Frequency

## 中文题目

给你一个整数数组 `nums` ，请你将数组按照每个值的频率 **升序** 排序。如果有多个值的频率相同，请你按照数值本身将它们 **降序** 排序。

请你返回排序后的数组。

**示例 1：**

```
输入：nums = [1,1,2,2,2,3]
输出：[3,1,1,2,2,2]
解释：'3' 频率为 1，'1' 频率为 2，'2' 频率为 3 。
```

**示例 2：**

```
输入：nums = [2,3,1,3,2]
输出：[1,3,3,2,2]
解释：'2' 和 '3' 频率都为 2 ，所以它们之间按照数值本身降序排序。
```

**示例 3：**

```
输入：nums = [-1,1,-6,4,5,-6,1,4,1]
输出：[5,-1,4,4,-6,-6,1,1,1]
```

**提示：**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

Given an array of integers `nums`, sort the array in **increasing** order based on the frequency of the values. If multiple values have the same frequency, sort them in **decreasing** order.

Return the *sorted array*.

**Example 1:**

```
Input: nums = [1,1,2,2,2,3]
Output: [3,1,1,2,2,2]
Explanation: '3' has a frequency of 1, '1' has a frequency of 2, and '2' has a frequency of 3.
```

**Example 2:**

```
Input: nums = [2,3,1,3,2]
Output: [1,3,3,2,2]
Explanation: '2' and '3' both have a frequency of 2, so they are sorted in decreasing order.
```

**Example 3:**

```
Input: nums = [-1,1,-6,4,5,-6,1,4,1]
Output: [5,-1,4,4,-6,-6,1,1,1]
```

**Constraints:**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- Count the frequency of each value.
- Use a custom comparator to compare values by their frequency. If two values have the same frequency, compare their values.

## Similar Questions

- [根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/) (Medium)
- [将数组划分成相等数对](https://leetcode.cn/problems/divide-array-into-equal-pairs/) (Easy)
- [数组中紧跟 key 之后出现最频繁的数字](https://leetcode.cn/problems/most-frequent-number-following-key-in-an-array/) (Easy)
- [数组能形成多少数对](https://leetcode.cn/problems/maximum-number-of-pairs-in-array/) (Easy)
- [边积分最高的节点](https://leetcode.cn/problems/node-with-highest-edge-score/) (Medium)
- [按身高排序](https://leetcode.cn/problems/sort-the-people/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> frequencySort(vector<int>& nums) {
        
    }
};
```
