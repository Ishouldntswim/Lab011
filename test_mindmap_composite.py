from mindmap_leaf import MindMapLeaf
from mindmap_composite import MindMapComposite

# Step 6: Create MindMapComposite and MindMapLeaf objects to test
root = MindMapComposite("Value of Studying IT", "circle")
benefit1 = MindMapLeaf("Career Growth", "square")
benefit2 = MindMapLeaf("Problem Solving Skills", "cloud")

root.add(benefit1)
root.add(benefit2)

print(str(root))   # Should show ((Value of Studying IT))
root.display()     # Should show children under root

print("MindMapComposite tests completed!")