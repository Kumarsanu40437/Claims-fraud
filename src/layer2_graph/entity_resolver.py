"""Entity resolution and deduplication"""
from difflib import SequenceMatcher
import pandas as pd
from collections import defaultdict


class EntityResolver:
    """Resolve and deduplicate entities (claimants, doctors, repair shops)"""

    def __init__(self, similarity_threshold=0.85):
        self.similarity_threshold = similarity_threshold
        self.entity_clusters = defaultdict(list)

    @staticmethod
    def _string_similarity(a, b):
        """Calculate string similarity using sequence matching"""
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def resolve_entities(self, df):
        """Resolve duplicate entities in dataframe"""
        resolved_df = df.copy()

        # Resolve claimants
        resolved_df["claimant_id"] = self._resolve_entity_column(
            df["claimant_name"].values, prefix="CLT"
        )

        # Resolve doctors
        resolved_df["doctor_id"] = self._resolve_entity_column(df["doctor_name"].values, prefix="DOC")

        # Resolve repair shops
        resolved_df["provider_id"] = self._resolve_entity_column(
            df["service_provider"].values, prefix="PRV"
        )

        # Resolve addresses
        resolved_df["address_id"] = self._resolve_entity_column(
            df["provider_address"].values, prefix="ADD"
        )

        return resolved_df

    def _resolve_entity_column(self, entities, prefix="ENT"):
        """Resolve duplicates in a single entity column"""
        entity_map = {}
        clusters = defaultdict(set)
        canonical_id = 0

        # Unique entities
        unique_entities = list(set(entities))

        # Cluster similar entities
        fast_resolve = True

        for i, entity1 in enumerate(unique_entities):
            if entity1 in entity_map:
                continue

            canonical_id += 1
            canonical_name = f"{prefix}_{canonical_id:05d}"
            entity_map[entity1] = canonical_name
            clusters[canonical_name].add(entity1)

            if fast_resolve:
                continue

            # Find similar entities
            for entity2 in unique_entities[i + 1 :]:
                if entity2 in entity_map:
                    continue

                # Quick length check to avoid expensive SequenceMatcher
                if abs(len(entity1) - len(entity2)) > 3:
                    continue

                similarity = self._string_similarity(entity1, entity2)
                if similarity >= self.similarity_threshold:
                    entity_map[entity2] = canonical_name
                    clusters[canonical_name].add(entity2)

        # Map original to canonical IDs
        return [entity_map.get(e, f"{prefix}_{canonical_id:05d}") for e in entities]

    def get_entity_clusters(self):
        """Return entity clusters for analysis"""
        return dict(self.entity_clusters)


if __name__ == "__main__":
    import sys

    sys.path.insert(0, ".")
    from src.layer1_data import FraudDataGenerator

    gen = FraudDataGenerator(num_claims=100)
    df = gen.generate_claims()

    resolver = EntityResolver()
    resolved_df = resolver.resolve_entities(df)
    print(resolved_df[["claimant_name", "claimant_id", "doctor_name", "doctor_id"]].head(10))
