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
                is_fraud=claim["is_fraud"],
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

            # Retrieve neighbors bidirectionally because self.graph is a MultiDiGraph
            successors = list(self.graph.successors(node)) if self.graph.has_node(node) else []
            predecessors = list(self.graph.predecessors(node)) if self.graph.has_node(node) else []
            all_neighbors = list(set(successors + predecessors))

            for neighbor in all_neighbors:
                # Try getting edge data in both directions
                edge_data = self.graph.get_edge_data(node, neighbor) or self.graph.get_edge_data(neighbor, node)
                if not edge_data:
                    continue
                
                if isinstance(edge_data, dict):
                    # MultiDiGraph returns dict of dicts, but if we queried a fallback it might be a single dict
                    if "is_fraud" in edge_data:
                        is_fraud = edge_data.get("is_fraud", 0)
                    else:
                        is_fraud = any(d.get("is_fraud", 0) for d in edge_data.values() if isinstance(d, dict))
                else:
                    is_fraud = 0

                if is_fraud:
                    dfs(neighbor, depth + 1, max_depth)

        dfs(claimant_node)
        return list(fraud_ring)

    def get_entity_neighbors(self, entity_node, relation_type=None):
        """Get neighbors of an entity, optionally filtered by relation type"""
        neighbors = []
        if not self.graph.has_node(entity_node):
            return neighbors
            
        # Check outgoing edges (successors)
        for neighbor in self.graph.successors(entity_node):
            edge_data = self.graph.get_edge_data(entity_node, neighbor)
            if isinstance(edge_data, dict):
                for edge_key, attrs in edge_data.items():
                    if isinstance(attrs, dict):
                        if relation_type is None or attrs.get("relation") == relation_type:
                            neighbors.append((neighbor, attrs))
            else:
                neighbors.append((neighbor, edge_data))
                
        # Check incoming edges (predecessors)
        for neighbor in self.graph.predecessors(entity_node):
            edge_data = self.graph.get_edge_data(neighbor, entity_node)
            if isinstance(edge_data, dict):
                for edge_key, attrs in edge_data.items():
                    if isinstance(attrs, dict):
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
