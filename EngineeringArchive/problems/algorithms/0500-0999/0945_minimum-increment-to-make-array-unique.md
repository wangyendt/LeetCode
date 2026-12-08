---
id: "945"
slug: "minimum-increment-to-make-array-unique"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","counting","sorting"]
ac_rate: 49.46635379607903
likes: 287
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-increment-to-make-array-unique/"
leetcode_com_url: "https://leetcode.com/problems/minimum-increment-to-make-array-unique/"
---

# 945. 使数组唯一的最小增量 / Minimum Increment to Make Array Unique

## 中文题目

给你一个整数数组 `nums` 。每次 move 操作将会选择任意一个满足 `0 <= i < nums.length` 的下标 `i`，并将 `nums[i]` 递增 `1`。

返回使 `nums` 中的每个值都变成唯一的所需要的最少操作次数。

生成的测试用例保证答案在 32 位整数范围内。

**示例 1：**

```
输入：nums = [1,2,2]
输出：1
解释：经过一次 move 操作，数组将变为 [1, 2, 3]。
```

**示例 2：**

```
输入：nums = [3,2,1,2,1,7]
输出：6
解释：经过 6 次 move 操作，数组将变为 [3, 4, 1, 2, 5, 7]。
可以看出 5 次或 5 次以下的 move 操作是不能让数组的每个值唯一的。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`. In one move, you can pick an index `i` where `0 <= i < nums.length` and increment `nums[i]` by `1`.

Return *the minimum number of moves to make every value in* `nums` ***unique***.

The test cases are generated so that the answer fits in a 32-bit integer.

**Example 1:**

```
Input: nums = [1,2,2]
Output: 1
Explanation: After 1 move, the array could be [1, 2, 3].
```

**Example 2:**

```
Input: nums = [3,2,1,2,1,7]
Output: 6
Explanation: After 6 moves, the array could be [3, 4, 1, 2, 5, 7].
It can be shown that it is impossible for the array to have all unique values with 5 or less moves.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

_No hints available._

## Similar Questions

- [最少操作使数组递增](https://leetcode.cn/problems/minimum-operations-to-make-the-array-increasing/) (Easy)
- [K 次增加后的最大乘积](https://leetcode.cn/problems/maximum-product-after-k-increments/) (Medium)
- [使数组元素互不相同所需的最少操作次数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-elements-in-array-distinct/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minIncrementForUnique(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minIncrementForUnique(vector<int>& nums) {
        
    }
};
```
