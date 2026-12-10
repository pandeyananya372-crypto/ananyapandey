# AI Resume Keyword Matcher

A lightweight, local Python tool that compares the words and skills in a resume with a job description. It highlights matched keywords and terms that may be missing.

This is a learning project and **not** an AI hiring decision system. It does not rank candidates or determine suitability.

## Features

- Reads plain-text resume and job-description files
- Normalizes text and extracts configurable skill keywords
- Reports matched and missing terms
- Calculates a simple keyword coverage percentage
- Runs locally without sending documents to an external service

## Run

```bash
python matcher.py --resume samples/resume.txt --job samples/job_description.txt
```

## Privacy

Use text files without sensitive personal details when testing. The tool processes files locally and does not upload them.

## Limitations

Keyword matching cannot understand context, experience quality, transferable skills, or actual job fit. A missing word does not mean a candidate lacks that skill.
