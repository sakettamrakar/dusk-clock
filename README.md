# Dusk Clock

A public, read-only display for Pune. [Open the dashboard](https://sakettamrakar.github.io/dusk-clock/).

Edit dashboard.json to change the message (up to 80 characters), theme (dusk, moon or pine) or layout (classic or focus). Keep revision unchanged for content edits. When changing index.html, increment revision in the same commit to reload open displays. Preserve the ready flag for Android and use textContent for messages.

Only publish information suitable for a public repository and its permanent history. No secrets, addresses, private schedules or booking details. The display checks for changes every minute after deployment. Weather comes from [Open-Meteo](https://open-meteo.com/).

## TV Dashboard tasks

The Google Apps Script reads only the list bound during setup. Only use public-safe titles and dates. The first three open items are sorted by due date, undated last. Completing a task removes it on the next successful refresh. The panel hides when empty.

The Pages workflow needs a TV_FEED repository variable pointing to the filtered web app and Pages configured for GitHub Actions. It checks approximately every ten minutes, subject to GitHub scheduling delays. Feed data goes only into the public deployment artifact. Never put Google credentials or real task data in the repository. An empty or invalid feed clears the panel and the page ignores snapshots older than three hours. For an immediate check run Refresh Dusk Clock manually.
