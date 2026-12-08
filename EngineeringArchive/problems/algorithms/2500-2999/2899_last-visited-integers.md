---
id: "2899"
slug: "last-visited-integers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 72.29778095919828
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/last-visited-integers/"
leetcode_com_url: "https://leetcode.com/problems/last-visited-integers/"
---

# 2899. 上一个遍历的整数 / Last Visited Integers

## 中文题目

给你一个整数数组 `nums` ，其中 `nums[i]` 要么是一个正整数，要么是 `-1` 。我们需要为每个 `-1` 找到相应的正整数，我们称之为最后访问的整数。

为了达到这个目标，定义两个空数组：`seen` 和 `ans`。

从数组 `nums` 的头部开始遍历。

- 如果遇到正整数，把它添加到 `seen` 的 **头部**。
- 如果遇到 `-1`，则设 `k` 是到目前为止看到的 **连续** `-1` 的数目(包括当前 `-1`)，

  - 如果 `k` 小于等于 `seen` 的长度，把 `seen` 的第 `k` 个元素添加到 `ans`。
  - 如果 `k` 严格大于 `seen` 的长度，把 `-1` 添加到 `ans`。

请你返回数组 `ans`。

**示例 1：**

```
输入：nums = [1,2,-1,-1,-1]
输出：[2,1,-1]
解释： 开始时 seen = [] 且 ans = []。
1.处理 nums[0]：nums 中的第一个元素是 1。我们将其放在 seen 的前面。现在，seen == [1]。
2.处理 nums[1]：下一个元素是 2。我们将其放在 seen 的前面。现在，seen == [2, 1]。
3.处理 nums[2]：下一个元素是 -1。这是 -1 的第一次出现，所以 k == 1。我们找到 seen 中的第一个元素，把 2 添加到 ans。现在，ans == [2]。
4.处理 nums[3]：又一个 -1。这是 -1 的第二次出现，所以 k == 2。seen 中的第二个元素是 1，所以我们把 1 添加到 ans。现在，ans == [2, 1]。
5.处理 nums[4]：又一个 -1。第三次出现，让 k = 3。然而，seen 中只有两个元素（[2, 1]）。因为 k 比 seen 中的元素数量更大，我们把 -1 添加到 ans。最终，ans == [2, 1, -1]。
```

**示例 2：**

```
输入：nums = [1,-1,2,-1,-1]
输出：[1,2,1]
解释： 开始时 seen = [] 且 ans = []。
1.处理 nums[0]：nums 中的第一个元素是 1。我们将其放在 seen 的前面。现在，seen == [1]。
2.处理 nums[1]：下一个元素是 -1。这是 -1 的第一次出现，所以 k == 1。我们找到 seen 中的第一个元素，即 1。把 1 添加到 ans。现在，ans == [1]。
3.处理 nums[2]：下一个元素是 2。我们将其放在 seen 的前面。现在，seen == [2, 1]。
4.处理 nums[3]：下一个元素是 -1。这个 -1 与 第一个 -1 不连续，因为中间有个 2。因此，k 重置为 1。seen 中的第一个元素是 2，所以我们把 2 添加到 ans。现在，ans == [1, 2]。
5.处理 nums[4]：又一个 -1。它与前一个 -1 相邻，所以 k == 2。seen 中的第 2 个元素是 1。把 1 添加到 ans。最终，ans == [1, 2, 1]。
```

**提示：**

- `1 <= nums.length <= 100`
- `nums[i] == -1` 或 `1 <= nums[i] <= 100`

## English Statement

Given an integer array `nums` where `nums[i]` is either a positive integer or `-1`. We need to find for each `-1` the respective positive integer, which we call the last visited integer.

To achieve this goal, let's define two empty arrays: `seen` and `ans`.

Start iterating from the beginning of the array `nums`.

- If a positive integer is encountered, prepend it to the **front** of `seen`.
- If `-1` is encountered, let `k` be the number of **consecutive** `-1`s seen so far (including the current `-1`),

  - If `k` is less than or equal to the length of `seen`, append the `k`-th element of `seen` to `ans`.
  - If `k` is strictly greater than the length of `seen`, append `-1` to `ans`.

Return the array `ans`.

**Example 1:**

**Input:** nums = \[1,2,-1,-1,-1\]

**Output:** \[2,1,-1\]

**Explanation:**

Start with `seen = []` and `ans = []`.

1. Process `nums[0]`: The first element in nums is `1`. We prepend it to the front of `seen`. Now, `seen == [1]`.
2. Process `nums[1]`: The next element is `2`. We prepend it to the front of `seen`. Now, `seen == [2, 1]`.
3. Process `nums[2]`: The next element is `-1`. This is the first occurrence of `-1`, so `k == 1`. We look for the first element in seen. We append `2` to `ans`. Now, `ans == [2]`.
4. Process `nums[3]`: Another `-1`. This is the second consecutive `-1`, so `k == 2`. The second element in `seen` is `1`, so we append `1` to `ans`. Now, `ans == [2, 1]`.
5. Process `nums[4]`: Another `-1`, the third in a row, making `k = 3`. However, `seen` only has two elements (`[2, 1]`). Since `k` is greater than the number of elements in `seen`, we append `-1` to `ans`. Finally, `ans == [2, 1, -1]`.

**Example 2:**

**Input:** nums = \[1,-1,2,-1,-1\]

**Output:** \[1,2,1\]

**Explanation:**

Start with `seen = []` and `ans = []`.

1. Process `nums[0]`: The first element in nums is `1`. We prepend it to the front of `seen`. Now, `seen == [1]`.
2. Process `nums[1]`: The next element is `-1`. This is the first occurrence of `-1`, so `k == 1`. We look for the first element in `seen`, which is `1`. Append `1` to `ans`. Now, `ans == [1]`.
3. Process `nums[2]`: The next element is `2`. Prepend this to the front of `seen`. Now, `seen == [2, 1]`.
4. Process `nums[3]`: The next element is `-1`. This `-1` is not consecutive to the first `-1` since `2` was in between. Thus, `k` resets to `1`. The first element in `seen` is `2`, so append `2` to `ans`. Now, `ans == [1, 2]`.
5. Process `nums[4]`: Another `-1`. This is consecutive to the previous `-1`, so `k == 2`. The second element in `seen` is `1`, append `1` to `ans`. Finally, `ans == [1, 2, 1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `nums[i] == -1` or `1 <= nums[i] <= 100`

## Hints

- It is sufficient to implement what the description is stating.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lastVisitedIntegers(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> lastVisitedIntegers(vector<int>& nums) {
        
    }
};
```
