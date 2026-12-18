# Review examples

## Breaks that keep the meaning

Slashes mark line breaks. The final choice depends on the typeface, the text box and the visual length of the lines.

| Problem | Suggested fix |
| --- | --- |
| Your home ready for the / summer | Your home ready / for the summer |
| Talk to our team of / specialists | Talk to our team / of specialists |
| Projects that always meet / the deadline | Projects that always / meet the deadline |
| Save up to 25 / % on the service | Save up to 25% / on the service |

A cover with a single word like "Results" can be correct if it has intent and visual context. Don't apply the lone-word rule mechanically.

## Working through a carousel

1. Define the cover, an inside slide, a highlighted case or figure, and the closing slide, following the brand.
2. Build a grid that lets headline length change without pushing the content around unpredictably.
3. Check each export at 390 px wide. If a three-line headline runs into the content, adjust its box or redistribute the message before shrinking the font too much.
4. Review the carousel as a series: consistent margins and headers, order, real numbering if there is any, and a CTA people can actually follow.
5. If it's bilingual, adapt the breaks for each version; don't copy the English breaks into another language.

## Useful audits

| Slide | Finding | Action |
| --- | --- | --- |
| 1 | Last line with "specialists" alone because the box is too narrow | Move "team of" to that line, adjust the box and export again |
| 2 | Secondary text at 24 px barely readable in the mobile preview | Try 36–40 px, cut redundant text and check again |
| 3 | Figure over a photo with a strong contrast shift | Move it to a plain background area or add a backing |
| 4 | Logo 20 px from the edge, outside the area planned for the thumbnail | Reposition it on the grid and check the crop |

Explain an observable problem and a specific change. Avoid vague verdicts like "make it look more professional".

## Using the review tool

With Python and Pillow available:

```bash
python scripts/check_export.py slide-01.png slide-02.png --format feed-45 --preview-dir /tmp/review
python scripts/check_export.py story.png --format vertical-ad --preview-dir /tmp/review-ads
```

The JSON output checks the dimensions against the selected preset. The output images are a mobile reading view and a copy with guide lines. The guides don't detect text or collisions automatically. Check the real area of each element and confirm the destination's crops and margins.
