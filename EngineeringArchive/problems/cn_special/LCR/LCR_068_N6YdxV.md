---
id: "LCR 068"
slug: "N6YdxV"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 49.984399711663634
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/N6YdxV/"
leetcode_com_url: "https://leetcode.com/problems/N6YdxV/"
---

# LCR 068. 搜索插入位置

## 中文题目

给定一个排序的整数数组 `nums` 和一个整数目标值`  target ` ，请在数组中找到 `target `，并返回其下标。如果目标值不存在于数组中，返回它将会被按顺序插入的位置。

请必须使用时间复杂度为 `O(log n)` 的算法。

**示例 1：**

```
输入: nums = [1,3,5,6], target = 5
输出: 2
```

**示例 2：**

```
输入: nums = [1,3,5,6], target = 2
输出: 1
```

**示例 3：**

```
输入: nums = [1,3,5,6], target = 7
输出: 4
```

**示例 4：**

```
输入: nums = [1,3,5,6], target = 0
输出: 0
```

**示例 5：**

```
输入: nums = [1], target = 0
输出: 0
```

**提示：**

- `1 <= nums.length <= 104`
- `-104 <= nums[i] <= 104`
- `nums` 为**无重复元素**的**升序**排列数组
- `-104 <= target <= 104`

注意：本题与主站 35 题相同： [https://leetcode.cn/problems/search-insert-position/](https://leetcode.cn/problems/search-insert-position/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int searchInsert(vector<int>& nums, int target) {

    }
};
```
