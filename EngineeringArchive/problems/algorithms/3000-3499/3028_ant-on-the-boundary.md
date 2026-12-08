---
id: "3028"
slug: "ant-on-the-boundary"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","prefix-sum","simulation"]
ac_rate: 82.99849170437406
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/ant-on-the-boundary/"
leetcode_com_url: "https://leetcode.com/problems/ant-on-the-boundary/"
---

# 3028. 边界上的蚂蚁 / Ant on the Boundary

## 中文题目

边界上有一只蚂蚁，它有时向 **左** 走，有时向 **右** 走。

给你一个 **非零** 整数数组 `nums` 。蚂蚁会按顺序读取 `nums` 中的元素，从第一个元素开始直到结束。每一步，蚂蚁会根据当前元素的值移动：

- 如果 `nums[i] < 0` ，向 **左** 移动 `-nums[i]`单位。
- 如果 `nums[i] > 0` ，向 **右** 移动 `nums[i]`单位。

返回蚂蚁 **返回** 到边界上的次数。

**注意：**

- 边界两侧有无限的空间。
- 只有在蚂蚁移动了 `|nums[i]|` 单位后才检查它是否位于边界上。换句话说，如果蚂蚁只是在移动过程中穿过了边界，则不会计算在内。

**示例 1：**

```
输入：nums = [2,3,-5]
输出：1
解释：第 1 步后，蚂蚁距边界右侧 2 单位远。
第 2 步后，蚂蚁距边界右侧 5 单位远。
第 3 步后，蚂蚁位于边界上。
所以答案是 1 。
```

**示例 2：**

```
输入：nums = [3,2,-3,-4]
输出：0
解释：第 1 步后，蚂蚁距边界右侧 3 单位远。
第 2 步后，蚂蚁距边界右侧 5 单位远。
第 3 步后，蚂蚁距边界右侧 2 单位远。
第 4 步后，蚂蚁距边界左侧 2 单位远。
蚂蚁从未返回到边界上，所以答案是 0 。
```

**提示：**

- `1 <= nums.length <= 100`
- `-10 <= nums[i] <= 10`
- `nums[i] != 0`

## English Statement

An ant is on a boundary. It sometimes goes **left** and sometimes **right**.

You are given an array of **non-zero** integers `nums`. The ant starts reading `nums` from the first element of it to its end. At each step, it moves according to the value of the current element:

- If `nums[i] < 0`, it moves **left** by `-nums[i]` units.
- If `nums[i] > 0`, it moves **right** by `nums[i]` units.

Return *the number of times the ant **returns** to the boundary.*

**Notes:**

- There is an infinite space on both sides of the boundary.
- We check whether the ant is on the boundary only after it has moved `|nums[i]|` units. In other words, if the ant crosses the boundary during its movement, it does not count.

**Example 1:**

```
Input: nums = [2,3,-5]
Output: 1
Explanation: After the first step, the ant is 2 steps to the right of the boundary.
After the second step, the ant is 5 steps to the right of the boundary.
After the third step, the ant is on the boundary.
So the answer is 1.
```

**Example 2:**

```
Input: nums = [3,2,-3,-4]
Output: 0
Explanation: After the first step, the ant is 3 steps to the right of the boundary.
After the second step, the ant is 5 steps to the right of the boundary.
After the third step, the ant is 2 steps to the right of the boundary.
After the fourth step, the ant is 2 steps to the left of the boundary.
The ant never returned to the boundary, so the answer is 0.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `-10 <= nums[i] <= 10`
- `nums[i] != 0`

## Hints

- Define a variable and add `nums[i]` to it in each step.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def returnToBoundaryCount(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int returnToBoundaryCount(vector<int>& nums) {
        
    }
};
```
