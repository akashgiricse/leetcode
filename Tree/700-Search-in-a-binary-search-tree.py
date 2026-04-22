"""
You are given the root of a binary search tree (BST) and an integer val.

Find the node in the BST that the node's value equals val and return the subtree rooted with that node. If such a node does not exist, return null.
"""

from typing import Optional

class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right : Optional["TreeNode"] = None):

        self.val = val
        self.left = left
        self.right = right

class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        """
        Search for a value in Binary Search Tree and return the subtree rooted at that value

        Args:
            root (Optional[TreeNode]): Root of the BST
            val (int): Value to search for

        Returns:
            Optional[TreeNode]: The node containing val, or None if not found
        """

        current = root

        while current:

            if current.val == val:
                return current
            
            elif val < current.val:
                current = current.left
            
            elif val > current.val:

                current = current.right

        return None

    

