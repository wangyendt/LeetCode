---
id: "面试题 08.03"
slug: "magic-index-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["array","binary-search"]
ac_rate: 67.25468040755099
likes: 136
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/magic-index-lcci/"
leetcode_com_url: "https://leetcode.com/problems/magic-index-lcci/"
---

# 面试题 08.03. 魔术索引 / Magic Index LCCI

## 中文题目

魔术索引。 在数组`A[0...n-1]`中，有所谓的魔术索引，满足条件`A[i] = i`。给定一个有序整数数组，编写一种方法找出魔术索引，若有的话，在数组A中找出一个魔术索引，如果没有，则返回-1。若有多个魔术索引，返回索引值最小的一个。

**示例 1：**

```
 输入：nums = [0, 2, 3, 4, 5]
 输出：0
 说明：0下标的元素为0
```

**示例 2：**

```
 输入：nums = [1, 1, 1]
 输出：1
```

**说明：**

1. nums长度在\[1, 1000000\]之间
2. 此题为原书中的 Follow-up，即数组中可能包含重复元素的版本

## English Statement

A magic index in an array `A[0...n-1]` is defined to be an index such that `A[i] = i`. Given a sorted array of integers, write a method to find a magic index, if one exists, in array A. If not, return -1. If there are more than one magic index, return the smallest one.

**Example1:**

```
 Input: nums = [0, 2, 3, 4, 5]
 Output: 0
```

**Example2:**

```
 Input: nums = [1, 1, 1]
 Output: 1
```

**Note:**

1. `1 <= nums.length <= 1000000`
2. This problem is the follow-up of the original problem in the book, i.e. the values are not distinct.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMagicIndex(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMagicIndex(vector<int>& nums) {
        
    }
};
```
