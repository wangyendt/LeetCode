---
id: "2404"
slug: "most-frequent-even-element"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 58.65156522096834
likes: 69
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/most-frequent-even-element/"
leetcode_com_url: "https://leetcode.com/problems/most-frequent-even-element/"
---

# 2404. 出现最频繁的偶数元素 / Most Frequent Even Element

## 中文题目

给你一个整数数组 `nums` ，返回出现最频繁的偶数元素。

如果存在多个满足条件的元素，只需要返回 **最小** 的一个。如果不存在这样的元素，返回 `-1` 。

**示例 1：**

```
输入：nums = [0,1,2,2,4,4,1]
输出：2
解释：
数组中的偶数元素为 0、2 和 4 ，在这些元素中，2 和 4 出现次数最多。
返回最小的那个，即返回 2 。
```

**示例 2：**

```
输入：nums = [4,4,4,9,2,4]
输出：4
解释：4 是出现最频繁的偶数元素。
```

**示例 3：**

```
输入：nums = [29,47,21,41,13,37,25,7]
输出：-1
解释：不存在偶数元素。
```

**提示：**

- `1 <= nums.length <= 2000`
- `0 <= nums[i] <= 105`

## English Statement

Given an integer array `nums`, return *the most frequent even element*.

If there is a tie, return the **smallest** one. If there is no such element, return `-1`.

**Example 1:**

```
Input: nums = [0,1,2,2,4,4,1]
Output: 2
Explanation:
The even elements are 0, 2, and 4. Of these, 2 and 4 appear the most.
We return the smallest one, which is 2.
```

**Example 2:**

```
Input: nums = [4,4,4,9,2,4]
Output: 4
Explanation: 4 is the even element appears the most.
```

**Example 3:**

```
Input: nums = [29,47,21,41,13,37,25,7]
Output: -1
Explanation: There is no even element.
```

**Constraints:**

- `1 <= nums.length <= 2000`
- `0 <= nums[i] <= 105`

## Hints

- Could you count the frequency of each even element in the array?
- Would a hashmap help?

## Similar Questions

- [多数元素](https://leetcode.cn/problems/majority-element/) (Easy)
- [多数元素 II](https://leetcode.cn/problems/majority-element-ii/) (Medium)
- [前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements/) (Medium)
- [根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int mostFrequentEven(vector<int>& nums) {
        
    }
};
```
