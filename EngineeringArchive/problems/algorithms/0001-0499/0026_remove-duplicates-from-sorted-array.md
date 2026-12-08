---
id: "26"
slug: "remove-duplicates-from-sorted-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 58.75295552481289
likes: 4039
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-duplicates-from-sorted-array/"
leetcode_com_url: "https://leetcode.com/problems/remove-duplicates-from-sorted-array/"
---

# 26. 删除有序数组中的重复项 / Remove Duplicates from Sorted Array

## 中文题目

给定一个按 **非递减顺序** 排列的整数数组 `nums`。设 `k` 为 `nums` 中不同元素的数量。

你的任务是：

- [**原地**](http://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95) 修改 `nums`，使其前 `k` 个元素按照排序顺序包含每个不同的值，且每个值恰好出现一次。
- 返回 `k`。

只会检查 `nums` 的前 `k` 个元素。剩余元素可以是任意值，并且你不需要改变数组的长度。

**自定义判题：**

判题程序将使用以下代码测试你的解答：

```
int[] nums = [...]; // 输入数组
int[] expectedNums = [...]; // 长度正确的预期答案

int k = removeDuplicates(nums); // 调用你的实现

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

如果所有断言都通过，那么你的解答将被 **接受**。

**示例 1：**

```
输入：nums = [1,1,2]
输出：2, nums = [1,2,_]
解释：你的函数应该返回 k = 2，并且 nums 的前两个元素分别为 1 和 2。
返回的 k 之后的元素是什么并不重要（因此用下划线表示）。
```

**示例 2：**

```
输入：nums = [0,0,1,1,1,2,2,3,3,4]
输出：5, nums = [0,1,2,3,4,_,_,_,_,_]
解释：你的函数应该返回 k = 5，并且 nums 的前五个元素分别为 0、1、2、3 和 4。
返回的 k 之后的元素是什么并不重要（因此用下划线表示）。
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `-100 <= nums[i] <= 100`
- `nums` 已按 **非递减** 顺序排列。

## English Statement

You are given an integer array `nums` sorted in **non-decreasing order**. Let `k` be the number of distinct elements in `nums`.

Your task is to:

- Modify `nums` [**in-place**](https://en.wikipedia.org/wiki/In-place_algorithm) so that its first `k` elements contain each distinct value exactly once, in sorted order.
- Return `k`.

Only the first `k` elements of `nums` are checked. The remaining elements can have any value, and you do not need to change the length of the array.

**Custom Judge:**

The judge will test your solution with the following code:

```
int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

**Example 1:**

```
Input: nums = [1,1,2]
Output: 2, nums = [1,2,_]
Explanation: Your function should return k = 2, with the first two elements of nums being 1 and 2 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```
Input: nums = [0,0,1,1,1,2,2,3,3,4]
Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 0, 1, 2, 3, and 4 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `-100 <= nums[i] <= 100`
- `nums` is sorted in **non-decreasing** order.

## Hints

- In this problem, the key point to focus on is the input array being sorted. As far as duplicate elements are concerned, what is their positioning in the array when the given array is sorted? Look at the image below for the answer. If we know the position of one of the elements, do we also know the positioning of all the duplicate elements?   
   ![](https://assets.leetcode.com/uploads/2019/10/20/hint_rem_dup.png)
- We need to modify the array in-place and the size of the final array would potentially be smaller than the size of the input array. So, we ought to use a two-pointer approach here. One, that would keep track of the current element in the original array and another one for just the unique elements.
- Essentially, once an element is encountered, you simply need to **bypass** its duplicates and move on to the next unique element.

## Similar Questions

- [移除元素](https://leetcode.cn/problems/remove-element/) (Easy)
- [删除有序数组中的重复项 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii/) (Medium)
- [对数组执行操作](https://leetcode.cn/problems/apply-operations-to-an-array/) (Easy)
- [等值距离和](https://leetcode.cn/problems/sum-of-distances/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        
    }
};
```
