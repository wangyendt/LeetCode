---
id: "1441"
slug: "build-an-array-with-stack-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","simulation"]
ac_rate: 72.44236213493004
likes: 164
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/build-an-array-with-stack-operations/"
leetcode_com_url: "https://leetcode.com/problems/build-an-array-with-stack-operations/"
---

# 1441. 用栈操作构建数组 / Build an Array With Stack Operations

## 中文题目

给你一个数组 `target` 和一个整数 `n`。

给你一个空栈和两种操作：

- `"Push"`：将一个整数加到栈顶。
- `"Pop"`：从栈顶删除一个整数。

同时给定一个范围 `[1, n]` 中的整数流。

使用两个栈操作使栈中的数字（从底部到顶部）等于 `target`。你应该遵循以下规则：

- 如果整数流不为空，从流中选取下一个整数并将其推送到栈顶。
- 如果栈不为空，弹出栈顶的整数。
- 如果，在任何时刻，栈中的元素（从底部到顶部）等于 `target`，则不要从流中读取新的整数，也不要对栈进行更多操作。

请返回遵循上述规则构建 `target` 所用的操作序列。如果存在多个合法答案，返回 **任一** 即可。

**示例 1：**

```
输入：target = [1,3], n = 3
输出：["Push","Push","Pop","Push"]
解释：一开始栈为空。最后一个元素是栈顶。
从流中读取 1 并推入数组。s = [1]。
从流中读取 2 并推入数组。s = [1,2]。
从栈顶删除整数。s = [1]。
从流中读取 3 并推入数组。s = [1,3]。
```

**示例 2：**

```
输入：target = [1,2,3], n = 3
输出：["Push","Push","Push"]
解释：一开始栈为空。最后一个元素是栈顶。
从流中读取 1 并推入数组。s = [1]。
从流中读取 2 并推入数组。s = [1,2]。
从流中读取 3 并推入数组。s = [1,2,3]。
```

**示例 3：**

```
输入：target = [1,2], n = 4
输出：["Push","Push"]
解释：一开始栈为空。最后一个元素是栈顶。
从流中读取 1 并推入数组。s = [1]。
从流中读取 2 并推入数组。s = [1,2]。
由于栈（从底部到顶部）等于 target，我们停止栈操作。
从流中读取整数 3 的答案不被接受。
```

**提示：**

- `1 <= target.length <= 100`
- `1 <= n <= 100`
- `1 <= target[i] <= n`
- `target` 严格递增

## English Statement

You are given an integer array `target` and an integer `n`.

You have an empty stack with the two following operations:

- **`"Push"`**: pushes an integer to the top of the stack.
- **`"Pop"`**: removes the integer on the top of the stack.

You also have a stream of the integers in the range `[1, n]`.

Use the two stack operations to make the numbers in the stack (from the bottom to the top) equal to `target`. You should follow the following rules:

- If the stream of the integers is not empty, pick the next integer from the stream and push it to the top of the stack.
- If the stack is not empty, pop the integer at the top of the stack.
- If, at any moment, the elements in the stack (from the bottom to the top) are equal to `target`, do not read new integers from the stream and do not do more operations on the stack.

Return *the stack operations needed to build* `target` following the mentioned rules. If there are multiple valid answers, return **any of them**.

**Example 1:**

```
Input: target = [1,3], n = 3
Output: ["Push","Push","Pop","Push"]
Explanation: Initially the stack s is empty. The last element is the top of the stack.
Read 1 from the stream and push it to the stack. s = [1].
Read 2 from the stream and push it to the stack. s = [1,2].
Pop the integer on the top of the stack. s = [1].
Read 3 from the stream and push it to the stack. s = [1,3].
```

**Example 2:**

```
Input: target = [1,2,3], n = 3
Output: ["Push","Push","Push"]
Explanation: Initially the stack s is empty. The last element is the top of the stack.
Read 1 from the stream and push it to the stack. s = [1].
Read 2 from the stream and push it to the stack. s = [1,2].
Read 3 from the stream and push it to the stack. s = [1,2,3].
```

**Example 3:**

```
Input: target = [1,2], n = 4
Output: ["Push","Push"]
Explanation: Initially the stack s is empty. The last element is the top of the stack.
Read 1 from the stream and push it to the stack. s = [1].
Read 2 from the stream and push it to the stack. s = [1,2].
Since the stack (from the bottom to the top) is equal to target, we stop the stack operations.
The answers that read integer 3 from the stream are not accepted.
```

**Constraints:**

- `1 <= target.length <= 100`
- `1 <= n <= 100`
- `1 <= target[i] <= n`
- `target` is strictly increasing.

## Hints

- Use “Push” for numbers to be kept in target array and \[“Push”, “Pop”\] for numbers to be discarded.

## Similar Questions

- [收集元素的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-collect-elements/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> buildArray(vector<int>& target, int n) {
        
    }
};
```
