---
id: "面试题 03.03"
slug: "stack-of-plates-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["stack","design","linked-list"]
ac_rate: 39.421604869123634
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/stack-of-plates-lcci/"
leetcode_com_url: "https://leetcode.com/problems/stack-of-plates-lcci/"
---

# 面试题 03.03. 堆盘子 / Stack of Plates LCCI

## 中文题目

堆盘子。设想有一堆盘子，堆太高可能会倒下来。因此，在现实生活中，盘子堆到一定高度时，我们就会另外堆一堆盘子。请实现数据结构`SetOfStacks`，模拟这种行为。`SetOfStacks`应该由多个栈组成，并且在前一个栈填满时新建一个栈。此外，`SetOfStacks.push()`和`SetOfStacks.pop()`应该与普通栈的操作方法相同（也就是说，pop()返回的值，应该跟只有一个栈时的情况一样）。 进阶：实现一个`popAt(int index)`方法，根据指定的子栈，执行pop操作。

当某个栈为空时，应当删除该栈。当栈中没有元素或不存在该栈时，`pop`，`popAt` 应返回 -1.

**示例 1：**

```
 输入：
["StackOfPlates", "push", "push", "popAt", "pop", "pop"]
[[1], [1], [2], [1], [], []]
 输出：
[null, null, null, 2, 1, -1]
```

**示例 2：**

```
 输入：
["StackOfPlates", "push", "push", "push", "popAt", "popAt", "popAt"]
[[2], [1], [2], [3], [0], [0], [0]]
 输出：
[null, null, null, null, 2, 1, 3]
```

## English Statement

Imagine a (literal) stack of plates. If the stack gets too high, it might topple. Therefore, in real life, we would likely start a new stack when the previous stack exceeds some threshold. Implement a data structure `SetOfStacks` that mimics this. `SetOfStacks` should be composed of several stacks and should create a new stack once the previous one exceeds capacity. `SetOfStacks.push()` and `SetOfStacks.pop()` should behave identically to a single stack (that is, `pop()` should return the same values as it would if there were just a single stack). Follow Up: Implement a function `popAt(int index)` which performs a pop operation on a specific sub-stack.

You should delete the sub-stack when it becomes empty. `pop`, `popAt` should return -1 when there's no element to pop.

**Example1:**

```
 Input: 
["StackOfPlates", "push", "push", "popAt", "pop", "pop"]
[[1], [1], [2], [1], [], []]
 Output: 
[null, null, null, 2, 1, -1]
 Explanation: 
```

**Example2:**

```
 Input: 
["StackOfPlates", "push", "push", "push", "popAt", "popAt", "popAt"]
[[2], [1], [2], [3], [0], [0], [0]]
 Output: 
[null, null, null, null, 2, 1, 3]
```

## Hints

- 你需要追踪每个子栈的大小。当一个栈已满时，你可能需要创建一个新栈。
- 在一个特定的子栈中弹出一个元素意味着一些栈没有满。这是个问题吗？没有正确的答案，但你应该考虑如何处理这个问题。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class StackOfPlates:

    def __init__(self, cap: int):
        

    def push(self, val: int) -> None:
        

    def pop(self) -> int:
        

    def popAt(self, index: int) -> int:
        


# Your StackOfPlates object will be instantiated and called as such:
# obj = StackOfPlates(cap)
# obj.push(val)
# param_2 = obj.pop()
# param_3 = obj.popAt(index)
```

## C++ Starter Code

```cpp
class StackOfPlates {
public:
    StackOfPlates(int cap) {
        
    }
    
    void push(int val) {
        
    }
    
    int pop() {
        
    }
    
    int popAt(int index) {
        
    }
};

/**
 * Your StackOfPlates object will be instantiated and called as such:
 * StackOfPlates* obj = new StackOfPlates(cap);
 * obj->push(val);
 * int param_2 = obj->pop();
 * int param_3 = obj->popAt(index);
 */
```
