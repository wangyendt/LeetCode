---
id: "3925"
slug: "concatenate-array-with-reverse"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 87.49671657473075
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/concatenate-array-with-reverse/"
leetcode_com_url: "https://leetcode.com/problems/concatenate-array-with-reverse/"
---

# 3925. 连接逆序数组 / Concatenate Array With Reverse

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

构造一个新的长度为 `2 * n` 的数组 `ans`，其中前 `n` 个元素与 `nums` 相同，后 `n` 个元素为 `nums` 的逆序。

具体而言，对于 `0 <= i <= n - 1`：

- `ans[i] = nums[i]`
- `ans[i + n] = nums[n - i - 1]`

返回整数数组 `ans`。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** \[1,2,3,3,2,1\]

**解释：**

`ans` 的前 `n` 个元素与 `nums` 相同。

接下来的 `n = 3` 个元素按照 `nums` 的逆序填入：

- `ans[3] = nums[2] = 3`
- `ans[4] = nums[1] = 2`
- `ans[5] = nums[0] = 1`

因此，`ans = [1, 2, 3, 3, 2, 1]`。

**示例 2：**

**输入：** nums = \[1\]

**输出：** \[1,1\]

**解释：**

数组逆序后保持不变。因此，`ans = [1, 1]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of length `n`.

Construct a new array `ans` of length `2 * n` such that the first `n` elements are the same as `nums`, and the next `n` elements are the elements of `nums` in reverse order.

Formally, for `0 <= i <= n - 1`:

- `ans[i] = nums[i]`
- `ans[i + n] = nums[n - i - 1]`

Return an integer array `ans`.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** \[1,2,3,3,2,1\]

**Explanation:**

The first `n` elements of `ans` are the same as `nums`.

For the next `n = 3` elements, each element is taken from `nums` in reverse order:

- `ans[3] = nums[2] = 3`
- `ans[4] = nums[1] = 2`
- `ans[5] = nums[0] = 1`

Thus, `ans = [1, 2, 3, 3, 2, 1]`.

**Example 2:**

**Input:** nums = \[1\]

**Output:** \[1,1\]

**Explanation:**

The array remains the same when reversed. Thus, `ans = [1, 1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Pure simulation problem.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> concatWithReverse(vector<int>& nums) {
        
    }
};
```
