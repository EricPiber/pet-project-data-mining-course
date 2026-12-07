# Generative AI Usage Analysis

Am I addicted to AI?

## Research Questions

- Am I AI addicted? i.e. am I above the average student ratio of 15 prompts / day?
- For which AI assistant do I obtain the greatest satisfaction level average?
- For which category do I ask the most? Which is the best AI assistant (according to me) for that category?

## Dataset

- Source: [Pet_Project_Data.csv](data/raw/Pet_Project_Data.csv)
- Number of observations: 271
- Number of variables: 4
- Relevant features: Assistant, Category, Satisfaction

## Methodology

Every prompt sent between 26/10/26 and 03/12/26 to any AI assistant was captured and analyzed according to the specified fields. Then, by intuitively plotting the data collected, answers to the questions were obtained.

## Installation

```bash
git clone https://github.com/EricPiber/pet-project-data-mining-course.git
cd pet-project-data-mining-course

python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Reproducing the Results

```
python run_analysis.py
```

## Main Findings

- I am not addicted to AI (i.e. my average AI usage ratio stays below 15 prompts / day).
- Generally, ChatGPT is the AI assistant that, according to myself, delivers the best answers.
- I mostly ask about Coding Explanation and Theory Explanation, where, in both of them (and in most of the categories), ChatGPT is the one that provides the best answers.

## Authors

Eric Pibernat I Reyes (u251628)
