# Dataset Information

## CIC-IDS2017

**Source:** Canadian Institute for Cybersecurity, University of New Brunswick

**Official website:** https://www.unb.ca/cic/datasets/ids-2017.html

## Datasets Used

| Dataset                | CSV Files | Columns |
| ---------------------- | --------: | ------: |
| MachineLearningCSV     |         8 |      79 |
| GeneratedLabelledFlows |         8 |      85 |

## Purpose

- Network intrusion detection
- Network traffic analysis
- Cyberattack classification
- Anomaly detection
- Threat investigation
- Security analytics and visualization

## Download Instructions

1. Visit the official CIC-IDS2017 dataset website.
2. Complete the dataset download registration form.
3. Download MachineLearningCSV.zip and GeneratedLabelledFlows.zip.
4. Extract both archives into the data/raw/ directory.

## Directory Structure

```
data/
├── raw/
│   ├── MachineLearningCSV/
│   └── GeneratedLabelledFlows/
├── processed/
└── README.md
```

The original and processed datasets are excluded from Git version control due to their size.

## Citation

Iman Sharafaldin, Arash Habibi Lashkari, and Ali A. Ghorbani, "Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization", 4th International Conference on Information Systems Security and Privacy (ICISSP), Portugal, 2018.
