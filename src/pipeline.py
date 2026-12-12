# Feature engineering used in the Home Credit pipeline (Phase 3).
# All features are row-wise formulas, so they can be applied to train/val/test without leakage.
import numpy as np


def add_features(d):
    d = d.copy()
    d["CREDIT_INCOME_RATIO"] = d.AMT_CREDIT / d.AMT_INCOME_TOTAL
    d["ANNUITY_INCOME_RATIO"] = d.AMT_ANNUITY / d.AMT_INCOME_TOTAL
    d["CREDIT_TERM"] = d.AMT_ANNUITY / d.AMT_CREDIT
    d["CREDIT_GOODS_RATIO"] = d.AMT_CREDIT / d.AMT_GOODS_PRICE
    d["EMPLOYED_BIRTH_RATIO"] = d.DAYS_EMPLOYED / d.DAYS_BIRTH
    d["INCOME_PER_PERSON"] = d.AMT_INCOME_TOTAL / d.CNT_FAM_MEMBERS
    d["EXT_SOURCE_MEAN"] = d[["EXT_SOURCE_1", "EXT_SOURCE_2", "EXT_SOURCE_3"]].mean(axis=1)
    d["AGE_YEARS"] = d.DAYS_BIRTH / 365
    return d.replace([np.inf, -np.inf], np.nan)
