---
id: "398"
slug: "random-pick-index"
difficulty: "Medium"
category: "Algorithms"
tags: ["reservoir-sampling","hash-table","math","randomized"]
ac_rate: 67.98887991741704
likes: 297
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/random-pick-index/"
leetcode_com_url: "https://leetcode.com/problems/random-pick-index/"
---

# 398. 随机数索引 / Random Pick Index

## 中文题目

给你一个可能含有 **重复元素** 的整数数组 `nums` ，请你随机输出给定的目标数字 `target` 的索引。你可以假设给定的数字一定存在于数组中。

实现 `Solution` 类：

- `Solution(int[] nums)` 用数组 `nums` 初始化对象。
- `int pick(int target)` 从 `nums` 中选出一个满足 `nums[i] == target` 的随机索引 `i` 。如果存在多个有效的索引，则每个索引的返回概率应当相等。

**示例：**

```
输入
["Solution", "pick", "pick", "pick"]
[[[1, 2, 3, 3, 3]], [3], [1], [3]]
输出
[null, 4, 0, 2]

解释
Solution solution = new Solution([1, 2, 3, 3, 3]);
solution.pick(3); // 随机返回索引 2, 3 或者 4 之一。每个索引的返回概率应该相等。
solution.pick(1); // 返回 0 。因为只有 nums[0] 等于 1 。
solution.pick(3); // 随机返回索引 2, 3 或者 4 之一。每个索引的返回概率应该相等。
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `-231 <= nums[i] <= 231 - 1`
- `target` 是 `nums` 中的一个整数
- 最多调用 `pick` 函数 `104` 次

## English Statement

Given an integer array `nums` with possible **duplicates**, randomly output the index of a given `target` number. You can assume that the given target number must exist in the array.

Implement the `Solution` class:

- `Solution(int[] nums)` Initializes the object with the array `nums`.
- `int pick(int target)` Picks a random index `i` from `nums` where `nums[i] == target`. If there are multiple valid i's, then each index should have an equal probability of returning.

**Example 1:**

```
Input
["Solution", "pick", "pick", "pick"]
[[[1, 2, 3, 3, 3]], [3], [1], [3]]
Output
[null, 4, 0, 2]

Explanation
Solution solution = new Solution([1, 2, 3, 3, 3]);
solution.pick(3); // It should return either index 2, 3, or 4 randomly. Each index should have equal probability of returning.
solution.pick(1); // It should return 0. Since in the array only nums[0] is equal to 1.
solution.pick(3); // It should return either index 2, 3, or 4 randomly. Each index should have equal probability of returning.
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `-231 <= nums[i] <= 231 - 1`
- `target` is an integer from `nums`.
- At most `104` calls will be made to `pick`.

## Hints

_No hints available._

## Similar Questions

- [链表随机节点](https://leetcode.cn/problems/linked-list-random-node/) (Medium)
- [黑名单中的随机数](https://leetcode.cn/problems/random-pick-with-blacklist/) (Hard)
- [按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight/) (Medium)

## Python3 Starter Code

```python
class Solution:

    def __init__(self, nums: list[int]):
        

    def pick(self, target: int) -> int:
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.pick(target)
```

## C++ Starter Code

```cpp
class Solution {
public:
    Solution(vector<int>& nums) {
        
    }
    
    int pick(int target) {
        
    }
};

/**
 * Your Solution object will be instantiated and called as such:
 * Solution* obj = new Solution(nums);
 * int param_1 = obj->pick(target);
 */
```
