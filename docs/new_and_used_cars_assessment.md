# New and Used Cars Assessment

## Current file
- original name: `New and used Cars`
- preserved copy: `notebooks/original/new_and_used_cars_original.ipynb`

## Theme
Binary classification of `used/certified` car records.

## What the notebook currently does
- mounts Google Drive in Colab
- loads `new-used-cars-dataset.csv` from a private Drive path
- drops null rows
- label-encodes `used/certified`
- cleans `Price`
- trains a linear `SVC`
- reports only accuracy
- plots a simple decision boundary against `Price`

## Why it does not deserve a standalone repository yet
- the business question is too thin in the current form
- the model uses only `Ratings` and `Price`, which is not enough to tell a convincing ML story
- the dataset is not available locally in this workspace
- the notebook depends entirely on Google Drive and Colab
- there is no README, data audit, baseline comparison or error analysis
- training is re-fit on a single feature for the final plot, which muddies the evaluation narrative

## Classification decision
`media/alta relevancia` in topic potential, but currently better placed in a shared academic ML
collection than in a repository of its own.

## Recommended next steps before any promotion
1. recover the dataset into a local, documented `data/raw/` location
2. define the real prediction goal and why it matters
3. inspect available features beyond `Ratings` and `Price`
4. compare at least one simple baseline against the current classifier
5. document train/test strategy and class balance
6. rewrite the notebook without Colab and Drive dependencies
7. decide whether the project becomes:
   a. a stronger car-market ML project
   b. a lesson-sized notebook kept permanently in this collection

## Suggested future repository name, only if promoted
- `used-cars-market-classification`

## Honest portfolio framing
If shown publicly today, it should be described as an introductory academic classification exercise,
not as a mature market prediction system.

