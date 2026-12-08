---
id: "1338"
slug: "reduce-array-size-to-the-half"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting","heap-priority-queue"]
ac_rate: 70.46839109158094
likes: 88
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reduce-array-size-to-the-half/"
leetcode_com_url: "https://leetcode.com/problems/reduce-array-size-to-the-half/"
---

# 1338. 数组大小减半 / Reduce Array Size to The Half

## 中文题目

给你一个整数数组 `arr`。你可以从中选出一个整数集合，并删除这些整数在数组中的每次出现。

返回 **至少** 能删除数组中的一半整数的整数集合的最小大小。

**示例 1：**

```
输入：arr = [3,3,3,3,5,5,5,2,2,7]
输出：2
解释：选择 {3,7} 使得结果数组为 [5,5,5,2,2]、长度为 5（原数组长度的一半）。
大小为 2 的可行集合有 {3,5},{3,2},{5,2}。
选择 {2,7} 是不可行的，它的结果数组为 [3,3,3,3,5,5,5]，新数组长度大于原数组的二分之一。
```

**示例 2：**

```
输入：arr = [7,7,7,7,7,7]
输出：1
解释：我们只能选择集合 {7}，结果数组为空。
```

**提示：**

- `1 <= arr.length <= 105`
- `arr.length` 为偶数
- `1 <= arr[i] <= 105`

## English Statement

You are given an integer array `arr`. You can choose a set of integers and remove all the occurrences of these integers in the array.

Return *the minimum size of the set so that **at least** half of the integers of the array are removed*.

**Example 1:**

```
Input: arr = [3,3,3,3,5,5,5,2,2,7]
Output: 2
Explanation: Choosing {3,7} will make the new array [5,5,5,2,2] which has size 5 (i.e equal to half of the size of the old array).
Possible sets of size 2 are {3,5},{3,2},{5,2}.
Choosing set {2,7} is not possible as it will make the new array [3,3,3,3,5,5,5] which has a size greater than half of the size of the old array.
```

**Example 2:**

```
Input: arr = [7,7,7,7,7,7]
Output: 1
Explanation: The only possible set you can choose is {7}. This will make the new array empty.
```

**Constraints:**

- `2 <= arr.length <= 105`
- `arr.length` is even.
- `1 <= arr[i] <= 105`

## Hints

- Count the frequency of each integer in the array.
- Start with an empty set, add to the set the integer with the maximum frequency.
- Keep Adding the integer with the max frequency until you remove at least half of the integers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minSetSize(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSetSize(vector<int>& arr) {
        
    }
};
```
