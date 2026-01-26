from openg2p_pbms_models.models import G2PRegistry
from sqlalchemy import String
from sqlalchemy.orm import mapped_column


class G2PRegistryWorker(G2PRegistry):
    __tablename__ = "g2p_registry_worker"

    name = mapped_column(String, nullable=False)
    email = mapped_column(String, nullable=False)
    phone = mapped_column(String, nullable=False)

    province_code = mapped_column(String, nullable=True)
    district_code = mapped_column(String, nullable=True)
    constituency_code = mapped_column(String, nullable=True)
    ward_code = mapped_column(String, nullable=True)

    province_name = mapped_column(String, nullable=True)
    district_name = mapped_column(String, nullable=True)
    constituency_name = mapped_column(String, nullable=True)
    ward_name = mapped_column(String, nullable=True)
