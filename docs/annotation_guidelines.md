# Annotation guidelines

The dataset uses manually corrected, page-level transcriptions of historical Vietnamese Quốc Ngữ. The release preserves the final transcriptions. Each image_id identifies one image and its transcription in the same Parquet row.

- Preserve historical spelling, diacritics, capitalization, punctuation and printed hyphens; do not modernize words.
- Preserve visible line breaks where practical. Blank lines can distinguish paragraphs or text blocks. Transcribe each column in reading order and avoid interleaving unrelated columns.
- Include readable headings, page numbers, captions and advertisements within the selected page. Preserve readable non-Vietnamese text as printed.
- Do not invent text beyond the scan boundary. Ignore unrelated fragments from adjacent pages when clearly identifiable; document ambiguous cases separately.
- If text can be reconstructed from context, enclose only the reconstructed portion in square brackets, e.g. reco[nstructed] text.
- If reconstruction is difficult or impossible, use `[...]`. Do not guess missing content or treat these markers as literal printed characters.
- Keep draft transcriptions separate from final references. Only the final manually corrected files are evaluation references. The Vietnamese-speaking annotator performs manual review.
- Store one UTF-8 TXT file per image using the identical filename stem. Keep original files unchanged when preparing normalized evaluation copies.

## Limitations
Line breaks, reading order, small text and partially cropped material can remain ambiguous. The dataset has no independent second-annotator verification or line bounding boxes documented for this release. Report these limitations and document any subsequent corrections.

## Draft provenance
The preparation notebook records ChatGPT as the source of a draft for PH_001_p010. The released evaluation uses manually reviewed references.
