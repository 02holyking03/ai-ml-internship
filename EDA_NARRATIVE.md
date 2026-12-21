# EDA: Indian district dataset

Dataset: `india_data.csv` (517 districts, 9 columns).
Command used: `python eda.py india_data.csv`

## 5 Observations

1. **The dataset is complete.** It has 517 rows and 9 columns (2 text, 7 numeric), with 0 missing values and 0 exact duplicate rows. This means no cleaning is needed for missing data. *(Evidence: `info()`, `isnull().sum()`.)*

2. **Internet households are extremely right-skewed.** The skew is 6.19, the mean (about 10,570) is almost three times the median (3,754), the maximum is 256,170, and there are 62 outliers. Averages for this column are misleading. *(Evidence: `describe()`, facts list.)*

3. **Population is right-skewed too, but less strongly.** The skew is 1.50 and the values range from about 35 thousand to about 11 million, with 11 outliers. A few very large districts pull the average up. *(Evidence: `describe()`, facts list.)*

4. **Literacy rate is roughly symmetric.** The skew is -0.02, the mean is about 62%, the range is 34 to 89, and there are no outliers. It is the best-behaved column. *(Evidence: `describe()`, facts list.)*

5. **The correlations are mixed.** Latitude and district code have a strong negative correlation (-0.89), which is probably a coincidence of how codes were numbered, since district code is an identifier. Population and internet households have a moderate positive correlation (0.57): bigger districts have more households online. *(Evidence: facts list, heatmap.)*

## Plots

### Distribution of each numeric column

![Distributions of numeric columns](eda_plots/distributions.png)

Internet households and population have a long tail to the right, while literacy rate forms a more balanced bell shape.

### Correlation heatmap

![Correlation heatmap](eda_plots/correlation_heatmap.png)

The strongest cell is latitude vs district code (-0.89). Population vs internet households (0.57) is the strongest meaningful relationship.

### Top-10 category counts (State)

![Top 10 states by number of districts](eda_plots/top_State.png)

The state with the most districts in the data is ______ (read it from the longest bar in the chart).

## EDA narrative

This dataset covers 517 Indian districts in 9 columns: state, district, coordinates, district code, population, households with internet, sex ratio and literacy rate. It is complete, with no missing values and no exact duplicate rows. Literacy averages about 62% (range 34 to 89) and is roughly symmetric, while population and internet households are right-skewed: most districts are small and a few are huge. Internet households have a mean of about 10,570 against a median of 3,754, and a maximum of 256,170.

Several things look suspicious. Households_with_Internet has 62 outliers and a skew of 6.19, so its average is misleading. Sex ratio ranges from 53 to 118 with 17 outliers, and values that extreme may be data errors. Latitude and district code correlate at -0.89, which is probably an artefact of how codes were assigned, not a real relationship. Some district names may also repeat across states, which I still need to check.

Before modelling, I would verify the extreme sex-ratio values, cap or log-transform the skewed columns, leave district code out of any model because it is an identifier, and check for repeated district names.
