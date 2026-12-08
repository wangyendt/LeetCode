---
id: "1157"
slug: "online-majority-element-in-subarray"
difficulty: "Hard"
category: "Algorithms"
tags: ["design","binary-indexed-tree","segment-tree","array","binary-search","boyer-moore-majority-vote-algorithm","sqrt-decomposition"]
ac_rate: 47.35268149582752
likes: 182
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/online-majority-element-in-subarray/"
leetcode_com_url: "https://leetcode.com/problems/online-majority-element-in-subarray/"
---

# 1157. 子数组中占绝大多数的元素 / Online Majority Element In Subarray

## 中文题目

设计一个数据结构，有效地找到给定子数组的 **多数元素** 。

子数组的 **多数元素** 是在子数组中出现 `threshold` 次数或次数以上的元素。

实现 `MajorityChecker` 类:

- `MajorityChecker(int[] arr)` 会用给定的数组 `arr` 对 `MajorityChecker` 初始化。
- `int query(int left, int right, int threshold)` 返回子数组中的元素 `arr[left...right]` 至少出现 `threshold` 次数，如果不存在这样的元素则返回 `-1`。

**示例 1：**

```
输入:
["MajorityChecker", "query", "query", "query"]
[[[1, 1, 2, 2, 1, 1]], [0, 5, 4], [0, 3, 3], [2, 3, 2]]
输出：
[null, 1, -1, 2]

解释：
MajorityChecker majorityChecker = new MajorityChecker([1,1,2,2,1,1]);
majorityChecker.query(0,5,4); // 返回 1
majorityChecker.query(0,3,3); // 返回 -1
majorityChecker.query(2,3,2); // 返回 2
```

**提示：**

- `1 <= arr.length <= 2 * 104`
- `1 <= arr[i] <= 2 * 104`
- `0 <= left <= right < arr.length`
- `threshold <= right - left + 1`
- `2 * threshold > right - left + 1`
- 调用 `query` 的次数最多为 `104`

## English Statement

Design a data structure that efficiently finds the **majority element** of a given subarray.

The **majority element** of a subarray is an element that occurs `threshold` times or more in the subarray.

Implementing the `MajorityChecker` class:

- `MajorityChecker(int[] arr)` Initializes the instance of the class with the given array `arr`.
- `int query(int left, int right, int threshold)` returns the element in the subarray `arr[left...right]` that occurs at least `threshold` times, or `-1` if no such element exists.

**Example 1:**

```
Input
["MajorityChecker", "query", "query", "query"]
[[[1, 1, 2, 2, 1, 1]], [0, 5, 4], [0, 3, 3], [2, 3, 2]]
Output
[null, 1, -1, 2]

Explanation
MajorityChecker majorityChecker = new MajorityChecker([1, 1, 2, 2, 1, 1]);
majorityChecker.query(0, 5, 4); // return 1
majorityChecker.query(0, 3, 3); // return -1
majorityChecker.query(2, 3, 2); // return 2
```

**Constraints:**

- `1 <= arr.length <= 2 * 104`
- `1 <= arr[i] <= 2 * 104`
- `0 <= left <= right < arr.length`
- `threshold <= right - left + 1`
- `2 * threshold > right - left + 1`
- At most `104` calls will be made to `query`.

## Hints

- What's special about a majority element ?
- A majority element appears more than half the length of the array number of times.
- If we tried a random index of the array, what's the probability that this index has a majority element ?
- It's more than 50% if that array has a majority element.
- Try a random index for a proper number of times so that the probability of not finding the answer tends to zero.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class MajorityChecker:

    def __init__(self, arr: list[int]):
        

    def query(self, left: int, right: int, threshold: int) -> int:
        


# Your MajorityChecker object will be instantiated and called as such:
# obj = MajorityChecker(arr)
# param_1 = obj.query(left,right,threshold)
```

## C++ Starter Code

```cpp
class MajorityChecker {
public:
    MajorityChecker(vector<int>& arr) {
        
    }
    
    int query(int left, int right, int threshold) {
        
    }
};

/**
 * Your MajorityChecker object will be instantiated and called as such:
 * MajorityChecker* obj = new MajorityChecker(arr);
 * int param_1 = obj->query(left,right,threshold);
 */
```
