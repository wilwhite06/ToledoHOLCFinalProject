[README.md](https://github.com/user-attachments/files/36458986/README.md)
# Mapping Inequality: Race, Housing, and Neighborhood Classification in Toledo, OH, in 1938

*Investigating Race, Housing, and Industry in Toledo’s 1938 HOLC Neighborhood Appraisals*

Wil White · Denison University · December 16, 2026

## Read the project

- [Open the Jupyter notebook](Toledo_GitHub_Final/Toledo_HOLC_Final.ipynb) to read the project, review the Python code and see all five figures. The first three figures cover the historical argument. Figures A1 and A2 in the appendix show the original results and which entries changed.
- Download [the HTML report](Toledo_GitHub_Final/Toledo_HOLC_Final.html) and open it in a browser for expandable code, section links and an index of the 78 forms. The charts and tables work offline. The linked historical sources require internet access.
- The section **How the feedback changed my argument** explains how the comparisons and the interpretation changed after peer and instructor review. The notebook and HTML also include six scholarly interpretations, the bibliography, and the generative AI disclosure with four prompt examples.

## Run the notebook

Open **Toledo_HOLC_Final.ipynb** in Jupyter and choose **Restart Kernel and Run All Cells**. The first of nine code cells contains a compressed copy of all five data files. It works even when the notebook is the only file in a folder. Some long code inputs start collapsed. Expand them to inspect the code.

To install the Python packages for the first time, open a terminal in the [Toledo_GitHub_Final](Toledo_GitHub_Final/) folder and run these commands.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab
```

## Reproduce the figures using the separate files

[Toledo_Charts.py](Toledo_GitHub_Final/Toledo_Charts.py) uses the copies in **data/** to generate the same five PNGs in **figures/**. It only needs pandas and Matplotlib. Leave the folders beside the script and run the following command from `Toledo_GitHub_Final/`.

```bash
python Toledo_Charts.py
```

The notebook reads its own embedded copy. Changes to the separate CSV files affect the script and leave the notebook unchanged. If you edit the notebook, rerun it and export a new HTML file from Jupyter. Jupyter’s standard export uses its own styling.

## How to check a figure

For Figure 2, select the forms of one grade and count the 1s for a category. Divide by the number of answered forms in that grade. For example, 15 of 35 C forms mention industry or railroads, which gives 42.9%. B11’s blank response reduces the B denominator to 21. In Figure A2, the two C forms added to the industry count balance out the two removed. See the [coding notes](Toledo_GitHub_Final/data/README.md) for the individual decisions.

## Files and sources

| File | Contents and origin |
| --- | --- |
| [data/toledo_holc.csv](Toledo_GitHub_Final/data/toledo_holc.csv) | Original 44 C and D observations from Wil White’s spreadsheet. The original Race field had a broader definition. |
| [data/toledo_forms.csv](Toledo_GitHub_Final/data/toledo_forms.csv) | Separate recoding of 78 residential forms. Includes one row per area, brief source notes, a page number and indicators. See the [coding notes](Toledo_GitHub_Final/data/README.md). |
| [data/toledo_display.geojson](Toledo_GitHub_Final/data/toledo_display.geojson) | Simplified polygons of 78 residential areas for Figure 1. |
| [data/map_labels.csv](Toledo_GitHub_Final/data/map_labels.csv) | Points for labels and digital area IDs from the published Toledo data. These are not centroids or household locations. |
| [data/survey_2021.csv](Toledo_GitHub_Final/data/survey_2021.csv) | Three modern neighborhood profiles, a city benchmark, page references and links to historical map views. The values refer to entire modern units. |

The [1938 Toledo file](https://library.osu.edu/documents/redlining-maps-ohio/area-descriptions/Toledo_Area_Description.pdf) comes from the National Archives, City Survey Files, RG 195, box 25, via Ohio State University Libraries. The [2021 Toledo Survey](https://lucascountylandbank.org/programs/the-toledo-survey) was published by the Lucas County Land Bank. See the booklet’s printed pages 10–11, 17, 30 and 54.
