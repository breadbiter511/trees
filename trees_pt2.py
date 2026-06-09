class TreeNode():#root is the start and branches out into nodes
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
root = TreeNode("stefan-CEO")#1 is the start of tree or root
root.left = TreeNode("sean-VicePresident")
root.right = TreeNode("clara-VicePresident")
root.left.left = TreeNode("paul-Manager")
root.left.right = TreeNode("tom-Manager")
root.right.left = TreeNode("ella-Manager")
root.right.right = TreeNode("chris-Manager")
def preorder_traversal(root):
    if root is None:
        return
    print(root.data)
    preorder_traversal(root.left)
    preorder_traversal(root.right)
preorder_traversal(root)