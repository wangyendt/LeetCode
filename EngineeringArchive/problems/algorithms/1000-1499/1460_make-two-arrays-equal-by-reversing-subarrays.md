---
id: "1460"
slug: "make-two-arrays-equal-by-reversing-subarrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","sorting"]
ac_rate: 77.43939715294499
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-two-arrays-equal-by-reversing-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/make-two-arrays-equal-by-reversing-subarrays/"
---

# 1460. 通过翻转子数组使两个数组相等 / Make Two Arrays Equal by Reversing Subarrays

## 中文题目

给你两个长度相同的整数数组 `target` 和 `arr` 。每一步中，你可以选择 `arr` 的任意 **非空子数组** 并将它翻转。你可以执行此过程任意次。

*如果你能让 `arr` 变得与 `target` 相同，返回 True；否则，返回 False 。*

**示例 1：**

```
输入：target = [1,2,3,4], arr = [2,4,1,3]
输出：true
解释：你可以按照如下步骤使 arr 变成 target：
1- 翻转子数组 [2,4,1] ，arr 变成 [1,4,2,3]
2- 翻转子数组 [4,2] ，arr 变成 [1,2,4,3]
3- 翻转子数组 [4,3] ，arr 变成 [1,2,3,4]
上述方法并不是唯一的，还存在多种将 arr 变成 target 的方法。
```

**示例 2：**

```
输入：target = [7], arr = [7]
输出：true
解释：arr 不需要做任何翻转已经与 target 相等。
```

**示例 3：**

```
输入：target = [3,7,9], arr = [3,7,11]
输出：false
解释：arr 没有数字 9 ，所以无论如何也无法变成 target 。
```

**提示：**

- `target.length == arr.length`
- `1 <= target.length <= 1000`
- `1 <= target[i] <= 1000`
- `1 <= arr[i] <= 1000`

## English Statement

You are given two integer arrays of equal length `target` and `arr`. In one step, you can select any **non-empty subarray** of `arr` and reverse it. You are allowed to make any number of steps.

Return `true` *if you can make* `arr` *equal to* `target` *or* `false` *otherwise*.

**Example 1:**

```
Input: target = [1,2,3,4], arr = [2,4,1,3]
Output: true
Explanation: You can follow the next steps to convert arr to target:
1- Reverse subarray [2,4,1], arr becomes [1,4,2,3]
2- Reverse subarray [4,2], arr becomes [1,2,4,3]
3- Reverse subarray [4,3], arr becomes [1,2,3,4]
There are multiple ways to convert arr to target, this is not the only way to do so.
```

**Example 2:**

```
Input: target = [7], arr = [7]
Output: true
Explanation: arr is equal to target without any reverses.
```

**Example 3:**

```
Input: target = [3,7,9], arr = [3,7,11]
Output: false
Explanation: arr does not have value 9 and it can never be converted to target.
```

**Constraints:**

- `target.length == arr.length`
- `1 <= target.length <= 1000`
- `1 <= target[i] <= 1000`
- `1 <= arr[i] <= 1000`

## Hints

- Each element of target should have a corresponding element in arr, and if it doesn't have a corresponding element, return false.
- To solve it easiely you can sort the two arrays and check if they are equal.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canBeEqual(self, target: list[int], arr: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canBeEqual(vector<int>& target, vector<int>& arr) {
        
    }
};
```
