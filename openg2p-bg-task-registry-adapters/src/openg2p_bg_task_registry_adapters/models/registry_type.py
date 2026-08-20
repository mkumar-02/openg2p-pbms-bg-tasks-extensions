from enum import Enum


class G2PRegistryType(Enum):
    FARMER = "farmer"
    HOUSEHOLDS = "households"
    INDIVIDUAL = "individual"
    HOUSEHOLD = "household"
    OTHER = "other"


REGISTRY_TABLE_MAPPING = {
    G2PRegistryType.FARMER.value: "g2p_register_farmers",
    G2PRegistryType.HOUSEHOLDS.value: "g2p_register_households",
    G2PRegistryType.INDIVIDUAL.value: "g2p_register_individuals",
    G2PRegistryType.HOUSEHOLD.value: "g2p_register_households",
}


def get_registry_table_name(target_registry: str) -> str:
    return REGISTRY_TABLE_MAPPING.get(
        target_registry, f"g2p_register_{target_registry}"
    )
