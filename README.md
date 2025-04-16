# project-repo
Place for you to store, develop, and collaborate on your project (see Canvas for more details)


Directory structure 

.
├── README.md
├── data
│   ├── processed
│   │   ├── dc_apartments_pre_processed.csv
│   │   ├── dc_apartments_structured.csv
│   │   ├── merged_apartments_with_neighborhood.csv
│   │   └── neighborhood_data_pre_processed_dc.csv
│   └── raw
│       └── neighborhood_googleapi_query.csv
└── scripts
    ├── data-collection
    │   ├── apt-scrape.ipynb
    │   └── google_api_query.ipynb
    ├── data-preprocessing
    │   ├── apartment_file_preprocessing.ipynb
    │   ├── dc_neighborhood_file_preprocessing.ipynb
    │   └── merging_both_files.ipynb
    ├── modeling
    │   └── MLP.ipynb
    └── plotting