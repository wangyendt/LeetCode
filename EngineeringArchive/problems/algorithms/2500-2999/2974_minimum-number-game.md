---
id: "2974"
slug: "minimum-number-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting","simulation","heap-priority-queue"]
ac_rate: 87.56052053565102
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-game/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-game/"
---

# 2974. 最小数字游戏 / Minimum Number Game

## 中文题目

你有一个下标从 **0** 开始、长度为 **偶数** 的整数数组 `nums` ，同时还有一个空数组 `arr` 。Alice 和 Bob 决定玩一个游戏，游戏中每一轮 Alice 和 Bob 都会各自执行一次操作。游戏规则如下：

- 每一轮，Alice 先从 `nums` 中移除一个 **最小** 元素，然后 Bob 执行同样的操作。
- 接着，Bob 会将移除的元素添加到数组 `arr` 中，然后 Alice 也执行同样的操作。
- 游戏持续进行，直到 `nums` 变为空。

返回结果数组 `arr` 。

**示例 1：**

```
输入：nums = [5,4,2,3]
输出：[3,2,5,4]
解释：第一轮，Alice 先移除 2 ，然后 Bob 移除 3 。然后 Bob 先将 3 添加到 arr 中，接着 Alice 再将 2 添加到 arr 中。于是 arr = [3,2] 。
第二轮开始时，nums = [5,4] 。Alice 先移除 4 ，然后 Bob 移除 5 。接着他们都将元素添加到 arr 中，arr 变为 [3,2,5,4] 。
```

**示例 2：**

```
输入：nums = [2,5]
输出：[5,2]
解释：第一轮，Alice 先移除 2 ，然后 Bob 移除 5 。然后 Bob 先将 5 添加到 arr 中，接着 Alice 再将 2 添加到 arr 中。于是 arr = [5,2] 。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums.length % 2 == 0`

## English Statement

You are given a **0-indexed** integer array `nums` of **even** length and there is also an empty array `arr`. Alice and Bob decided to play a game where in every round Alice and Bob will do one move. The rules of the game are as follows:

- Every round, first Alice will remove the **minimum** element from `nums`, and then Bob does the same.
- Now, first Bob will append the removed element in the array `arr`, and then Alice does the same.
- The game continues until `nums` becomes empty.

Return *the resulting array* `arr`.

**Example 1:**

```
Input: nums = [5,4,2,3]
Output: [3,2,5,4]
Explanation: In round one, first Alice removes 2 and then Bob removes 3. Then in arr firstly Bob appends 3 and then Alice appends 2. So arr = [3,2].
At the begining of round two, nums = [5,4]. Now, first Alice removes 4 and then Bob removes 5. Then both append in arr which becomes [3,2,5,4].
```

**Example 2:**

```
Input: nums = [2,5]
Output: [5,2]
Explanation: In round one, first Alice removes 2 and then Bob removes 5. Then in arr firstly Bob appends and then Alice appends. So arr = [5,2].
```

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `nums.length % 2 == 0`

## Hints

- Sort the array in increasing order and then swap the adjacent elements.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> numberGame(vector<int>& nums) {
        
    }
};
```
