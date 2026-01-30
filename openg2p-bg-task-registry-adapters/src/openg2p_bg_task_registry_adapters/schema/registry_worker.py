from typing import Optional

from .registry import G2PRegistryPayload


class G2PRegistryWorkerPayload(G2PRegistryPayload):
    link_registry_id: Optional[int] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    nrc_number: Optional[str] = None

    province_code: Optional[str] = None
    district_code: Optional[str] = None
    constituency_code: Optional[str] = None
    ward_code: Optional[str] = None

    province_name: Optional[str] = None
    district_name: Optional[str] = None
    constituency_name: Optional[str] = None
    ward_name: Optional[str] = None

    amount: Optional[float] = None
