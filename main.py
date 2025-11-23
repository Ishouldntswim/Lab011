#!/usr/bin/env python3
from mindmap_leaf import MindMapLeaf
from mindmap_composite import MindMapComposite

def main():
    root = MindMapComposite("Value of Studying IT", "circle")

    benefits = MindMapComposite("Benefits", "cloud")
    benefits.add(MindMapLeaf("Better career opportunities", "plain"))
    benefits.add(MindMapLeaf("Challenged often", "plain"))
    benefits.add(MindMapLeaf("High earning potential", "plain"))
    benefits.add(MindMapLeaf("Personal satisfaction", "plain"))
    root.add(benefits)

    topics = MindMapComposite("Key Topics", "square")
    topics.add(MindMapLeaf("Networking", "plain"))
    topics.add(MindMapLeaf("Cybersecurity", "plain"))
    topics.add(MindMapLeaf("Sys Admin", "plain"))
    topics.add(MindMapLeaf("Programming", "plain"))
    root.add(topics)

    challenges = MindMapComposite("Challenges", "hexagon")
    challenges.add(MindMapLeaf("Time management", "plain"))
    challenges.add(MindMapLeaf("Balancing work and school", "plain"))
    challenges.add(MindMapLeaf("Keeping up with new technology", "plain"))
    root.add(challenges)

    motivation = MindMapComposite("Motivations", "bang")
    motivation.add(MindMapLeaf("Future growth", "plain"))
    motivation.add(MindMapLeaf("Interest in IT", "plain"))
    motivation.add(MindMapLeaf("Money? I like money", "plain"))
    root.add(motivation)

    resources = MindMapComposite("Resources", "oval")
    resources.add(MindMapLeaf("Professors & bosses", "plain"))
    resources.add(MindMapLeaf("labs", "plain"))
    resources.add(MindMapLeaf("Youtube/Khan Academy", "plain"))
    resources.add(MindMapLeaf("Home lab", "plain"))
    root.add(resources)

    root.display()


if __name__ == "__main__":
    main()