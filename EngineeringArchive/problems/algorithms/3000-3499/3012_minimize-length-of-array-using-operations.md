---
id: "3012"
slug: "minimize-length-of-array-using-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","math","number-theory"]
ac_rate: 33.713843474896
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-length-of-array-using-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimize-length-of-array-using-operations/"
---

# 3012. 通过操作使数组长度最小 / Minimize Length of Array Using Operations

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，它只包含 **正** 整数。

你的任务是通过进行以下操作 **任意次** （可以是 0 次） **最小化** `nums` 的长度：

- 在 `nums` 中选择 **两个不同** 的下标 `i` 和 `j` ，满足 `nums[i] > 0` 且 `nums[j] > 0` 。
- 将结果 `nums[i] % nums[j]` 插入 `nums` 的结尾。
- 将 `nums` 中下标为 `i` 和 `j` 的元素删除。

请你返回一个整数，它表示进行任意次操作以后 `nums` 的 **最小长度** 。

**示例 1：**

```
输入：nums = [1,4,3,1]
输出：1
解释：使数组长度最小的一种方法是：
操作 1 ：选择下标 2 和 1 ，插入 nums[2] % nums[1] 到数组末尾，得到 [1,4,3,1,3] ，然后删除下标为 2 和 1 的元素。
nums 变为 [1,1,3] 。
操作 2 ：选择下标 1 和 2 ，插入 nums[1] % nums[2] 到数组末尾，得到 [1,1,3,1] ，然后删除下标为 1 和 2 的元素。
nums 变为 [1,1] 。
操作 3 ：选择下标 1 和 0 ，插入 nums[1] % nums[0] 到数组末尾，得到 [1,1,0] ，然后删除下标为 1 和 0 的元素。
nums 变为 [0] 。
nums 的长度无法进一步减小，所以答案为 1 。
1 是可以得到的最小长度。
```

**示例 2：**

```
输入：nums = [5,5,5,10,5]
输出：2
解释：使数组长度最小的一种方法是：
操作 1 ：选择下标 0 和 3 ，插入 nums[0] % nums[3] 到数组末尾，得到 [5,5,5,10,5,5] ，然后删除下标为 0 和 3 的元素。
nums 变为 [5,5,5,5] 。
操作 2 ：选择下标 2 和 3 ，插入 nums[2] % nums[3] 到数组末尾，得到 [5,5,5,5,0] ，然后删除下标为 2 和 3 的元素。
nums 变为 [5,5,0] 。
操作 3 ：选择下标 0 和 1 ，插入 nums[0] % nums[1] 到数组末尾，得到 [5,5,0,0] ，然后删除下标为 0 和 1 的元素。
nums 变为 [0,0] 。
nums 的长度无法进一步减小，所以答案为 2 。
2 是可以得到的最小长度。
```

**示例 3：**

```
输入：nums = [2,3,4]
输出：1
解释：使数组长度最小的一种方法是：
操作 1 ：选择下标 1 和 2 ，插入 nums[1] % nums[2] 到数组末尾，得到 [2,3,4,3] ，然后删除下标为 1 和 2 的元素。
nums 变为 [2,3] 。
操作 2 ：选择下标 1 和 0 ，插入 nums[1] % nums[0] 到数组末尾，得到 [2,3,1] ，然后删除下标为 1 和 0 的元素。
nums 变为 [1] 。
nums 的长度无法进一步减小，所以答案为 1 。
1 是可以得到的最小长度。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums` containing **positive** integers.

Your task is to **minimize** the length of `nums` by performing the following operations **any** number of times (including zero):

- Select **two** **distinct** indices `i` and `j` from `nums`, such that `nums[i] > 0` and `nums[j] > 0`.
- Insert the result of `nums[i] % nums[j]` at the end of `nums`.
- Delete the elements at indices `i` and `j` from `nums`.

Return *an integer denoting the **minimum** **length** of* `nums` *after performing the operation any number of times.*

**Example 1:**

```
Input: nums = [1,4,3,1]
Output: 1
Explanation: One way to minimize the length of the array is as follows:
Operation 1: Select indices 2 and 1, insert nums[2] % nums[1] at the end and it becomes [1,4,3,1,3], then delete elements at indices 2 and 1.
nums becomes [1,1,3].
Operation 2: Select indices 1 and 2, insert nums[1] % nums[2] at the end and it becomes [1,1,3,1], then delete elements at indices 1 and 2.
nums becomes [1,1].
Operation 3: Select indices 1 and 0, insert nums[1] % nums[0] at the end and it becomes [1,1,0], then delete elements at indices 1 and 0.
nums becomes [0].
The length of nums cannot be reduced further. Hence, the answer is 1.
It can be shown that 1 is the minimum achievable length. 
```

**Example 2:**

```
Input: nums = [5,5,5,10,5]
Output: 2
Explanation: One way to minimize the length of the array is as follows:
Operation 1: Select indices 0 and 3, insert nums[0] % nums[3] at the end and it becomes [5,5,5,10,5,5], then delete elements at indices 0 and 3.
nums becomes [5,5,5,5]. 
Operation 2: Select indices 2 and 3, insert nums[2] % nums[3] at the end and it becomes [5,5,5,5,0], then delete elements at indices 2 and 3. 
nums becomes [5,5,0]. 
Operation 3: Select indices 0 and 1, insert nums[0] % nums[1] at the end and it becomes [5,5,0,0], then delete elements at indices 0 and 1.
nums becomes [0,0].
The length of nums cannot be reduced further. Hence, the answer is 2.
It can be shown that 2 is the minimum achievable length. 
```

**Example 3:**

```
Input: nums = [2,3,4]
Output: 1
Explanation: One way to minimize the length of the array is as follows: 
Operation 1: Select indices 1 and 2, insert nums[1] % nums[2] at the end and it becomes [2,3,4,3], then delete elements at indices 1 and 2.
nums becomes [2,3].
Operation 2: Select indices 1 and 0, insert nums[1] % nums[0] at the end and it becomes [2,3,1], then delete elements at indices 1 and 0.
nums becomes [1].
The length of nums cannot be reduced further. Hence, the answer is 1.
It can be shown that 1 is the minimum achievable length.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- The problem can be solved by considering different cases.
- Let the minimum value in `nums` be `x`; we can consider the following cases:
- If `x` occurs once: The minimum length of `nums` achievable in this case is `1`, since every other value, `y`, can be paired with `x`, resulting in deleting `x` and `y`, and inserting `x % y == x`, since `x < y`. So, only `x` remains after the operations.
- If there is a value `y` in `nums` such that `y % x` is not equal to `0`: The minimum achievable length in this case is `1` as well, because inserting `y % x` creates a new minimum, since `y % x < x`, returning to the first case.
- If neither of the previous cases holds, and `x` occurs `cnt` times: The minimum length of `nums` achievable in this case is `ceil(cnt / 2)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumArrayLength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumArrayLength(vector<int>& nums) {
        
    }
};
```
