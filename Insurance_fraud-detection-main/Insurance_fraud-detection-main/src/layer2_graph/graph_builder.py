"""Build knowledge graph from claims data"""
import networkx as nx
import pandas as pd
from collections import defaultdict


class GraphBuilder:
    """Build and analyze knowledge graph of insurance entities and relationships"""

    def __init__(self):
        self.graph = nx.MultiDiGraph()
        self.node_types = {}  # Track node types
        self.relationship_counts = defaultdict(int)

    def build_graph(self, df):
        """Build knowledge graph from resolved claims dataframe"""
        self.graph.clear()

        for _, claim in df.iterrows():
            # Add nodes
            claimant_node = f"claimant_{claim['claimant_id']}"
            doctor_node = f"doctor_{claim['doctor_id']}"
            provider_node = f"provider_{claim['provider_id']}"
            adjuster_node = f"adjuster_{claim['adjuster_id']}"
            address_node = f"address_{claim['address_id']}"

            self.graph.add_node(claimant_node, type="claimant", name=claim["claimant_name"])
            self.graph.add_node(doctor_node, type="doctor", name=claim["doctor_name"])
            self.graph.add_node(provider_node, type="provider", name=claim["service_provider"])
            self.graph.add_node(adjuster_node, type="adjuster", name=claim["adjuster_id"])
            self.graph.add_node(address_node, type="address", name=claim["provider_address"])

            # Add edges
            self.graph.add_edge(
                claimant_node,
                doctor_node,
                relation="visited_doctor",
                claim_id=claim["claim_id"],
                is_fraud=claim["is_fraud"],
            )
            self.graph.add_edge(
                claimant_node,
                provider_node,
                relation="used_provider",
                claim_id=claim["claim_id"],
                is_fraud=claim["is_fraud"],
            )
            self.graph.add_edge(
                claimant_node,
                adjuster_node,
                relation="assigned_to",
                claim_id=claim["claim_id"],
                is_fraud=claim["is_fraud"],
            )
            self.graph.add_edge(
                provider_node,
                address_node,
                relation="located_at",
                claim_id=claim["claim_id"],
            )
            self.graph.add_edge(
                adjuster_node,
                claimant_node,
                relation="handles",
                claim_id=claim["claim_id"],
            )

        return self.graph

    def find_fraud_rings(self, claimant_node):
        """Find connected fraud claimants (fraud rings)"""
        fraud_ring = set()
        visited = set()

        def dfs(node, depth=0, max_depth=4):
            if node in visited or depth > max_depth:
                return
            visited.add(node)

            if "claimant" in node:
                fraud_ring.add(node)

            for neighbor in self.graph.neighbors(node):
                edge_data = self.graph.get_edge_data(node, neighbor)
                if isinstance(edge_data, dict):
                    is_fraud = edge_data.get("is_fraud", 0)
                else:
                    # MultiDiGraph returns dict of dicts
                    is_fraud = any(d.get("is_fraud", 0) for d in edge_data.values())

                if is_fraud:
                    dfs(neighbor, depth + 1, max_depth)

        dfs(claimant_node)
        return list(fraud_ring)

    def get_entity_neighbors(self, entity_node, relation_type=None):
        """Get neighbors of an entity, optionally filtered by relation type"""
        neighbors = []
        for neighbor in self.graph.neighbors(entity_node):
            edge_data = self.graph.get_edge_data(entity_node, neighbor)
            if isinstance(edge_data, dict):
                # MultiDiGraph
                for edge_key, attrs in edge_data.items():
                    if relation_type is None or attrs.get("relation") == relation_type:
                        neighbors.append((neighbor, attrs))
            else:
                neighbors.append((neighbor, edge_data))
        return neighbors

    def get_statistics(self):
        """Get graph statistics"""
        return {
            "num_nodes": self.graph.number_of_nodes(),
            "num_edges": self.graph.number_of_edges(),
            "num_connected_components": nx.number_weakly_connected_components(self.graph),
            "avg_degree": sum(dict(self.graph.degree()).values()) / self.graph.number_of_nodes()
            if self.graph.number_of_nodes() > 0
            else 0,
        }

    def export_to_networkx(self):
        """Export graph as NetworkX graph object"""
        return self.graph

    def find_common_providers(self, claimants):
        """Find common providers across multiple claimants"""
        provider_counts = defaultdict(int)
        for claimant in claimants:
            neighbors = self.get_entity_neighbors(claimant, "used_provider")
            for provider, _ in neighbors:
                provider_counts[provider] += 1

        return {k: v for k, v in provider_counts.items() if v > 1}


if __name__ == "__main__":
    import sys

    sys.path.insert(0, ".")
    from src.layer1_data import FraudDataGenerator
    from src.layer2_graph import EntityResolver

    gen = FraudDataGenerator(num_claims=100)
    df = gen.generate_claims()

    resolver = EntityResolver()
    resolved_df = resolver.resolve_entities(df)

    builder = GraphBuilder()
    builder.build_graph(resolved_df)
    print("Graph Statistics:", builder.get_statistics())
