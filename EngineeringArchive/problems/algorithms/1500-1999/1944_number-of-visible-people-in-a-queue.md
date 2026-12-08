---
id: "1944"
slug: "number-of-visible-people-in-a-queue"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 69.90974041971825
likes: 186
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-visible-people-in-a-queue/"
leetcode_com_url: "https://leetcode.com/problems/number-of-visible-people-in-a-queue/"
---

# 1944. 队列中可以看到的人数 / Number of Visible People in a Queue

## 中文题目

有 `n` 个人排成一个队列，**从左到右** 编号为 `0` 到 `n - 1` 。给你以一个整数数组 `heights` ，每个整数 **互不相同**，`heights[i]` 表示第 `i` 个人的高度。

一个人能 **看到** 他右边另一个人的条件是这两人之间的所有人都比他们两人 **矮** 。更正式的，第 `i` 个人能看到第 `j` 个人的条件是 `i < j` 且 `min(heights[i], heights[j]) > max(heights[i+1], heights[i+2], ..., heights[j-1])` 。

请你返回一个长度为 `n` 的数组 `answer` ，其中 `answer[i]` 是第 `i` 个人在他右侧队列中能 **看到** 的 **人数** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/29/queue-plane.jpg)

```
输入：heights = [10,6,8,5,11,9]
输出：[3,1,2,1,1,0]
解释：
第 0 个人能看到编号为 1 ，2 和 4 的人。
第 1 个人能看到编号为 2 的人。
第 2 个人能看到编号为 3 和 4 的人。
第 3 个人能看到编号为 4 的人。
第 4 个人能看到编号为 5 的人。
第 5 个人谁也看不到因为他右边没人。
```

**示例 2：**

```
输入：heights = [5,1,2,3,10]
输出：[4,1,1,1,0]
```

**提示：**

- `n == heights.length`
- `1 <= n <= 105`
- `1 <= heights[i] <= 105`
- `heights` 中所有数 **互不相同** 。

## English Statement

There are `n` people standing in a queue, and they numbered from `0` to `n - 1` in **left to right** order. You are given an array `heights` of **distinct** integers where `heights[i]` represents the height of the `ith` person.

A person can **see** another person to their right in the queue if everybody in between is **shorter** than both of them. More formally, the `ith` person can see the `jth` person if `i < j` and `min(heights[i], heights[j]) > max(heights[i+1], heights[i+2], ..., heights[j-1])`.

Return *an array* `answer` *of length* `n` *where* `answer[i]` *is the **number of people** the* `ith` *person can **see** to their right in the queue*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/29/queue-plane.jpg)

```
Input: heights = [10,6,8,5,11,9]
Output: [3,1,2,1,1,0]
Explanation:
Person 0 can see person 1, 2, and 4.
Person 1 can see person 2.
Person 2 can see person 3 and 4.
Person 3 can see person 4.
Person 4 can see person 5.
Person 5 can see no one since nobody is to the right of them.
```

**Example 2:**

```
Input: heights = [5,1,2,3,10]
Output: [4,1,1,1,0]
```

**Constraints:**

- `n == heights.length`
- `1 <= n <= 105`
- `1 <= heights[i] <= 105`
- All the values of `heights` are **unique**.

## Hints

- How to solve this problem in quadratic complexity ?
- For every subarray start at index i, keep finding new maximum values until a value larger than arr\[i\] is found.
- Since the limits are high, you need a linear solution.
- Use a stack to keep the values of the array sorted as you iterate the array from the end to the start.
- Keep popping from the stack the elements in sorted order until a value larger than arr\[i\] is found, these are the ones that person i can see.

## Similar Questions

- [能看到海景的建筑物](https://leetcode.cn/problems/buildings-with-an-ocean-view/) (Medium)
- [子数组范围和](https://leetcode.cn/problems/sum-of-subarray-ranges/) (Medium)
- [巫师的总力量和](https://leetcode.cn/problems/sum-of-total-strength-of-wizards/) (Hard)
- [在一个网格中可以看到的人数](https://leetcode.cn/problems/number-of-people-that-can-be-seen-in-a-grid/) (Medium)
- [找到 Alice 和 Bob 可以相遇的建筑](https://leetcode.cn/problems/find-building-where-alice-and-bob-can-meet/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> canSeePersonsCount(vector<int>& heights) {
        
    }
};
```
