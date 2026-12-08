---
id: "3151"
slug: "special-array-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 85.4866366400695
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/special-array-i/"
leetcode_com_url: "https://leetcode.com/problems/special-array-i/"
---

# 3151. 特殊数组 I / Special Array I

## 中文题目

如果数组的每一对相邻元素都是两个奇偶性不同的数字，则该数组被认为是一个 **特殊数组**。换句话说，每一对中的元素 **必须** 有一个是偶数，另一个是奇数。

你有一个整数数组 `nums`。如果 `nums` 是一个 **特殊数组** ，返回 `true`，否则返回 `false`。

**示例 1：**

**输入：**nums = \[1\]

**输出：**true

**解释：**

只有一个元素，所以答案为 `true`。

**示例 2：**

**输入：**nums = \[2,1,4\]

**输出：**true

**解释：**

只有两对相邻元素： `(2,1)` 和 `(1,4)`，它们都包含了奇偶性不同的数字，因此答案为 `true`。

**示例 3：**

**输入：**nums = \[4,3,1,6\]

**输出：**false

**解释：**

`nums[1]` 和 `nums[2]` 都是奇数。因此答案为 `false`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

An array is considered **special** if the *parity* of every pair of adjacent elements is different. In other words, one element in each pair **must** be even, and the other **must** be odd.

You are given an array of integers `nums`. Return `true` if `nums` is a **special** array, otherwise, return `false`.

**Example 1:**

**Input:** nums = \[1\]

**Output:** true

**Explanation:**

There is only one element. So the answer is `true`.

**Example 2:**

**Input:** nums = \[2,1,4\]

**Output:** true

**Explanation:**

There is only two pairs: `(2,1)` and `(1,4)`, and both of them contain numbers with different parity. So the answer is `true`.

**Example 3:**

**Input:** nums = \[4,3,1,6\]

**Output:** false

**Explanation:**

`nums[1]` and `nums[2]` are both odd. So the answer is `false`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Try to check the parity of each element and its previous element.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isArraySpecial(vector<int>& nums) {
        
    }
};
```
