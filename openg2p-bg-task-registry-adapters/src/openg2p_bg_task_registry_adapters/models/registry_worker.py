from openg2p_pbms_models.models import G2PRegistry
from sqlalchemy import String, Integer
from sqlalchemy.orm import mapped_column


class G2PRegistryWorker(G2PRegistry):
    __tablename__ = "g2p_registry_worker"

    name = mapped_column(String, nullable=False)
    phone = mapped_column(String, nullable=False)

    province_code = mapped_column(String, nullable=True)
    district_code = mapped_column(String, nullable=True)
    constituency_code = mapped_column(String, nullable=True)
    ward_code = mapped_column(String, nullable=True)

    province_name = mapped_column(String, nullable=True)
    district_name = mapped_column(String, nullable=True)
    constituency_name = mapped_column(String, nullable=True)
    ward_name = mapped_column(String, nullable=True)

class G2PWorkerID(G2PRegistry):
    __tablename__ = "g2p_reg_id"

    partner_id = mapped_column(Integer, nullable=False)
    id_type = mapped_column(Integer, nullable=False)
    value = mapped_column(String(100), nullable=False)
    
class G2PWorkerIdType(G2PRegistry):
    __tablename__ = "g2p_id_type"

    name = mapped_column(String, nullable=False)
    
