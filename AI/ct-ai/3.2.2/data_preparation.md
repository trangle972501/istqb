# 3.2.2 Hands-on Exercise: Data Preparation in Support of the Creation of a Machine Learning Model
- For a given set of data, perform the applicable data preparation steps as outlined in Section 3.2.1 to produce a dataset that will be used to create a classification model using supervised learning.
- This activity serves as the first step in creating an ML model that will be utilized in future exercises.
- To perform this activity, students will be provided with appropriate (and language-specific) materials, including:
    - Libraries
    - ML development framework
    - Tools

## Raw dataset
`Raw Data`
   ↓
`Data Preparation`
   ↓
`Clean Dataset`
   ↓
`Classification Model`
   ↓
`Supervised Learning`

## Data preparation
### ① Data cleaning
`Age: 25 30 N/A 27 -5`
- `NA -> missing value`
- `-5 -> maybe invalid value`

=> Need to process before being incorporated into the model 

### ② Handling missing values
`Age: 25 30 ? 27`
- `Remove the record`
- `Replace it with the mean`
- `Replace it with the median`
- `Use another oppropriate method`

### ③ Removing duplicates

| ID  | Name | 
| :---| :---:| 
| 001 | John | 
| 002 | Mary | 
| 001 | John |

`Record 001 is duplicated, It is necessary to determine whether or not to eliminate it.`

### ④ Data transformation
1. Convert the data to a suitable format.
- `Gender: Male Female `
- Encode: `Male -> 0, Female -> 1`

### ⑤ Feature selection
1. Select the appropriate features for the model to learn from.
- Example of house price prediction:
    - `Area`
    - `Number of rooms`
    - `Location`
    - `Age of house`
    - `Color of house`

Maybe `Color of house` is useful, cannot remove

### ⑥ Data labeling
- Supervised learning, data need to have label
- Example:
    | Email             | Label     | 
    | :---              | :---:     | 
    | "Win $1,000!"     | Spam      | 
    | "Meeting at 3 PM" | Not Spam  | 

