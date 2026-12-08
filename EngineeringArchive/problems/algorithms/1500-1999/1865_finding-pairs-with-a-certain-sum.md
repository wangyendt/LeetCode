---
id: "1865"
slug: "finding-pairs-with-a-certain-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","array","hash-table"]
ac_rate: 58.534597270861006
likes: 44
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/finding-pairs-with-a-certain-sum/"
leetcode_com_url: "https://leetcode.com/problems/finding-pairs-with-a-certain-sum/"
---

# 1865. 找出和为指定值的下标对 / Finding Pairs With a Certain Sum

## 中文题目

给你两个整数数组 `nums1` 和 `nums2` ，请你实现一个支持下述两类查询的数据结构：

1. **累加** ，将一个正整数加到 `nums2` 中指定下标对应元素上。
2. **计数** ，统计满足 `nums1[i] + nums2[j]` 等于指定值的下标对 `(i, j)` 数目（`0 <= i < nums1.length` 且 `0 <= j < nums2.length`）。

实现 `FindSumPairs` 类：

- `FindSumPairs(int[] nums1, int[] nums2)` 使用整数数组 `nums1` 和 `nums2` 初始化 `FindSumPairs` 对象。
- `void add(int index, int val)` 将 `val` 加到 `nums2[index]` 上，即，执行 `nums2[index] += val` 。
- `int count(int tot)` 返回满足 `nums1[i] + nums2[j] == tot` 的下标对 `(i, j)` 数目。

**示例：**

```
输入：
["FindSumPairs", "count", "add", "count", "count", "add", "add", "count"]
[[[1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]], [7], [3, 2], [8], [4], [0, 1], [1, 1], [7]]
输出：
[null, 8, null, 2, 1, null, null, 11]

解释：
FindSumPairs findSumPairs = new FindSumPairs([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]);
findSumPairs.count(7);  // 返回 8 ; 下标对 (2,2), (3,2), (4,2), (2,4), (3,4), (4,4) 满足 2 + 5 = 7 ，下标对 (5,1), (5,5) 满足 3 + 4 = 7
findSumPairs.add(3, 2); // 此时 nums2 = [1,4,5,4,5,4]
findSumPairs.count(8);  // 返回 2 ；下标对 (5,2), (5,4) 满足 3 + 5 = 8
findSumPairs.count(4);  // 返回 1 ；下标对 (5,0) 满足 3 + 1 = 4
findSumPairs.add(0, 1); // 此时 nums2 = [2,4,5,4,5,4]
findSumPairs.add(1, 1); // 此时 nums2 = [2,5,5,4,5,4]
findSumPairs.count(7);  // 返回 11 ；下标对 (2,1), (2,2), (2,4), (3,1), (3,2), (3,4), (4,1), (4,2), (4,4) 满足 2 + 5 = 7 ，下标对 (5,3), (5,5) 满足 3 + 4 = 7
```

**提示：**

- `1 <= nums1.length <= 1000`
- `1 <= nums2.length <= 105`
- `1 <= nums1[i] <= 109`
- `1 <= nums2[i] <= 105`
- `0 <= index < nums2.length`
- `1 <= val <= 105`
- `1 <= tot <= 109`
- 最多调用 `add` 和 `count` 函数各 `1000` 次

## English Statement

You are given two integer arrays `nums1` and `nums2`. You are tasked to implement a data structure that supports queries of two types:

1. **Add** a positive integer to an element of a given index in the array `nums2`.
2. **Count** the number of pairs `(i, j)` such that `nums1[i] + nums2[j]` equals a given value (`0 <= i < nums1.length` and `0 <= j < nums2.length`).

Implement the `FindSumPairs` class:

- `FindSumPairs(int[] nums1, int[] nums2)` Initializes the `FindSumPairs` object with two integer arrays `nums1` and `nums2`.
- `void add(int index, int val)` Adds `val` to `nums2[index]`, i.e., apply `nums2[index] += val`.
- `int count(int tot)` Returns the number of pairs `(i, j)` such that `nums1[i] + nums2[j] == tot`.

**Example 1:**

```
Input
["FindSumPairs", "count", "add", "count", "count", "add", "add", "count"]
[[[1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]], [7], [3, 2], [8], [4], [0, 1], [1, 1], [7]]
Output
[null, 8, null, 2, 1, null, null, 11]

Explanation
FindSumPairs findSumPairs = new FindSumPairs([1, 1, 2, 2, 2, 3], [1, 4, 5, 2, 5, 4]);
findSumPairs.count(7);  // return 8; pairs (2,2), (3,2), (4,2), (2,4), (3,4), (4,4) make 2 + 5 and pairs (5,1), (5,5) make 3 + 4
findSumPairs.add(3, 2); // now nums2 = [1,4,5,4,5,4]
findSumPairs.count(8);  // return 2; pairs (5,2), (5,4) make 3 + 5
findSumPairs.count(4);  // return 1; pair (5,0) makes 3 + 1
findSumPairs.add(0, 1); // now nums2 = [2,4,5,4,5,4]
findSumPairs.add(1, 1); // now nums2 = [2,5,5,4,5,4]
findSumPairs.count(7);  // return 11; pairs (2,1), (2,2), (2,4), (3,1), (3,2), (3,4), (4,1), (4,2), (4,4) make 2 + 5 and pairs (5,3), (5,5) make 3 + 4
```

**Constraints:**

- `1 <= nums1.length <= 1000`
- `1 <= nums2.length <= 105`
- `1 <= nums1[i] <= 109`
- `1 <= nums2[i] <= 105`
- `0 <= index < nums2.length`
- `1 <= val <= 105`
- `1 <= tot <= 109`
- At most `1000` calls are made to `add` and `count` **each**.

## Hints

- The length of nums1 is small in comparison to that of nums2
- If we iterate over elements of nums1 we just need to find the count of tot - element for all elements in nums1

## Similar Questions

- [差的绝对值为 K 的数对数目](https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/) (Easy)
- [不同的平均值数目](https://leetcode.cn/problems/number-of-distinct-averages/) (Easy)
- [统计公平数对的数目](https://leetcode.cn/problems/count-the-number-of-fair-pairs/) (Medium)

## Python3 Starter Code

```python
class FindSumPairs:

    def __init__(self, nums1: list[int], nums2: list[int]):
        

    def add(self, index: int, val: int) -> None:
        

    def count(self, tot: int) -> int:
        


# Your FindSumPairs object will be instantiated and called as such:
# obj = FindSumPairs(nums1, nums2)
# obj.add(index,val)
# param_2 = obj.count(tot)
```

## C++ Starter Code

```cpp
class FindSumPairs {
public:
    FindSumPairs(vector<int>& nums1, vector<int>& nums2) {
        
    }
    
    void add(int index, int val) {
        
    }
    
    int count(int tot) {
        
    }
};

/**
 * Your FindSumPairs object will be instantiated and called as such:
 * FindSumPairs* obj = new FindSumPairs(nums1, nums2);
 * obj->add(index,val);
 * int param_2 = obj->count(tot);
 */
```
