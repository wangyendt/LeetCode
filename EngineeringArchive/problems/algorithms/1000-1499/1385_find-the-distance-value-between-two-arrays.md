---
id: "1385"
slug: "find-the-distance-value-between-two-arrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 67.88541650654082
likes: 200
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-distance-value-between-two-arrays/"
leetcode_com_url: "https://leetcode.com/problems/find-the-distance-value-between-two-arrays/"
---

# 1385. 两个数组间的距离值 / Find the Distance Value Between Two Arrays

## 中文题目

给定两个整数数组 `arr1` 和 `arr2`，以及一个整数 `d`。

如果对于每个元素 `arr2[j]`，都满足 `|arr1[i] - arr2[j]| > d`，则称元素 `arr1[i]` 是 **远离** 的。换句话说，`arr2` 中不存在与该元素距离不超过 `d` 的元素。

返回 **距离值**，即 `arr1` 中 **远离** 元素的数量。

**示例 1：**

**输入：** arr1 = \[4,5,8\], arr2 = \[10,9,1,8\], d = 2

**输出：** 2

**解释：**

- 4 是远离元素。`arr2` 中与它最接近的值是 1，且 `|4 - 1| = 3`，大于 `d = 2`。
- 5 是远离元素。`arr2` 中与它最接近的值是 8，且 `|5 - 8| = 3`，大于 `d = 2`。
- 8 不是远离元素，因为 `|8 - 8| = 0`，不超过 `d = 2`。
- 共有两个远离元素，因此距离值为 2。

**示例 2：**

**输入：** arr1 = \[1,4,2,3\], arr2 = \[-4,-3,6,10,20,30\], d = 3

**输出：** 2

**解释：**

- 1 是远离元素。`arr2` 中与它最接近的值是 -3，且 `|1 - (-3)| = 4`，大于 `d = 3`。
- 2 是远离元素。`arr2` 中与它最接近的值是 6，且 `|2 - 6| = 4`，大于 `d = 3`。
- 4 不是远离元素，因为 `|4 - 6| = 2`，不超过 `d = 3`。
- 3 不是远离元素，因为 `|3 - 6| = 3`，不超过 `d = 3`。
- 共有两个远离元素，因此距离值为 2。

**示例 3：**

**输入：** arr1 = \[2,1,100,3\], arr2 = \[-5,-2,10,-3,7\], d = 6

**输出：** 1

**解释：**

- 100 是远离元素。`arr2` 中与它最接近的值是 10，且 `|100 - 10| = 90`，大于 `d = 6`。
- 2 不是远离元素，因为 `|2 - (-2)| = 4`，不超过 `d = 6`。
- 1 不是远离元素，因为 `|1 - (-2)| = 3`，不超过 `d = 6`。
- 3 不是远离元素，因为 `|3 - 7| = 4`，不超过 `d = 6`。
- 只有一个远离元素，因此距离值为 1。

**提示：**

- `1 <= arr1.length, arr2.length <= 500`
- `-1000 <= arr1[i], arr2[j] <= 1000`
- `0 <= d <= 100`

## English Statement

You are given two integer arrays `arr1` and `arr2`, and an integer `d`.

An element `arr1[i]` is called **far** when every element `arr2[j]` satisfies `|arr1[i] - arr2[j]| > d`. In other words, no element of `arr2` lies within distance `d` of it.

Return the **distance** value, which is the number of **far** elements in `arr1`.

**Example 1:**

**Input:** arr1 = \[4,5,8\], arr2 = \[10,9,1,8\], d = 2

**Output:** 2

**Explanation:**

- 4 is far. Its nearest value in `arr2` is 1, and `|4 - 1| = 3`, which is greater than `d = 2`.
- 5 is far. Its nearest value in `arr2` is 8, and `|5 - 8| = 3`, which is greater than `d = 2`.
- 8 is not far, because `|8 - 8| = 0` is at most `d = 2`.
- Two elements are far, so the distance value is 2.

**Example 2:**

**Input:** arr1 = \[1,4,2,3\], arr2 = \[-4,-3,6,10,20,30\], d = 3

**Output:** 2

**Explanation:**

- 1 is far. Its nearest value in `arr2` is -3, and `|1 - (-3)| = 4`, which is greater than `d = 3`.
- 2 is far. Its nearest value in `arr2` is 6, and `|2 - 6| = 4`, which is greater than `d = 3`.
- 4 is not far, because `|4 - 6| = 2` is at most `d = 3`.
- 3 is not far, because `|3 - 6| = 3` is at most `d = 3`.
- Two elements are far, so the distance value is 2.

**Example 3:**

**Input:** arr1 = \[2,1,100,3\], arr2 = \[-5,-2,10,-3,7\], d = 6

**Output:** 1

**Explanation:**

- 100 is far. Its nearest value in `arr2` is 10, and `|100 - 10| = 90`, which is greater than `d = 6`.
- 2 is not far, because `|2 - (-2)| = 4` is at most `d = 6`.
- 1 is not far, because `|1 - (-2)| = 3` is at most `d = 6`.
- 3 is not far, because `|3 - 7| = 4` is at most `d = 6`.
- One element is far, so the distance value is 1.

**Constraints:**

- `1 <= arr1.length, arr2.length <= 500`
- `-1000 <= arr1[i], arr2[j] <= 1000`
- `0 <= d <= 100`

## Hints

- Sort 'arr2' and use binary search to get the closest element for each 'arr1\[i\]', it gives a time complexity of O(nlogn).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findTheDistanceValue(vector<int>& arr1, vector<int>& arr2, int d) {
        
    }
};
```
