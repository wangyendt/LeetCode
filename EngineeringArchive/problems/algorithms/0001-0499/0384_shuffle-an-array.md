---
id: "384"
slug: "shuffle-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","array","math","randomized"]
ac_rate: 62.60535151432095
likes: 376
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shuffle-an-array/"
leetcode_com_url: "https://leetcode.com/problems/shuffle-an-array/"
---

# 384. 打乱数组 / Shuffle an Array

## 中文题目

给你一个整数数组 `nums` ，设计算法来打乱一个没有重复元素的数组。打乱后，数组的所有排列应该是 **等可能** 的。

实现 `Solution` class:

- `Solution(int[] nums)` 使用整数数组 `nums` 初始化对象
- `int[] reset()` 重设数组到它的初始状态并返回
- `int[] shuffle()` 返回数组随机打乱后的结果

**示例 1：**

```
输入
["Solution", "shuffle", "reset", "shuffle"]
[[[1, 2, 3]], [], [], []]
输出
[null, [3, 1, 2], [1, 2, 3], [1, 3, 2]]

解释
Solution solution = new Solution([1, 2, 3]);
solution.shuffle();    // 打乱数组 [1,2,3] 并返回结果。任何 [1,2,3]的排列返回的概率应该相同。例如，返回 [3, 1, 2]
solution.reset();      // 重设数组到它的初始状态 [1, 2, 3] 。返回 [1, 2, 3]
solution.shuffle();    // 随机返回数组 [1, 2, 3] 打乱后的结果。例如，返回 [1, 3, 2]
```

**提示：**

- `1 <= nums.length <= 50`
- `-106 <= nums[i] <= 106`
- `nums` 中的所有元素都是 **唯一的**
- 最多可以调用 `104` 次 `reset` 和 `shuffle`

## English Statement

Given an integer array `nums`, design an algorithm to randomly shuffle the array. All permutations of the array should be **equally likely** as a result of the shuffling.

Implement the `Solution` class:

- `Solution(int[] nums)` Initializes the object with the integer array `nums`.
- `int[] reset()` Resets the array to its original configuration and returns it.
- `int[] shuffle()` Returns a random shuffling of the array.

**Example 1:**

```
Input
["Solution", "shuffle", "reset", "shuffle"]
[[[1, 2, 3]], [], [], []]
Output
[null, [3, 1, 2], [1, 2, 3], [1, 3, 2]]

Explanation
Solution solution = new Solution([1, 2, 3]);
solution.shuffle();    // Shuffle the array [1,2,3] and return its result.
                       // Any permutation of [1,2,3] must be equally likely to be returned.
                       // Example: return [3, 1, 2]
solution.reset();      // Resets the array back to its original configuration [1,2,3]. Return [1, 2, 3]
solution.shuffle();    // Returns the random shuffling of array [1,2,3]. Example: return [1, 3, 2]

```

**Constraints:**

- `1 <= nums.length <= 50`
- `-106 <= nums[i] <= 106`
- All the elements of `nums` are **unique**.
- At most `104` calls **in total** will be made to `reset` and `shuffle`.

## Hints

- The solution expects that we always use the original array to shuffle() else some of the test cases fail. (Credits; @snehasingh31)

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:

    def __init__(self, nums: list[int]):
        

    def reset(self) -> list[int]:
        

    def shuffle(self) -> list[int]:
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()
```

## C++ Starter Code

```cpp
class Solution {
public:
    Solution(vector<int>& nums) {
        
    }
    
    vector<int> reset() {
        
    }
    
    vector<int> shuffle() {
        
    }
};

/**
 * Your Solution object will be instantiated and called as such:
 * Solution* obj = new Solution(nums);
 * vector<int> param_1 = obj->reset();
 * vector<int> param_2 = obj->shuffle();
 */
```
