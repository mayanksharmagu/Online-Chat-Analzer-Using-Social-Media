# Online Chat Analyzer — WhatsApp Social Media Insights

> Visualize and analyze your WhatsApp group chats with beautiful, interactive dashboards.

This project converts a raw WhatsApp chat export into an interactive Streamlit dashboard that surfaces conversation statistics, timelines, activity heatmaps, word clouds, emoji analysis, and more — helping you quickly understand group behavior and conversation trends.

---

## Key features

- Upload a WhatsApp chat export (.txt) and get instant analytics for the whole group or any single participant.
- Core stats: total messages, words, media shared, and links.
- Time series: monthly and daily timelines to see activity trends.
- Activity maps: busiest days, busiest months, and weekly heatmaps (hourly periods × weekdays).
- Word cloud and most common words (stop-words filtered using `stop_hinglish.txt`).
- Emoji analysis with counts and pie charts.
- Identifies the most active users in group chats.

---

## Project pipeline / architecture

1. Raw chat export (WhatsApp) —> 2. Preprocessing —> 3. Feature extraction & statistics —> 4. Visualizations (Streamlit)

- Preprocessing (`preprocessor.py`)
  - Parse timestamps and user messages from the WhatsApp export using regex.
  - Convert timestamps into datetime objects and derive calendar features: year, month, day, day_name, hour, minute, period, etc.
  - Split out `user` and `message` fields and mark `group_notification` entries.

- Analysis/helpers (`helper.py`)
  - `fetch_stats`: basic counts, words, media, links.
  - `monthly_timeline` / `daily_timeline`: grouped time-series counts.
  - `activity_heatmap`: pivot counts into weekday × period heatmap.
  - `create_wordcloud`: word cloud generation with stop-word removal (from `stop_hinglish.txt`).
  - `most_common_words`, `emoji_helper`, and `most_busy_users` for additional insights.

- Frontend (`app.py`)
  - Streamlit app: upload file widget, user selector (Overall vs single user), visual panels, and export-friendly charts.

---

## Tech stack

- Python 3.10+ (tested with system Python or virtualenv)
- Streamlit — interactive UI
- pandas — data transformation
- matplotlib, seaborn — plotting
- urlextract — link detection
- wordcloud — word cloud generation
- emoji — emoji detection

---

## Files of interest

- `app.py` — Streamlit application UI and visual layout
- `preprocessor.py` — parsing and preprocessing WhatsApp export into a tidy DataFrame
- `helper.py` — all analysis functions and plotting helpers
- `stop_hinglish.txt` — list of stopwords used for Hindi/ Hinglish stop-word removal

---

## How to run (quick start)

Recommended: use a virtual environment. From the project root (macOS / zsh):

```bash
# create and activate a venv (macOS / zsh)
python3 -m venv .venv
source .venv/bin/activate

# install dependencies
pip install --upgrade pip
pip install streamlit pandas matplotlib seaborn urlextract wordcloud emoji

# run the app
streamlit run "./app.py"
```

Open the Local URL shown by Streamlit (usually http://localhost:8501) in your browser.

Notes:
- If you already have a `.venv` folder in the repo, activate it with `source .venv/bin/activate` and then run the `pip install` step.
- If you want a pinned dependency file, run `pip freeze > requirements.txt` after installing packages.

---

## Expected input format

The app expects a WhatsApp exported chat file (text export) where each message is prefixed with a timestamp in this style:

```
MM/DD/YY, HH:MM - Sender: Message text
```

Examples of common message lines that are handled:
- `12/25/20, 09:34 - Alice: Merry Christmas!`
- `12/25/20, 09:35 - Bob: <Media omitted>`
- System messages (no sender) are marked as `group_notification`.

If your WhatsApp uses a different date format (e.g., DD/MM/YYYY), the regex/format in `preprocessor.py` may need minor updates.

---

## Tips & troubleshooting

- If the app fails to parse dates, ensure your exported txt file uses the same date/time format as assumed in `preprocessor.py`. Adjust the `pattern` and `pd.to_datetime(..., format=...)` if necessary.
- If the UI shows empty charts, check that messages are not filtered out by stop-words or media message detection (`'<Media omitted>\n'`).
- For performance on large exports: increase the machine memory or sample the chat before uploading.

---

## Contribution

Contributions are welcome! Suggested ways to contribute:

- Add robust parsing for more WhatsApp export formats (different locales, 24-hour vs 12-hour time, multi-line messages).
- Improve stop-word lists and support languages other than Hinglish.
- Add unit tests for `preprocessor.py` and helper functions.
- Add export features (CSV/PNG) from the Streamlit app.

When contributing, please:

1. Fork the repo
2. Create a feature branch
3. Add tests for significant changes
4. Open a pull request with a clear description

---

## License and contact

This project is provided as-is. Add your preferred license before publishing. If you'd like help polishing the repo for GitHub (badges, CI), I can create a `requirements.txt`, a simple GitHub Actions CI that runs lint/tests, or a `LICENSE` file.

---

Enjoy analyzing your group chats — and tell better stories with data! 🎯
