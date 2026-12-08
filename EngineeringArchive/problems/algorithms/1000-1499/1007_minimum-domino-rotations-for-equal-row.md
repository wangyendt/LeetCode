---
id: "1007"
slug: "minimum-domino-rotations-for-equal-row"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 55.59711592883333
likes: 170
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-domino-rotations-for-equal-row/"
leetcode_com_url: "https://leetcode.com/problems/minimum-domino-rotations-for-equal-row/"
---

# 1007. 行相等的最少多米诺旋转 / Minimum Domino Rotations For Equal Row

## 中文题目

在一排多米诺骨牌中，`tops[i]` 和 `bottoms[i]` 分别代表第 `i` 个多米诺骨牌的上半部分和下半部分。（一个多米诺是两个从 1 到 6 的数字同列平铺形成的 —— 该平铺的每一半上都有一个数字。）

我们可以旋转第 `i` 张多米诺，使得 `tops[i]` 和 `bottoms[i]` 的值交换。

返回能使 `tops` 中所有值或者 `bottoms` 中所有值都相同的最小旋转次数。

如果无法做到，返回 `-1`.

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/05/14/domino.png)

```
输入：tops = [2,1,2,4,2,2], bottoms = [5,2,6,2,3,2]
输出：2
解释： 
图一表示：在我们旋转之前， tops 和 bottoms 给出的多米诺牌。 
如果我们旋转第二个和第四个多米诺骨牌，我们可以使上面一行中的每个值都等于 2，如图二所示。 
```

**示例 2：**

```
输入：tops = [3,5,1,2,3], bottoms = [3,6,3,3,4]
输出：-1
解释： 在这种情况下，不可能旋转多米诺牌使一行的值相等。
```

**提示：**

- `2 <= tops.length <= 2 * 104`
- `bottoms.length == tops.length`
- `1 <= tops[i], bottoms[i] <= 6`

## English Statement

In a row of dominoes, `tops[i]` and `bottoms[i]` represent the top and bottom halves of the `ith` domino. (A domino is a tile with two numbers from 1 to 6 - one on each half of the tile.)

We may rotate the `ith` domino, so that `tops[i]` and `bottoms[i]` swap values.

Return the minimum number of rotations so that all the values in `tops` are the same, or all the values in `bottoms` are the same.

If it cannot be done, return `-1`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/05/14/domino.png)

```
Input: tops = [2,1,2,4,2,2], bottoms = [5,2,6,2,3,2]
Output: 2
Explanation: 
The first figure represents the dominoes as given by tops and bottoms: before we do any rotations.
If we rotate the second and fourth dominoes, we can make every value in the top row equal to 2, as indicated by the second figure.
```

**Example 2:**

```
Input: tops = [3,5,1,2,3], bottoms = [3,6,3,3,4]
Output: -1
Explanation: 
In this case, it is not possible to rotate the dominoes to make one row of values equal.
```

**Constraints:**

- `2 <= tops.length <= 2 * 104`
- `bottoms.length == tops.length`
- `1 <= tops[i], bottoms[i] <= 6`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minDominoRotations(self, tops: List[int], bottoms: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDominoRotations(vector<int>& tops, vector<int>& bottoms) {
        
    }
};
```
