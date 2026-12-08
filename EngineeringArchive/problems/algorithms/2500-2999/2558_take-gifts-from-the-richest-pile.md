---
id: "2558"
slug: "take-gifts-from-the-richest-pile"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation","heap-priority-queue"]
ac_rate: 72.14921652421653
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/take-gifts-from-the-richest-pile/"
leetcode_com_url: "https://leetcode.com/problems/take-gifts-from-the-richest-pile/"
---

# 2558. 从数量最多的堆取走礼物 / Take Gifts From the Richest Pile

## 中文题目

给你一个整数数组 `gifts` ，表示各堆礼物的数量。每一秒，你需要执行以下操作：

- 选择礼物数量最多的那一堆。
- 如果不止一堆都符合礼物数量最多，从中选择任一堆即可。
- 将堆中的礼物数量减少到堆中原来礼物数量的平方根，向下取整。

返回在 `k` 秒后剩下的礼物数量*。*

**示例 1：**

```
输入：gifts = [25,64,9,4,100], k = 4
输出：29
解释： 
按下述方式取走礼物：
- 在第一秒，选中最后一堆，剩下 10 个礼物。
- 接着第二秒选中第二堆礼物，剩下 8 个礼物。
- 然后选中第一堆礼物，剩下 5 个礼物。
- 最后，再次选中最后一堆礼物，剩下 3 个礼物。
最后剩下的礼物数量分别是 [5,8,9,4,3] ，所以，剩下礼物的总数量是 29 。
```

**示例 2：**

```
输入：gifts = [1,1,1,1], k = 4
输出：4
解释：
在本例中，不管选中哪一堆礼物，都必须剩下 1 个礼物。 
也就是说，你无法获取任一堆中的礼物。 
所以，剩下礼物的总数量是 4 。
```

**提示：**

- `1 <= gifts.length <= 103`
- `1 <= gifts[i] <= 109`
- `1 <= k <= 103`

## English Statement

You are given an integer array `gifts` denoting the number of gifts in various piles. Every second, you do the following:

- Choose the pile with the maximum number of gifts.
- If there is more than one pile with the maximum number of gifts, choose any.
- Reduce the number of gifts in the pile to the floor of the square root of the original number of gifts in the pile.

Return *the number of gifts remaining after* `k` *seconds.*

**Example 1:**

```
Input: gifts = [25,64,9,4,100], k = 4
Output: 29
Explanation: 
The gifts are taken in the following way:
- In the first second, the last pile is chosen and 10 gifts are left behind.
- Then the second pile is chosen and 8 gifts are left behind.
- After that the first pile is chosen and 5 gifts are left behind.
- Finally, the last pile is chosen again and 3 gifts are left behind.
The final remaining gifts are [5,8,9,4,3], so the total number of gifts remaining is 29.
```

**Example 2:**

```
Input: gifts = [1,1,1,1], k = 4
Output: 4
Explanation: 
In this case, regardless which pile you choose, you have to leave behind 1 gift in each pile. 
That is, you can't take any pile with you. 
So, the total gifts remaining are 4.
```

**Constraints:**

- `1 <= gifts.length <= 103`
- `1 <= gifts[i] <= 109`
- `1 <= k <= 103`

## Hints

- How can you keep track of the largest gifts in the array
- What is an efficient way to find the square root of a number?
- Can you keep adding up the values of the gifts while ensuring they are in a certain order?
- Can we use a priority queue or heap here?

## Similar Questions

- [移除石子使总数最小](https://leetcode.cn/problems/remove-stones-to-minimize-the-total/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long pickGifts(vector<int>& gifts, int k) {
        
    }
};
```
