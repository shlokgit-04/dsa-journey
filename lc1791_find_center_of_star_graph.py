class Solution:
    findCenter = lambda self, edges: edges[0][0] if edges[0][0] in edges[1] else edges[0][1]
