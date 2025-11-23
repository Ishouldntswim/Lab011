from mindmap_leaf import MindMapLeaf

class MindMapComposite:
    # Step 1: __init__
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape
        self.children = []

    # Step 2: add and remove
    def add(self, child):
        self.children.append(child)

    def remove(self, child):
        self.children.remove(child)

    # Step 3: __str__
    def __str__(self):
        shape_representation = self.get_shape_representation()
        return shape_representation.format(self.name)

    # Step 4: display
    def display(self, indent=0):
        print(" " * indent + str(self))
        for child in self.children:
            child.display(indent + 2)

    # Step 5: get_shape_representation
    def get_shape_representation(self):
        shapes = {
            "circle": "(({}))",
            "oval": "({})",
            "square": "[{}]",
            "cloud": "){}(",
            "hexagon": "{{{{{}}}}}",
            "bang": ")){}((",
            "plain": "{}"
        }
        return shapes.get(self.shape, "{}")