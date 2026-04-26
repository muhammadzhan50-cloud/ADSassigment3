def longest_consecutive(root):
    def dfs(node, parent_val, length):
        if not node:
            return length

        if node.val == parent_val + 1:
            length += 1
        else:
            length = 1

        return max(length,
                   dfs(node.left, node.val, length),
                   dfs(node.right, node.val, length))

    if not root:
        return 0

    return dfs(root, root.val - 1, 0)