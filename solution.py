from __future__ import annotations

from typing import Optional


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pending = [(p, q)]

        while pending:
            left, right = pending.pop()

            if left is None or right is None:
                if left is not right:
                    return False
                continue

            if left.val != right.val:
                return False

            pending.append((left.left, right.left))
            pending.append((left.right, right.right))

        return True
