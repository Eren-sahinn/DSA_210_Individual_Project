# Am I Still Me When Fenerbahçe Drops Points?

**DSA 210 – Introduction to Data Science, Fall 2026-2027, Individual Project**

I am a Fenerbahçe fan. This project asks whether the result of a football match leaves a trace in my next day, using my own Google Search and YouTube history.

> **Status:** in progress. There are no results yet.

## Research question

**Does the result of a Fenerbahçe match change my next day?**

The project covers all official football matches: league, European and cup games.

I compare three kinds of days:

1. **No match:** my normal days
2. **After a win**
3. **After dropped points** (a draw or a loss)

Days without a match show what is normal for me.

- **Null hypothesis:** nothing changes. All three kinds of days look the same.
- **Alternative hypothesis:** at least one kind of day is different from the others.

If there is a difference, I check where it comes from: wins, dropped points, or both.

**Side question:** do dropped points change my day more when Fenerbahçe was the favourite according to the betting odds?

## Data

| Source | What I use |
|---|---|
| My Google Search history (Google Takeout) | Number and time of searches |
| My YouTube history (Google Takeout) | Number and time of videos opened |
| Fenerbahçe football matches (collected from Mackolik) | Date, competition, opponent, score and result |

The study starts in October 2024 and covers my time at university.

## Method

**1. Describe each day** with three numbers:

- how many Google searches I made
- how many YouTube videos I opened
- how my activity is spread over the day (morning, afternoon, evening, night)

**2. Find my normal.** Each day is compared with nearby days of the same weekday. Match days and days after a match are not used as normal days.

**3. Give each day an "unusualness" score.** It is based on robust z-scores (median and IQR), so a few extreme days do not dominate. I also report whether searches and videos went up or down, because the score alone does not show direction.

**4. Test the difference.** A Kruskal-Wallis test compares the three kinds of days. If they differ, pairwise Mann-Whitney tests with a Bonferroni correction show where the difference is.

**5. Predict the result.** A logistic regression and a random forest see only my day and guess "win" or "dropped points". They learn from older matches and are tested on newer ones. The baseline is always guessing "win". I report accuracy, recall for dropped points and the confusion matrix.

**Rules**

- A day runs from 05:00 to 05:00, so a late match night is not counted as the next day.
- **Ads are not counted.** Ads are shown automatically, but Google still saves them in my history. I remove them from my data.
- **Fenerbahçe searches and videos are not counted.** Looking up a match after it is played is expected. I want to know whether the rest of my day changes. I find these records with a list of keywords, such as the club, player and coach names.

## Limitations

- Google does not see what I do on Instagram, TikTok or other apps.
- YouTube history shows that I opened a video, not how long I watched it.
- The number of matches is limited, so small effects may be missed.
- Exams and holidays can also make a day unusual. Comparing with nearby weeks reduces this problem but does not remove it.
- This is observational data. A difference after a match does not prove that the match caused it.

## Privacy

My raw history is not in this repository. Only daily counts will be shared.
