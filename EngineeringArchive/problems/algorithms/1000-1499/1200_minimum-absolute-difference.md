---
id: "1200"
slug: "minimum-absolute-difference"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 73.91578781263972
likes: 185
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-absolute-difference/"
leetcode_com_url: "https://leetcode.com/problems/minimum-absolute-difference/"
---

# 1200. 最小绝对差 / Minimum Absolute Difference

## 中文题目

给你个整数数组 `arr`，其中每个元素都 **不相同**。

请你找到所有具有最小绝对差的元素对，并且按升序的顺序返回。

每对元素对 `[a,b`\] 如下：

- `a , b` 均为数组 `arr` 中的元素
- `a < b`
- `b - a` 等于 `arr` 中任意两个元素的最小绝对差

**示例 1：**

```
输入：arr = [4,2,1,3]
输出：[[1,2],[2,3],[3,4]]
```

**示例 2：**

```
输入：arr = [1,3,6,10,15]
输出：[[1,3]]
```

**示例 3：**

```
输入：arr = [3,8,-10,23,19,-4,-14,27]
输出：[[-14,-10],[19,23],[23,27]]
```

**提示：**

- `2 <= arr.length <= 10^5`
- `-10^6 <= arr[i] <= 10^6`

## English Statement

Given an array of **distinct** integers `arr`, find all pairs of elements with the minimum absolute difference of any two elements.

Return a list of pairs in ascending order(with respect to pairs), each pair `[a, b]` follows

- `a, b` are from `arr`
- `a < b`
- `b - a` equals to the minimum absolute difference of any two elements in `arr`

**Example 1:**

```
Input: arr = [4,2,1,3]
Output: [[1,2],[2,3],[3,4]]
Explanation: The minimum absolute difference is 1. List all pairs with difference equal to 1 in ascending order.
```

**Example 2:**

```
Input: arr = [1,3,6,10,15]
Output: [[1,3]]
```

**Example 3:**

```
Input: arr = [3,8,-10,23,19,-4,-14,27]
Output: [[-14,-10],[19,23],[23,27]]
```

**Constraints:**

- `2 <= arr.length <= 105`
- `-106 <= arr[i] <= 106`

## Hints

- Find the minimum absolute difference between two elements in the array.
- The minimum absolute difference must be a difference between two consecutive elements in the sorted array.

## Similar Questions

- [打折购买糖果的最小开销](https://leetcode.cn/problems/minimum-cost-of-buying-candies-with-discount/) (Easy)
- [最小化数对的最大差值](https://leetcode.cn/problems/minimize-the-maximum-difference-of-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> minimumAbsDifference(vector<int>& arr) {
        
    }
};
```
