

import numpy as np


def classify_dnbr(nbr_before, nbr_after):

    dnbr = nbr_before - nbr_after

    severity = np.zeros_like(dnbr)

    severity[(dnbr >= 0.1) & (dnbr < 0.27)] = 1
    severity[(dnbr >= 0.27) & (dnbr < 0.44)] = 2
    severity[(dnbr >= 0.44)] = 3

    burned_mask = dnbr >= 0.27

    return dnbr, burned_mask, severity