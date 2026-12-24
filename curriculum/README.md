The expanded study plan is authored in modules.json. Each of the 20 modules adds a suggested 60-minute session to the 50 core sessions. Read the generated dist/curriculum-audit.md for the source comparison and its limits.

Rebuild lesson files, the coverage data and the complete download after changing content.

```sh
python3 curriculum/build.py
node curriculum/test.mjs
```

The browser loads curriculum.js and curriculum-ui.js before app.js. Added lesson routes use #module/M01/0 through #module/M20/6. Existing core routes keep their original numbers.

Added drafts, objective answers and completion records use string entries in the existing progress log. They are included in the current export and sync payload. The local test verifies compatibility with version 3 backups. A live round trip through two devices has not been independently verified.

The coverage map describes major objectives from Instituto Cervantes. The book comparison uses the publicly visible contents of Aula Internacional Plus 1 and 2. It does not claim a review of every licensed workbook page or CEFR accreditation. Keep exposure, scored objective checks and self-reported productive work clearly distinguished.

The existing device speech implementation reads the original scripts. This curriculum update does not add a paid speech service. Speaking transcripts can use the existing optional tutor after user submission.
