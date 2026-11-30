# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
U:  I: two roots and one of the roots is a subroot
    O: return true is the subroot tree is identical to a subtree in the main root
    C: 
    E: if subroot is null, return True
        if root is null and subroot is null return True
        if root is null and subroot !is null return False
P:  check the edge cases
    find where the subroot is in the root tree
    once found check the values of the subtree and subroot tree (using dfs)
    base case is when both have been extinguished (so null)

I
'''


class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False
        if self.sameTree(root, subRoot):
            return True

        return (self.isSubtree(root.left, subRoot) or 
            self.isSubtree(root.right, subRoot))

    def sameTree(self, root, subRoot):
        if not root and not subRoot:
            return True
        if root and subRoot and root.val == subRoot.val:
            return (self.sameTree(root.left, subRoot.left) and 
                    self.sameTree(root.right, subRoot.right))

        return False

            
        