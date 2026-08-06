"""Graph utility functions"""
import networkx as nx
import numpy as np


class GraphUtils:
    """Utilities for graph analysis and feature extraction"""

    @staticmethod
    def calculate_centrality_features(graph, node):
        """Calculate centrality measures for a node"""
        try:
            degree_centrality = nx.degree_centrality(graph).get(node, 0)
            betweenness = nx.betweenness_centrality(graph).get(node, 0)
            closeness = nx.closeness_centrality(graph).get(node, 0)
        except:
            degree_centrality = betweenness = closeness = 0

        return {
            "degree_centrality": degree_centrality,
            "betweenness_centrality": betweenness,
            "closeness_centrality": closeness,
        }

    @staticmethod
    def find_triangles(graph, node):
        """Find triangles (3-cycles) involving a node"""
        triangles = set()
        for neighbor1 in graph.neighbors(node):
            for neighbor2 in graph.neighbors(neighbor1):
                if neighbor2 != node and graph.has_edge(neighbor2, node):
                    triangles.add((node, neighbor1, neighbor2))
        return list(triangles)

    @staticmethod
    def detect_communities(graph):
        """Detect communities using Louvain algorithm"""
        try:
            from networkx.algorithms import community

            communities = community.greedy_modularity_communities(graph.to_undirected())
            return [list(c) for c in communities]
        except:
            return []

    @staticmethod
    def shortest_path_distance(graph, node1, node2):
        """Calculate shortest path distance between nodes"""
        try:
            return nx.shortest_path_length(graph, node1, node2)
        except nx.NetworkXNoPath:
            return float("inf")

    @staticmethod
    def get_suspicious_motifs(graph, claimant_node, min_size=3):
        """Find suspicious subgraphs (fraud rings)"""
        # Get neighbors
        neighbors = list(graph.neighbors(claimant_node))

        # Find fully connected subgraphs (cliques)
        from itertools import combinations

        suspicious_subgraphs = []
        for r in range(min_size, len(neighbors) + 1):
            for subset in combinations(neighbors, r - 1):
                subset_with_node = (claimant_node,) + subset
                subgraph = graph.subgraph(subset_with_node)

                # Check if highly connected
                density = nx.density(subgraph)
                if density > 0.5:  # High density indicates fraud ring
                    suspicious_subgraphs.append(
                        {
                            "nodes": list(subset_with_node),
                            "density": density,
                            "size": len(subset_with_node),
                        }
                    )

        return sorted(suspicious_subgraphs, key=lambda x: x["density"], reverse=True)

    @staticmethod
    def extract_graph_features(graph, node):
        """Extract comprehensive graph features for a node"""
        features = {
            "num_neighbors": graph.degree(node),
            "num_incoming": graph.in_degree(node),
            "num_outgoing": graph.out_degree(node),
        }

        # Centrality measures
        centrality = GraphUtils.calculate_centrality_features(graph, node)
        features.update(centrality)

        # Triangle count
        features["triangle_count"] = len(GraphUtils.find_triangles(graph, node))

        # Neighbor diversity
        neighbor_types = set()
        for neighbor in graph.neighbors(node):
            if "type" in graph.nodes[neighbor]:
                neighbor_types.add(graph.nodes[neighbor]["type"])
        features["neighbor_type_diversity"] = len(neighbor_types)

        return features
