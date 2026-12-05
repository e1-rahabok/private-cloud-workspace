# PDF conversion report

LibreOffice converts each Word file. Each loss against the Word layout is listed with its page, for the author to accept or reject (R-DEPLOY-005).

## Executive Summary

- Result: pass. Pages 28 (Word records 29), images 15 (Word holds 15 media files).
- Font loss: the Word file asks for Arial; the PDF uses Liberation Sans (not installed here).
- Font loss: the Word file asks for Book Antiqua; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Courier New; the PDF uses Liberation Mono (not installed here).
- Font loss: the Word file asks for Lucida Console; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Times New Roman; the PDF uses Liberation Serif (not installed here).

## PART 1 - Concepts

- Result: pass. Pages 211 (Word records 212), images 131 (Word holds 131 media files).
- Font loss: the Word file asks for Arial; the PDF uses Liberation Sans (not installed here).
- Font loss: the Word file asks for Book Antiqua; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Calibri; the PDF uses Carlito (not installed here).
- Font loss: the Word file asks for Courier New; the PDF uses Liberation Mono (not installed here).
- Font loss: the Word file asks for Lucida Console; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Metropolis; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI Emoji; the PDF uses Noto Color Emoji (not installed here).
- Font loss: the Word file asks for Times New Roman; the PDF uses Liberation Serif (not installed here).
- Font loss: the Word file asks for Wingdings; the PDF uses Inter (not installed here).

## PART 2 - Consumption

- Result: pass. Pages 236 (Word records 237), images 371 (Word holds 367 media files).
- Font loss: the Word file asks for Arial; the PDF uses Liberation Sans (not installed here).
- Font loss: the Word file asks for Book Antiqua; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Calibri; the PDF uses Carlito (not installed here).
- Font loss: the Word file asks for Courier New; the PDF uses Liberation Mono (not installed here).
- Font loss: the Word file asks for Lucida Console; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Metropolis; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI Emoji; the PDF uses Noto Color Emoji (not installed here).
- Font loss: the Word file asks for Times New Roman; the PDF uses Liberation Serif (not installed here).

## PART 3 - Counters

- Result: pass. Pages 461 (Word records 461), images 659 (Word holds 655 media files).
- Font loss: the Word file asks for Arial; the PDF uses Liberation Sans (not installed here).
- Font loss: the Word file asks for Book Antiqua; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Calibri; the PDF uses Carlito (not installed here).
- Font loss: the Word file asks for Courier New; the PDF uses Liberation Mono (not installed here).
- Font loss: the Word file asks for Lucida Console; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Metropolis; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI Emoji; the PDF uses Noto Color Emoji (not installed here).
- Font loss: the Word file asks for Times New Roman; the PDF uses Liberation Serif (not installed here).
- Font loss: the Word file asks for Wingdings; the PDF uses Inter (not installed here).
- Layout loss, page 158: a image box at (133, 163, 603, 487) lies outside the page.
- Layout loss, page 230: a image box at (36, 468, 614, 689) lies outside the page.
- Layout loss, page 237: a image box at (86, 526, 610, 554) lies outside the page.

## PART 4 - Miscellaneous

- Result: pass. Pages 70 (Word records 70), images 66 (Word holds 66 media files).
- Font loss: the Word file asks for Arial; the PDF uses Liberation Sans (not installed here).
- Font loss: the Word file asks for Book Antiqua; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Calibri; the PDF uses Carlito (not installed here).
- Font loss: the Word file asks for Courier New; the PDF uses Liberation Mono (not installed here).
- Font loss: the Word file asks for Lucida Console; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Metropolis; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Monaco; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Roboto Mono; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI; the PDF uses Inter (not installed here).
- Font loss: the Word file asks for Segoe UI Emoji; the PDF uses Noto Color Emoji (not installed here).
- Font loss: the Word file asks for Times New Roman; the PDF uses Liberation Serif (not installed here).
- Font loss: the Word file asks for Wingdings; the PDF uses Inter (not installed here).


## Further losses and remarks (from QA's report on pull request 82)

- Parts 2 and 3: a header line ("PART 2 OF 4: Consumption") shows at the top of the cover page, as the Word default header has no first-page setting. Not verified against Word.
- Executive Summary page 2 prints the author's text "Back of cover page. Delete if you do not plan to print."
- Part 2 page 21: the last column of the screenshot (CPU) is cut. The cut is inside the picture (its box ends at 561 of 595 points), so Word most likely shows it the same.
- Part 3 pages 158, 230 and 237: a picture is wider than the text area and runs past the page's right edge by up to 19 points (see Layout loss lines above); on page 230 the right-hand columns of the datastore screenshot are cut at the page edge.
- The image count counts placements in the PDF, not distinct pictures; a repeated picture could hide a lost one.
