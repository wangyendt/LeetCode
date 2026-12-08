---
id: "面试题 17.05"
slug: "find-longest-subarray-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 48.519722716397766
likes: 204
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-longest-subarray-lcci/"
leetcode_com_url: "https://leetcode.com/problems/find-longest-subarray-lcci/"
---

# 面试题 17.05.  字母与数字 / Find Longest Subarray LCCI

## 中文题目

给定一个放有字母和数字的数组，找到最长的子数组，且包含的字母和数字的个数相同。

返回该子数组，若存在多个最长子数组，返回左端点下标值最小的子数组。若不存在这样的数组，返回一个空数组。

**示例 1：**

```
输入：["A","1","B","C","D","2","3","4","E","5","F","G","6","7","H","I","J","K","L","M"]

输出：["A","1","B","C","D","2","3","4","E","5","F","G","6","7"]
```

**示例 2：**

```
输入：["A","A"]

输出：[]
```

**提示：**

- `array.length <= 100000`

## English Statement

Given an array filled with letters and numbers, find the longest subarray with an equal number of letters and numbers.

Return the subarray. If there are more than one answer, return the one which has the smallest index of its left endpoint. If there is no answer, return an empty arrary.

**Example 1:**

```
Input: ["A","1","B","C","D","2","3","4","E","5","F","G","6","7","H","I","J","K","L","M"]

Output: ["A","1","B","C","D","2","3","4","E","5","F","G","6","7"]
```

**Example 2:**

```
Input: ["A","A"]

Output: []
```

**Note:**

- `array.length <= 100000`

## Hints

- 是哪个字母或数字并不重要。你可以把该问题简化为只包含 A 和 B 的数组。然后寻找具有相同数量的 A 和 B 的最长子数组。
- 从蛮力解法开始。
- 如果你从一开始就计算 A 的个数和 B 的个数会怎样(试着构建数组构成的表并保存到目前为止 A 和 B 的数量)?
- 当表中 A 和 B 的个数相等时，整个子数组(从索引 0 开始)的 A 和 B 的个数相等。如何使用该表来查找不以索引 0 开始的、符合条件的子数组?
- 假设在这个表中，索引 i 满足 count(A, 0->i) = 3 和 count(B, 0->i) = 7。这意味着 B 比 A 多 4 个。如果你发现后面的某点 j 具有相同的差值(count(B, 0->j) - count(a, 0->j))，那么这表示子数组中有相同数量的 A 和 B。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findLongestSubarray(self, array: List[str]) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> findLongestSubarray(vector<string>& array) {
        
    }
};
```
