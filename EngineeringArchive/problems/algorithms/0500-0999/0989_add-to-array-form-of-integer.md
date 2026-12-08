---
id: "989"
slug: "add-to-array-form-of-integer"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 45.03847195450273
likes: 270
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/add-to-array-form-of-integer/"
leetcode_com_url: "https://leetcode.com/problems/add-to-array-form-of-integer/"
---

# 989. 数组形式的整数加法 / Add to Array-Form of Integer

## 中文题目

整数的 **数组形式** `num` 是按照从左到右的顺序表示其数字的数组。

- 例如，对于 `num = 1321` ，数组形式是 `[1,3,2,1]` 。

给定 `num` ，整数的 **数组形式** ，和整数 `k` ，返回 *整数 `num + k` 的 **数组形式*** 。

**示例 1：**

```
输入：num = [1,2,0,0], k = 34
输出：[1,2,3,4]
解释：1200 + 34 = 1234
```

**示例 2：**

```
输入：num = [2,7,4], k = 181
输出：[4,5,5]
解释：274 + 181 = 455
```

**示例 3：**

```
输入：num = [2,1,5], k = 806
输出：[1,0,2,1]
解释：215 + 806 = 1021
```

**提示：**

- `1 <= num.length <= 104`
- `0 <= num[i] <= 9`
- `num` 不包含任何前导零，除了零本身
- `1 <= k <= 104`

## English Statement

The **array-form** of an integer `num` is an array representing its digits in left to right order.

- For example, for `num = 1321`, the array form is `[1,3,2,1]`.

Given `num`, the **array-form** of an integer, and an integer `k`, return *the **array-form** of the integer* `num + k`.

**Example 1:**

```
Input: num = [1,2,0,0], k = 34
Output: [1,2,3,4]
Explanation: 1200 + 34 = 1234
```

**Example 2:**

```
Input: num = [2,7,4], k = 181
Output: [4,5,5]
Explanation: 274 + 181 = 455
```

**Example 3:**

```
Input: num = [2,1,5], k = 806
Output: [1,0,2,1]
Explanation: 215 + 806 = 1021
```

**Constraints:**

- `1 <= num.length <= 104`
- `0 <= num[i] <= 9`
- `num` does not contain any leading zeros except for the zero itself.
- `1 <= k <= 104`

## Hints

_No hints available._

## Similar Questions

- [两数相加](https://leetcode.cn/problems/add-two-numbers/) (Medium)
- [加一](https://leetcode.cn/problems/plus-one/) (Easy)
- [二进制求和](https://leetcode.cn/problems/add-binary/) (Medium)
- [字符串相加](https://leetcode.cn/problems/add-strings/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> addToArrayForm(vector<int>& num, int k) {
        
    }
};
```
