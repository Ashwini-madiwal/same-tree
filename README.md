# Same Tree

The LeetCode-compatible implementation is in [solution.py](./solution.py).
`Solution.isSameTree` compares corresponding nodes iteratively, returning
`True` only when both trees have matching structure and values.

- Time: O(n), where n is the number of nodes compared.
- Space: O(n) in the worst case for the pending node pairs.