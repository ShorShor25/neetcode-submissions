# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
U: 
Input is the root of the tree, the output are the nodes that are see on the right side

P: 
Need to traverse the trees and see the node that is furthest on the right of each level.
create queue
create res array (holds the nodes for output)
bfs algorithm
for each level, 
append the node to the queue, 
once all the nodes are appended
find the last one that was appended and add to res

return res

I
'''

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = collections.deque([root])
        res = []

        while q:
            rightSide = None
            qlen = len(q)

            for i in range(qlen):
                node = q.popleft()
                if node:
                    rightSide = node
                    q.append(node.left)
                    q.append(node.right)

            if rightSide:
                res.append(rightSide.val)

        return res

                







