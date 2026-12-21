# Ryan's Training Log

A daily training and health log, laid out in the order of the day: morning check-in (weight, heart rate, blood pressure, mood), workout with sets and a rest timer, walking and stretching, a back and leg check, and Apple Fitness numbers at the end of the day. Progress shows streaks, a pain gauge, activity rings, a training calendar, personal records and trend charts. Report makes a PDF for your surgeon or PT.

**Open it here:** https://rvannederynen18.github.io/ryans-training-log/

- `index.html` is the whole app, built from `src/` by `build.py`. Don't edit `index.html` by hand: change `src/app.html`, then run `python3 build.py`.
- `version.json` tells the app when an update is ready, and an **Update** banner appears at the top.
- Nothing personal is in the code. Everything you log is saved in the browser on each device, never in this repo.
- **Google sync:** Setup → Sign in to Google sync. Uses RV-1's Google app ID and saves privately to the hidden app folder in your Google Drive (`training-log-cfg.json` plus one file per year), so every signed-in device shows the same log. Changes merge field by field, so entries from two devices on the same day are both kept.
- Without sync, to move your log to another device: **Setup → Download backup**, then **Setup → Choose file** under Restore on the new device. Keep backup files out of this repo, since it's public.
- **Apple Health:** on iPhone, the **Sync Apple Health** button runs the Shortcut *Training Log Health*, which sends today's steps, distance, Move, Exercise, Stand and resting heart rate to the log. It fills fixed boxes for the day, so it never duplicates, and never replaces numbers you typed. Setup has the steps to build the Shortcut.
- Phone: open the link in Safari, tap **Share → Add to Home Screen**. The **Phone view / Full view** button in the top bar switches layouts.
- PC: open the link and press the full screen button in the top bar. Esc returns to normal view.
- Works offline once loaded. PDFs are made on the device, no printer dialog needed.

To update a downloaded copy of the file: when the **Update** banner appears, tap **Download it** and replace the old file with the new one, same name.
