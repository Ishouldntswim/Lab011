from mindmap_leaf import MindMapLeaf

# Step 5: Create a MindMapLeaf object and test the __str__ and display methods.
leaf = MindMapLeaf("Better career opportunities", "circle")
print(str(leaf))  # Should display ((Better career opportunities))
leaf.display(4)   # Should display with 4 spaces

print("MindMapLeaf tests completed!")