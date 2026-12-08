---
id: "1089"
slug: "duplicate-zeros"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 52.620087336244545
likes: 325
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/duplicate-zeros/"
leetcode_com_url: "https://leetcode.com/problems/duplicate-zeros/"
---

# 1089. 复写零 / Duplicate Zeros

## 中文题目

给你一个长度固定的整数数组 `arr` ，请你将该数组中出现的每个零都复写一遍，并将其余的元素向右平移。

注意：请不要在超过该数组长度的位置写入元素。请对输入的数组 **就地** 进行上述修改，不要从函数返回任何东西。

**示例 1：**

```
输入：arr = [1,0,2,3,0,4,5,0]
输出：[1,0,0,2,3,0,0,4]
解释：调用函数后，输入的数组将被修改为：[1,0,0,2,3,0,0,4]
```

**示例 2：**

```
输入：arr = [1,2,3]
输出：[1,2,3]
解释：调用函数后，输入的数组将被修改为：[1,2,3]
```

**提示：**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 9`

## English Statement

Given a fixed-length integer array `arr`, duplicate each occurrence of zero, shifting the remaining elements to the right.

**Note** that elements beyond the length of the original array are not written. Do the above modifications to the input array in place and do not return anything.

**Example 1:**

```
Input: arr = [1,0,2,3,0,4,5,0]
Output: [1,0,0,2,3,0,0,4]
Explanation: After calling your function, the input array is modified to: [1,0,0,2,3,0,0,4]
```

**Example 2:**

```
Input: arr = [1,2,3]
Output: [1,2,3]
Explanation: After calling your function, the input array is modified to: [1,2,3]
```

**Constraints:**

- `1 <= arr.length <= 104`
- `0 <= arr[i] <= 9`

## Hints

- This is a great introductory problem for understanding and working with the concept of in-place operations. The problem statement clearly states that we are to modify the array in-place. That does not mean we cannot use another array. We just don't have to return anything.
- A better way to solve this would be without using additional space. The only reason the problem statement allows you to make modifications in place is that it hints at avoiding any additional memory.
- The main problem with not using additional memory is that we might override elements due to the zero duplication requirement of the problem statement. How do we get around that?
- If we had enough space available, we would be able to accommodate all the elements properly. The new length would be the original length of the array plus the number of zeros. Can we use this information somehow to solve the problem?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def duplicateZeros(self, arr: list[int]) -> None:
        """
        Do not return anything, modify arr in-place instead.
        """
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    void duplicateZeros(vector<int>& arr) {
        
    }
};
```
