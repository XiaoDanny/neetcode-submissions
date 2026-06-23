"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""

class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        
        if not root:
            return 
        
        cop = root
        q = collections.deque()
        q.append(cop)

        while q:
            next_lvl = []
            for _ in range(len(q)):
                cur = q.popleft()
                if cur:
                    if len(q) > 0:
                        cur.next = q[0]
                    else:
                        cur.next = None
                    
                    
                    next_lvl.append(cur.left)
                    next_lvl.append(cur.right)
            
            for node in next_lvl:
                q.append(node)



        return root

