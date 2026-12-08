---
id: "1345"
slug: "jump-game-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","array","hash-table"]
ac_rate: 47.84800576151446
likes: 305
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/jump-game-iv/"
leetcode_com_url: "https://leetcode.com/problems/jump-game-iv/"
---

# 1345. 跳跃游戏 IV / Jump Game IV

## 中文题目

给你一个整数数组 `arr` ，你一开始在数组的第一个元素处（下标为 0）。

每一步，你可以从下标 `i` 跳到下标 `i + 1` 、`i - 1` 或者 `j` ：

- `i + 1` 需满足：`i + 1 < arr.length`
- `i - 1` 需满足：`i - 1 >= 0`
- `j` 需满足：`arr[i] == arr[j]` 且 `i != j`

请你返回到达数组最后一个元素的下标处所需的 **最少操作次数** 。

注意：任何时候你都不能跳到数组外面。

**示例 1：**

```
输入：arr = [100,-23,-23,404,100,23,23,23,3,404]
输出：3
解释：那你需要跳跃 3 次，下标依次为 0 --> 4 --> 3 --> 9 。下标 9 为数组的最后一个元素的下标。
```

**示例 2：**

```
输入：arr = [7]
输出：0
解释：一开始就在最后一个元素处，所以你不需要跳跃。
```

**示例 3：**

```
输入：arr = [7,6,9,6,9,6,9,7]
输出：1
解释：你可以直接从下标 0 处跳到下标 7 处，也就是数组的最后一个元素处。
```

**提示：**

- `1 <= arr.length <= 5 * 104`
- `-108 <= arr[i] <= 108`

## English Statement

Given an array of integers `arr`, you are initially positioned at the first index of the array.

In one step you can jump from index `i` to index:

- `i + 1` where: `i + 1 < arr.length`.
- `i - 1` where: `i - 1 >= 0`.
- `j` where: `arr[i] == arr[j]` and `i != j`.

Return *the minimum number of steps* to reach the **last index** of the array.

Notice that you can not jump outside of the array at any time.

**Example 1:**

```
Input: arr = [100,-23,-23,404,100,23,23,23,3,404]
Output: 3
Explanation: You need three jumps from index 0 --> 4 --> 3 --> 9. Note that index 9 is the last index of the array.
```

**Example 2:**

```
Input: arr = [7]
Output: 0
Explanation: Start index is the last index. You do not need to jump.
```

**Example 3:**

```
Input: arr = [7,6,9,6,9,6,9,7]
Output: 1
Explanation: You can jump directly from index 0 to index 7 which is last index of the array.
```

**Constraints:**

- `1 <= arr.length <= 5 * 104`
- `-108 <= arr[i] <= 108`

## Hints

- Build a graph of n nodes where nodes are the indices of the array and edges for node i are nodes i+1, i-1, j where arr\[i\] == arr\[j\].
- Start bfs from node 0 and keep distance. The answer is the distance when you reach node n-1.

## Similar Questions

- [跳跃游戏 VII](https://leetcode.cn/problems/jump-game-vii/) (Medium)
- [跳跃游戏 VIII](https://leetcode.cn/problems/jump-game-viii/) (Medium)
- [达到末尾下标所需的最大跳跃次数](https://leetcode.cn/problems/maximum-number-of-jumps-to-reach-the-last-index/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minJumps(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minJumps(vector<int>& arr) {
        
    }
};
```
