---
id: "3895"
slug: "count-digit-appearances"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 86.90221270521056
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-digit-appearances/"
leetcode_com_url: "https://leetcode.com/problems/count-digit-appearances/"
---

# 3895. 统计数字出现总次数 / Count Digit Appearances

## 中文题目

给你一个整数数组 `nums` 和一个整数 `digit`。

返回在 `nums` 所有元素的十进制表示中 `digit` 出现的总次数。

**示例 1：**

**输入：** nums = \[12,54,32,22\], digit = 2

**输出：** 4

**解释：**

数字 2 在 12 和 32 中出现一次，在 22 中出现两次。因此，数字 2 出现的总次数为 4。

**示例 2：**

**输入：** nums = \[1,34,7\], digit = 9

**输出：** 0

**解释：**

数字 9 没有出现在 `nums` 中任何元素的十进制表示中，所以数字 9 出现的总次数为 0。

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106`
- `0 <= digit <= 9`

## English Statement

You are given an integer array `nums` and an integer `digit`.

Return the total number of times `digit` appears in the decimal representation of all elements in `nums`.

**Example 1:**

**Input:** nums = \[12,54,32,22\], digit = 2

**Output:** 4

**Explanation:**

The digit 2 appears once in 12 and 32, and twice in 22. Thus, the total number of times digit 2 appears is 4.

**Example 2:**

**Input:** nums = \[1,34,7\], digit = 9

**Output:** 0

**Explanation:**

The digit 9 does not appear in the decimal representation of any element in `nums`, so the total number of times digit 9 appears is 0.

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 106​​​​​​​`
- `0 <= digit <= 9`

## Hints

- Parse and simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countDigitOccurrences(vector<int>& nums, int digit) {
        
    }
};
```
