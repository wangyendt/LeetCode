---
id: "768"
slug: "max-chunks-to-make-sorted-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","sorting","monotonic-stack"]
ac_rate: 57.62736160087154
likes: 343
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/max-chunks-to-make-sorted-ii/"
leetcode_com_url: "https://leetcode.com/problems/max-chunks-to-make-sorted-ii/"
---

# 768. 最多能完成排序的块 II / Max Chunks To Make Sorted II

## 中文题目

给你一个整数数组 `arr` 。

将 `arr` 分割成若干 **块** ，并将这些块分别进行排序。之后再连接起来，使得连接的结果和按升序排序后的原数组相同。

返回能将数组分成的最多块数？

**示例 1：**

```
输入：arr = [5,4,3,2,1]
输出：1
解释：
将数组分成2块或者更多块，都无法得到所需的结果。 
例如，分成 [5, 4], [3, 2, 1] 的结果是 [4, 5, 1, 2, 3]，这不是有序的数组。 
```

**示例 2：**

```
输入：arr = [2,1,3,4,4]
输出：4
解释：
可以把它分成两块，例如 [2, 1], [3, 4, 4]。 
然而，分成 [2, 1], [3], [4], [4] 可以得到最多的块数。 
```

**提示：**

- `1 <= arr.length <= 2000`
- `0 <= arr[i] <= 108`

## English Statement

You are given an integer array `arr`.

We split `arr` into some number of **chunks** (i.e., partitions), and individually sort each chunk. After concatenating them, the result should equal the sorted array.

Return *the largest number of chunks we can make to sort the array*.

**Example 1:**

```
Input: arr = [5,4,3,2,1]
Output: 1
Explanation:
Splitting into two or more chunks will not return the required result.
For example, splitting into [5, 4], [3, 2, 1] will result in [4, 5, 1, 2, 3], which isn't sorted.
```

**Example 2:**

```
Input: arr = [2,1,3,4,4]
Output: 4
Explanation:
We can split into two chunks, such as [2, 1], [3, 4, 4].
However, splitting into [2, 1], [3], [4], [4] is the highest number of chunks possible.
```

**Constraints:**

- `1 <= arr.length <= 2000`
- `0 <= arr[i] <= 108`

## Hints

- Each k for which some permutation of arr\[:k\] is equal to sorted(arr)\[:k\] is where we should cut each chunk.

## Similar Questions

- [最多能完成排序的块](https://leetcode.cn/problems/max-chunks-to-make-sorted/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxChunksToSorted(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxChunksToSorted(vector<int>& arr) {
        
    }
};
```
