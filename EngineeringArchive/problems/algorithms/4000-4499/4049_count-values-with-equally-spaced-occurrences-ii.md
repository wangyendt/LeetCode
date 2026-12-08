---
id: "4049"
slug: "count-values-with-equally-spaced-occurrences-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 73.37164750957854
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-values-with-equally-spaced-occurrences-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-values-with-equally-spaced-occurrences-ii/"
---

# 4049. 统计等间距出现整数数目 II / Count Values With Equally Spaced Occurrences II

## 中文题目

给你一个整数数组 `nums`。

如果一个整数 `x` 满足以下条件，则被称为 **特别** 的：

- `x` 在 `nums` 中 **至少出现三次**。
- `x` 的 **所有** 出现，在 `nums` 中都是 **等间隔** 的。换句话说，如果 `x` 的所有出现位置的下标为 `i1 < i2 < ... < im`，那么 `i2 - i1 = i3 - i2 = ... = im - im-1`。

返回 `nums` 中 **不同** 特别整数的数量。

**示例 1:**

**输入:** nums = \[1,8,1,5,1,5,8,5\]

**输出:** 2

**解释:**

- 1 是特别的，因为它出现的等间隔下标为 0、2 和 4。
- 5 是特别的，因为它出现的等间隔下标为 3、5 和 7。
- 8 不是特别的，因为它只出现了两次。

因此，答案是 2。

**示例 2:**

**输入:** nums = \[8,8,8,8\]

**输出:** 1

**解释:**

8 是特别的，因为它出现的等间隔下标为 0、1、2 和 3。因此，答案是 1。

**示例 3:**

**输入:** nums = \[8,6,6,8,8\]

**输出:** 0

**解释:**

8 出现的下标为 0、3 和 4，这些下标不是等间隔的。6 只出现了两次。因此，没有整数是特别的。

**提示:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

An integer `x` is called **special** if:

- `x` appears **at least three** times in `nums`.
- **All** occurrences of `x` are **equally spaced** in `nums`. In other words, if all occurrences of `x` are at indices `i1 < i2 < ... < im`, then `i2 - i1 = i3 - i2 = ... = im - im-1`.

Return the number of **distinct** special integers in `nums`.

**Example 1:**

**Input:** nums = \[1,8,1,5,1,5,8,5\]

**Output:** 2

**Explanation:**

- 1 is special because it occurs at equally spaced indices 0, 2, and 4.
- 5 is special because it occurs at equally spaced indices 3, 5, and 7.
- 8 is not special because it occurs only twice.

Therefore, the answer is 2.

**Example 2:**

**Input:** nums = \[8,8,8,8\]

**Output:** 1

**Explanation:**

8 is special because it occurs at equally spaced indices 0, 1, 2, and 3. Therefore, the answer is 1.

**Example 3:**

**Input:** nums = \[8,6,6,8,8\]

**Output:** 0

**Explanation:**

8 occurs at indices 0, 3, and 4, which are not equally spaced. 6 occurs only twice. Therefore, no integer is special.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Use a hash map to group occurrence indices by value. A value is special if its group contains at least three indices and every consecutive gap equals the first gap.

## Similar Questions

- [统计等间距出现整数数目 I](https://leetcode.cn/problems/count-values-with-equally-spaced-occurrences-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSpecialIntegers(vector<int>& nums) {
        
    }
};
```
