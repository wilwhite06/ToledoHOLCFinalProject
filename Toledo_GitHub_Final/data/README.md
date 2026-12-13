# Reading the Toledo files

The 44 rows in **toledo_holc.csv** keep the spreadsheet’s original values. Grade and Area_ID together identify a form, so C1 and D1 are different records. The updated columns are in **toledo_forms.csv**. The research question concerns recorded appraisals in the Toledo survey area, which extended beyond the municipal boundary.

## Source trail

Use the PDF_page column to open the [Ohio State scan](https://library.osu.edu/documents/redlining-maps-ohio/area-descriptions/Toledo_Area_Description.pdf). The staff explanation is on PDF pages 14–15. The residential descriptions run in survey order from pages 16–93, with A on 16–27, B on 28–49, C on 50–84 and D on 85–93. These page numbers include the digital cover. For hard-to-read numbers, use the document sequence and [Mapping Inequality’s Toledo area descriptions](https://dsl.richmond.edu/panorama/redlining/map/OH/Toledo/area_descriptions). The HTML verification section links every row directly to the scan.

The revised fields come from AI-assisted close reading of digitized form text. The notes paraphrase selected content, so the scans take priority over any note. A reference to Black residents records the appraiser’s identification of people and says nothing about the actual identity or number of residents.

| Column | Rule |
| --- | --- |
| Form, Grade, Area_ID | Combined form label, letter grade and number within that grade. |
| PDF_page | One-based page of the compiled Toledo PDF. |
| Black_1c | Section 1c explicitly refers to Black residents. |
| Foreign_1c | The appraiser specifically uses a foreign-origin label in 1c. This is separate from explicitly identifying Black residents. |
| Industry_1c | Section 1c explicitly refers to industry, industrial zoning, a railroad, a rail yard or their direct effects. Excludes commercial activity alone and traffic without a named connection. |
| Housing_1c | Section 1c names housing or its upkeep, lot dimensions, inadequate physical improvements, utilities, street design or surface, or deficient transportation or access. Excludes bare location or traffic comments, surrounding undeveloped land, restrictions alone and a shift in occupants alone. A general reference to poor maintenance counts as upkeep. |
| General_1c | Borderline cases mentioning age, congestion, obsolescence or decline without a specific housing or service problem. A sensitivity check combines this flag with Housing_1c. |
| Black_5 | Explicit reference to Black residents in the clarifying remarks. The coding records a mention even when the sentence alone does not establish blame. |
| Note_1c | Short paraphrase of the evidence for the 1c coding. |
| Selected_note_5 | Selected observations for interpretation. An empty note only means no note is supplied. Use Black_5 to count mentions. |

A 1 denotes a recorded mention, a 0 means absence of that category in a completed field. An explicit response indicating little or no concern counts as completed. The empty field in [B11](https://dsl.richmond.edu/panorama/redlining/map/OH/Toledo/area_descriptions/B11/#loc=13/41.6542/-83.556&adview=full) stays blank for all five 1c indicators. Section 2 asked for demographics and is excluded from these measures. Industry and housing in section 5 are discussed qualitatively only.

## Cross-checks

- Original Race entries appear in C16, C18, C24, C27, D2, D3 and D8. C16 and C24 refer to perceived foreign origin. C18, D2 and D3 refer to Black residents in section 5 only. C27 does so in 1c only. D8 does so in both. Count the union of the two Black indicators to avoid counting D8 twice.
- In the new industry field, C15 and C33 enter and C7 and C26 leave. Totals happen to be unchanged.
- For the narrower housing category, C27 enters and C2, C3 and D9 leave. The broader check adds C16, C17, C23, C30, C31, C32, D5 and D9 to the narrower measure.
- The notebook tests verify the documented codes. If a source check warrants a different classification, revise the flag, notes, related checks, affected figures and prose together.

## Geography and values

The spatial source is the [Mapping Inequality Toledo download](https://dsl.richmond.edu/panorama/redlining/data/OH-Toledo#cityData), University of Richmond, [CC BY-NC 2.5](https://creativecommons.org/licenses/by-nc/2.5/). The local GeoJSON preserves one polygon per residential area with interior holes. Vertices were rounded to a grid of 1/3000 degree of longitude and 1/4000 degree of latitude, then simplified with the Douglas–Peucker algorithm at one grid unit. The result uses longitude and latitude in degrees. It is suitable for display only. Small gaps can appear between simplified edges. Use the full source for geographic analysis.

The 2021 values are the Lucas County Land Bank’s reported median residential property values. The neighborhood maps were visually compared with historical map views using roads and the river. Map_examples lists illustrative areas, not an exhaustive spatial crosswalk. The data have no parcel-level link across years. The Land Bank’s published overview does not specify the exact basis of valuation. A profile median must never be assigned to a historical polygon or represented as an average transaction price.
