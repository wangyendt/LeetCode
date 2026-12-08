---
id: "1346"
slug: "check-if-n-and-its-double-exist"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","binary-search","sorting"]
ac_rate: 42.337192215332784
likes: 123
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-n-and-its-double-exist/"
leetcode_com_url: "https://leetcode.com/problems/check-if-n-and-its-double-exist/"
---

# 1346. 检查整数及其两倍数是否存在 / Check If N and Its Double Exist

## 中文题目

给你一个整数数组 `arr`，请你检查是否存在两个整数 `N` 和 `M`，满足 `N` 是 `M` 的两倍（即，`N = 2 * M`）。

更正式地，检查是否存在两个下标 `i` 和 `j` 满足：

- `i != j`
- `0 <= i, j < arr.length`
- `arr[i] == 2 * arr[j]`

**示例 1：**

```
输入：arr = [10,2,5,3]
输出：true
解释：N = 10 是 M = 5 的两倍，即 10 = 2 * 5 。
```

**示例 2：**

```
输入：arr = [7,1,14,11]
输出：true
解释：N = 14 是 M = 7 的两倍，即 14 = 2 * 7 。
```

**示例 3：**

```
输入：arr = [3,1,7,11]
输出：false
解释：在该情况下不存在 N 和 M 满足 N = 2 * M 。
```

**提示：**

- `2 <= arr.length <= 500`
- `-10^3 <= arr[i] <= 10^3`

## English Statement

Given an array `arr` of integers, check if there exist two indices `i` and `j` such that :

- `i != j`
- `0 <= i, j < arr.length`
- `arr[i] == 2 * arr[j]`

**Example 1:**

```
Input: arr = [10,2,5,3]
Output: true
Explanation: For i = 0 and j = 2, arr[i] == 10 == 2 * 5 == 2 * arr[j]
```

**Example 2:**

```
Input: arr = [3,1,7,11]
Output: false
Explanation: There is no i and j that satisfy the conditions.
```

**Constraints:**

- `2 <= arr.length <= 500`
- `-103 <= arr[i] <= 103`

## Hints

- Loop from i = 0 to arr.length, maintaining in a hashTable the array elements from \[0, i - 1\].
- On each step of the loop check if we have seen the element `2 * arr[i]` so far.
- Also check if we have seen `arr[i] / 2` in case `arr[i] % 2 == 0`.

## Similar Questions

- [将找到的值乘以 2](https://leetcode.cn/problems/keep-multiplying-found-values-by-two/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def checkIfExist(self, arr: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkIfExist(vector<int>& arr) {
        
    }
};
```
