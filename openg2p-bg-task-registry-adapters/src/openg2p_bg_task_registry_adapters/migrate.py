from .models import (
    BeneficiaryListSummaryFarmer,
    BeneficiaryListSummaryHousehold,
    BeneficiaryListSummaryIndividual,
    BeneficiaryListSummaryNSRHousehold,
)


def get_models():
    return [
        BeneficiaryListSummaryFarmer,
        BeneficiaryListSummaryHousehold,
        BeneficiaryListSummaryIndividual,
        BeneficiaryListSummaryNSRHousehold,
    ]
