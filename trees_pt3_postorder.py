#postordertraversal
class TreeNode():#root is the start and branches out into nodes
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
root = TreeNode(1)#1 is the start of tree or root
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)
def postordertraversal(root):
    if root is None:
        return
    postordertraversal(root.left)
    postordertraversal(root.right)
    print(root.data)
postordertraversal(root)