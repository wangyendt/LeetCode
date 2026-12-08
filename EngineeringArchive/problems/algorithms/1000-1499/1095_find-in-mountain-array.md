---
id: "1095"
slug: "find-in-mountain-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","interactive","ternary-search"]
ac_rate: 38.755313722156096
likes: 208
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-in-mountain-array/"
leetcode_com_url: "https://leetcode.com/problems/find-in-mountain-array/"
---

# 1095. 山脉数组中查找目标值 / Find in Mountain Array

## 中文题目

（这是一个 **交互式问题** ）

你可以将一个数组 `arr` 称为 **山脉数组** 当且仅当：

- `arr.length >= 3`
- 存在一些 `0 < i < arr.length - 1` 的 `i` 使得：

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

给定一个山脉数组 `mountainArr` ，返回 **最小** 的 `index` 使得 `mountainArr.get(index) == target`。如果不存在这样的 `index`，返回 `-1` 。

**你无法直接访问山脉数组**。你只能使用 `MountainArray` 接口来访问数组：

- `MountainArray.get(k)` 返回数组中下标为 `k` 的元素（从 0 开始）。
- `MountainArray.length()` 返回数组的长度。

调用 `MountainArray.get` 超过 `100` 次的提交会被判定为错误答案。此外，任何试图绕过在线评测的解决方案都将导致取消资格。

**示例 1：**

```
输入：mountainArr = [1,2,3,4,5,3,1], target = 3
输出：2
解释：3 在数组中出现了两次，下标分别为 2 和 5，我们返回最小的下标 2。
```

**示例 2：**

```
输入：mountainArr = [0,1,2,4,2,1], target = 3
输出：-1
解释：3 在数组中没有出现，返回 -1。
```

**提示：**

- `3 <= mountainArr.length() <= 104`
- `0 <= target <= 109`
- `0 <= mountainArr.get(index) <= 109`

## English Statement

*(This problem is an **interactive problem**.)*

You may recall that an array `arr` is a **mountain array** if and only if:

- `arr.length >= 3`
- There exists some `i` with `0 < i < arr.length - 1` such that:

  - `arr[0] < arr[1] < ... < arr[i - 1] < arr[i]`
  - `arr[i] > arr[i + 1] > ... > arr[arr.length - 1]`

Given a mountain array `mountainArr`, return the **minimum** `index` such that `mountainArr.get(index) == target`. If such an `index` does not exist, return `-1`.

**You cannot access the mountain array directly.** You may only access the array using a `MountainArray` interface:

- `MountainArray.get(k)` returns the element of the array at index `k` (0-indexed).
- `MountainArray.length()` returns the length of the array.

Submissions making more than `100` calls to `MountainArray.get` will be judged *Wrong Answer*. Also, any solutions that attempt to circumvent the judge will result in disqualification.

**Example 1:**

```
Input: mountainArr = [1,2,3,4,5,3,1], target = 3
Output: 2
Explanation: 3 exists in the array, at index=2 and index=5. Return the minimum index, which is 2.
```

**Example 2:**

```
Input: mountainArr = [0,1,2,4,2,1], target = 3
Output: -1
Explanation: 3 does not exist in the array, so we return -1.
```

**Constraints:**

- `3 <= mountainArr.length() <= 104`
- `0 <= target <= 109`
- `0 <= mountainArr.get(index) <= 109`

## Hints

- Based on whether A\[i-1\] < A\[i\] < A\[i+1\], A\[i-1\] < A\[i\] > A\[i+1\], or A\[i-1\] > A\[i\] > A\[i+1\], we are either at the left side, peak, or right side of the mountain. We can binary search to find the peak. After finding the peak, we can binary search two more times to find whether the value occurs on either side of the peak.

## Similar Questions

- [山脉数组的峰顶索引](https://leetcode.cn/problems/peak-index-in-a-mountain-array/) (Medium)
- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [适合野炊的日子](https://leetcode.cn/problems/find-good-days-to-rob-the-bank/) (Medium)
- [找到稳定山的下标](https://leetcode.cn/problems/find-indices-of-stable-mountains/) (Easy)

## Python3 Starter Code

```python
# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        
```

## C++ Starter Code

```cpp
/**
 * // This is the MountainArray's API interface.
 * // You should not implement it, or speculate about its implementation
 * class MountainArray {
 *   public:
 *     int get(int index);
 *     int length();
 * };
 */

class Solution {
public:
    int findInMountainArray(int target, MountainArray &mountainArr) {
        
    }
};
```
