# Am I Still Me After a Fenerbahçe Match?

**DSA 210 – Introduction to Data Science, Fall 2026-2027, Individual Project**

I am a Fenerbahçe fan. This project asks whether the result of a football match leaves a trace in my next day, using my own Google Search and YouTube history.

The project has two parts:

| Part | Question | Notebooks |
|---|---|---|
| **1. Hypothesis testing** | Is my day different after a win, after dropped points and when there is no match? | `05`, `06` |
| **2. Machine learning** | Can a model look at my day and guess the result of the match? | `07` |

> **Status:** in progress. The first results of both parts are in these notebooks.

## Research question

**Does the result of a Fenerbahçe match change my next day?**

The project covers all official football matches: league, European and cup games.

I compare three kinds of days:

1. **No match:** no match on that day or the day before
2. **After a win**
3. **After dropped points** (a draw or a loss)

Days without a match show what is normal for me. Match days themselves are not compared.

## Part 1: Hypothesis testing

| | What I test | Null hypothesis (H0) |
|---|---|---|
| **H1 (main)** | "Unusualness" score of the day | It is the same for all three kinds of days |
| **H2** | Number of searches, compared with my normal | It is the same for all three kinds of days |
| **H3** | Number of videos, compared with my normal | It is the same for all three kinds of days |
| **H4** | Active hours (percentage of the day's activity), compared with my normal | They are the same for all three kinds of days |

For each one, the **alternative hypothesis (Ha)** is that at least one kind of day is different.

H1 asks if my day changes. H2, H3 and H4 show what changes. If there is a difference, I check where it comes from: wins, dropped points, or both.

**Side question:** do dropped points change my day more when Fenerbahçe was the favourite according to the betting odds?

## Part 2: Machine learning

Here I ask the question from the other side. If a model can guess the result from my day, the match left a trace in my day.

| | |
|---|---|
| **Days used** | The 121 days after a match |
| **What the model sees** | My searches, videos and active hours on that day |
| **What it predicts** | Win or dropped points |
| **Models** | Logistic regression and random forest |
| **Baseline** | Always guess "win" |

## Data

| Source | What I use |
|---|---|
| My Google Search history (Google Takeout) | Number and time of searches |
| My YouTube history (Google Takeout) | Number and time of videos opened |
| Fenerbahçe football matches (collected from Mackolik) | Date, competition, opponent, score and result |

The study covers my time at university, from 1 October 2024 to 25 November 2026. That is 786 days and 121 matches.

## Method

### Preparing the data

**1. Describe each day** with three measures:

- how many Google searches I made
- how many YouTube videos I opened
- what percentage of my activity is in the morning (05:00-12:00), afternoon (12:00-18:00), evening (18:00-24:00) and night (00:00-05:00)

**2. Find my normal.** Each day is compared with the 8 nearest days of the same weekday. For example, a Friday is compared with 8 other Fridays. Match days and days after a match are not used as normal days.

**3. Give each day an "unusualness" score.** It shows how far my searches and videos are from my normal. The score is the average of the two, so they count equally. I use the median and IQR (robust z-score), so a few extreme days do not change my normal much. I also report whether searches and videos went up or down, because the score alone does not show direction. Active hours are not in the score. I compare them separately, with the same 8 days.

### Part 1: Hypothesis testing

**4. Test the difference.** For each hypothesis, a Kruskal-Wallis test checks if the three kinds of days differ. If they do, Mann-Whitney tests with a Bonferroni correction compare them two by two. H2, H3 and H4 need 6 tests together, so I also multiply their Kruskal-Wallis p-values by 6.

### Part 2: Machine learning

**5. Predict the result.** The model learns from the older 70% of the matches and is tested once on the newest 30%. I choose the model and its settings with cross-validation inside the older matches. To be useful, it must beat the baseline.

### Rules

- A day runs from 05:00 to 05:00, so a late match night is not counted as the next day.
- **Ads are not counted.** Ads are shown automatically, but Google still saves them in my history. I remove them from my data.
- **Fenerbahçe searches and videos are not counted.** Looking up a match after it is played is expected. I want to know whether the rest of my day changes. I find these records with a list of keywords, such as the club, player and coach names.
- **Days without any record count as 0.** There are 23 of them. They have no percentages, so I leave them out only when I compare active hours.

## Limitations

- Google does not see what I do on Instagram, TikTok or other apps.
- YouTube history shows that I opened a video, not how long I watched it.
- I remove Fenerbahçe records. If I spend more time on Fenerbahçe after a match, I may have less time for other things. My data cannot separate this from a real change in my day.
- The number of matches is limited, so small effects may be missed.
- Exams and holidays can also make a day unusual. Comparing with nearby weeks reduces this problem but does not remove it.
- This is observational data. A difference after a match does not prove that the match caused it.

## How to run

1. Install the packages: `pip install -r requirements.txt`
2. Open the notebooks in order: `01`, `02`, `03`, `04`, `05`, `06`, `07`

`src/parse_takeout.py` and notebook `01` need my private history, so they only run on my computer. You can run the other notebooks with the tables in `data/`.

## Privacy

My raw history is not in this repository. Only daily counts and scores are shared.
