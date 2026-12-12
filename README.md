# Home Credit Default Risk: Data Science Final Project

## Setup
```
pip install -r requirements.txt
```

## Dataset download
Download the Home Credit Default Risk files from Google Classroom (GCR), unzip into `data/home-credit-default-risk/`. Raw CSVs are not committed (see .gitignore).

## Final leaderboard (held-out test set)
```
                                                  Model  Test AUC  F1@0.5  F1@tuned  LogLoss  Brier
                           Vanilla LR (C=100, balanced)    0.7510   0.263     0.293   0.5886 0.2013
                        Ridge LR (L2, C=0.01, balanced)    0.7515   0.264     0.291   0.5906 0.2021
                         Lasso LR (L1, C=0.1, balanced)    0.7526   0.264     0.292   0.5897 0.2018
                      Decision Tree (depth=5, balanced)    0.7271   0.243     0.282   0.6082 0.2096
Random Forest (150 trees, depth=12, balanced_subsample)    0.7533   0.280     0.290   0.5411 0.1795
```
