"""Graph-based explainability for fraud ring detection"""
import json


class GraphExplainer:
    """Explain fraud predictions using graph structure"""

    def __init__(self, graph_builder):
        self.graph_builder = graph_builder

    def explain_fraud_ring(self, claimant_node):
        """Explain why a claimant is part of a fraud ring"""
        # Find connected fraudsters
        fraud_ring = self.graph_builder.find_fraud_rings(claimant_node)

        explanation = {
            "claimant": claimant_node,
            "ring_members": fraud_ring,
            "ring_size": len(fraud_ring),
            "relationships": self._get_relationships(claimant_node, fraud_ring),
            "risk_factors": self._identify_risk_factors(claimant_node, fraud_ring),
            "text_summary": self._generate_text_summary(claimant_node, fraud_ring),
        }

        return explanation

    def _get_relationships(self, claimant_node, ring_members):
        """Get relationships between claimant and ring members"""
        relationships = []
        graph = self.graph_builder.graph

        for member in ring_members:
            if member == claimant_node:
                continue

            paths = []
            try:
                # Find paths
                for length in range(1, 4):
                    try:
                        path = self._find_path_of_length(graph, claimant_node, member, length)
                        if path:
                            paths.append(path)
                            break
                    except:
                        pass
            except:
                pass

            relationships.append({
                "member": member,
                "connection_paths": paths,
                "is_direct": graph.has_edge(claimant_node, member),
            })

        return relationships

    @staticmethod
    def _find_path_of_length(graph, source, target, length):
        """Find path of specific length between nodes"""
        try:
            import networkx as nx

            # Convert directed MultiGraph to undirected simple Graph to find simple paths
            undirected_graph = graph.to_undirected()
            all_paths = nx.all_simple_paths(undirected_graph, source, target, cutoff=length)
            return next(all_paths)
        except:
            return None

    def _identify_risk_factors(self, claimant_node, ring_members):
        """Identify risk factors suggesting fraud"""
        risk_factors = []
        graph = self.graph_builder.graph

        # Check shared providers
        neighbors = self.graph_builder.get_entity_neighbors(claimant_node)
        common_providers = self.graph_builder.find_common_providers([claimant_node] + ring_members)

        if common_providers:
            risk_factors.append({
                "factor": "shared_providers",
                "severity": "high",
                "description": f"Shares {len(common_providers)} service providers with ring members",
                "shared_entities": list(common_providers.keys()),
            })

        # Check degree centrality
        degree = graph.degree(claimant_node)
        avg_degree = sum(dict(graph.degree()).values()) / graph.number_of_nodes()
        if degree > avg_degree * 2:
            risk_factors.append({
                "factor": "high_connectivity",
                "severity": "medium",
                "description": f"Has {degree} connections (vs avg {avg_degree:.1f})",
            })

        # Ring size
        if len(ring_members) > 3:
            risk_factors.append({
                "factor": "large_ring",
                "severity": "high",
                "description": f"Part of fraud ring with {len(ring_members)} members",
            })

        return risk_factors

    def _generate_text_summary(self, claimant_node, ring_members):
        """Generate human-readable summary"""
        summary = f"Claimant {claimant_node} is connected to a fraud ring:\n\n"
        summary += f"Ring Size: {len(ring_members)} members\n"
        summary += f"Members: {', '.join(ring_members[:3])}"

        if len(ring_members) > 3:
            summary += f" (+ {len(ring_members) - 3} more)"

        summary += "\n\n"
        summary += "Risk Indicators:\n"

        # Get risk factors
        risk_factors = self._identify_risk_factors(claimant_node, ring_members)
        for factor in risk_factors:
            summary += f"- {factor['description']} ({factor['severity'].upper()})\n"

        return summary

    def visualize_fraud_ring(self, claimant_node):
        """Generate visualization data for fraud ring"""
        fraud_ring = self.graph_builder.find_fraud_rings(claimant_node)
        relationships = self._get_relationships(claimant_node, fraud_ring)

        # Create nodes for visualization
        nodes = []
        for member in fraud_ring:
            node_type = "claimant" if "claimant" in member else "entity"
            nodes.append({
                "id": member,
                "label": member.replace("_", " ").title(),
                "type": node_type,
                "size": 30 if member == claimant_node else 20,
            })

        # Create edges
        edges = []
        for rel in relationships:
            for path in rel["connection_paths"]:
                for i in range(len(path) - 1):
                    edges.append({
                        "source": path[i],
                        "target": path[i + 1],
                        "relation": "connected",
                    })

        return {"nodes": nodes, "edges": edges, "ring_size": len(fraud_ring)}
