"""Columns for the question: which characteristics are associated with diabetes,
and do people who share them have equal access to care?

From a notebook in cleaning/, with df from load_llcp():

    from diabetes_columns import split_relevant

    relevant, irrelevant = split_relevant(df)
"""
import pandas as pd

RELEVANT = {
    "target": [
        "(Ever told) you had diabetes",
    ],
    "personal": [
        "Reported age in five-year age categories calculated variable",
        "Calculated sex variable",
        "Computed Five level race/ethnicity category.",
        "Computed body mass index",
        "Computed body mass index categories",
    ],
    "socioeconomic": [
        "Computed income categories",
        "Computed level of education completed categories",
        "Employment Status",
    ],
    "location": [
        "State FIPS Code",
        "Urban/Rural Status",
    ],
    "habits": [
        "Exercise in Past 30 Days",
        "Computed Smoking Status",
        "Current E-cigarette User Calculated Variable",
        "How Much Time Do You Sleep",
        "Computed drink-occasions-per-day",
        "Binge Drinking Calculated Variable",
        "Consume Fruit 1 or more times per day",
        "Consume Vegetables 1 or more times per day",
    ],
    # May be results of diabetes as much as warning signs: compare models with and without.
    "health_conditions": [
        "High Blood Pressure Calculated Variable",
        "High Cholesterol Calculated Variable",
        "Ever had CHD or MI",
        "Ever Diagnosed with a Stroke",
        "Ever told you have kidney disease?",
    ],
    # Outcomes for the access step; leave these out of the diabetes model.
    "access_to_care": [
        "Have any health insurance",
        "Could Not Afford To See Doctor",
        "Have Personal Health Care Provider?",
        "Length of time since last routine checkup",
        "When was your last blood test for high blood sugar?",
        "Ever been told by a doctor or other health professional that you have pre-diabetes or borderline diabetes?",
    ],
    # For weighted estimates, not predictors.
    "survey_design": [
        "Final weight: Land-line and cell-phone data",
        "Sample Design Stratification Variable",
        "Primary Sampling Unit",
    ],
}

NEW_COLS = {
    '(Ever told) you had diabetes' : 'Diabetes',
    'Reported age in five-year age categories calculated variable' : 'Age (5-year Intervals)',
    'Calculated sex variable' : "Sex", 
    "Computed Five level race/ethnicity category." : "Race/Ethnicity",
    "Computed body mass index" : "BMI",
    "Computed body mass index categories" : "BMI Category",
    "Computed income categories" : "Income",
    "Computed level of education completed categories" : "Level of Education Completed",
    "Computed Smoking Status" : "Smoking Status",
    "State FIPS Code" : "State/Region",
    "Current E-cigarette User Calculated Variable" : "Current E-cigarette User",
    "How Much Time Do You Sleep" : "Average Hours of Sleep",
    "Binge Drinking Calculated Variable" : "Binge Drinking",
    "High Blood Pressure Calculated Variable" : "High Blood Pressure",
    "Consume Fruit 1 or more times per day" : "Fruit At Least Once Daily",
    "Consume Vegetables 1 or more times per day" : "Vegetable At Least once Daily",
    "High Blood Pressure Calculated Variable" : "High Blood Pressure",
    "High Cholesterol Calculated Variable" : "High Cholesterol",
    "Ever had CHD or MI" : "CHD or MI",
    "Ever Diagnosed with a Stroke" : "Stroke",
    "Ever told you have kidney disease?" : "Kidney Disease",
    "Have any health insurance" : "Health Insurance (Adult)",
    "Have Personal Health Care Provider?" : "Health Care Provider",
    "Length of time since last routine checkup" : "Time Since Last Routine Checkup",
    "When was your last blood test for high blood sugar?" : "Last Test for High Blood Sugar",
    "Ever been told by a doctor or other health professional that you have pre-diabetes or borderline diabetes?" : "Prediabetes or Borderline Diabetees",
}


def split_relevant(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split df (with codebook label names) into (relevant, irrelevant) columns."""
    names = [name for group in RELEVANT.values() for name in group]
    return df[names], df.drop(columns=names)

def format_diabetes(x):
    return {
        1 : "Yes",
        2 : "Yes, but female told only during pregnancy",
        3 : "No",
        4 : 'No; Prediabetes or Borderline Diabetes',
        7 : "Unsure",
        9 : "Refused to answer"
    }.get(x, "Missing")


def format_age_group(x):
    return {
        1 : "Age 18 to 24",
        2 : "Age 25 to 29",
        3 : "Age 30 to 34",
        4 : "Age 35 to 39",
        5 : "Age 40 to 44",
        6 : "Age 45 to 49",
        7 : "Age 50 to 54",
        8 : "Age 55 to 59",
        9 : "Age 60 to 64",
        10 : "Age 65 to 69",
        11 : "Age 70 to 74",
        12 : "Age 75 to 79",
        13 : "Age 80 or older"
    }.get(x, "Missing")

def format_sex(x):
    return {
        1 : "Male",
        2 : "Female"
    }.get(x, "Other/Missing")

def format_race(x):
    return {
        1 : "White only, Non-Hispanic",
        2 : "Black only, Non-Hispanic",
        3 : "Other race only, Non-Hispanic",
        4 : "Multiracial, Non-Hispanic",
        5 : "Hispanic",
        9 : "Don't Know/Not sure/Refused",
    }.get(x, "Missing")

def format_bmi_category(x):
    return {
        1 : "Underweight",
        2 : "Normal Weight",
        3 : "Overweight",
        4 : "Obese",
    }.get(x, "Don't Know/Refused/Missing")

def format_state(x):
    return {
        1 : 'Alabama', 2 : 'Alaska', 4 : 'Arizona', 5 : 'Arkansas',
        8 : 'Colorado', 9 : 'Connecticut', 10 : 'Delaware', 11 : 'District of Columbia',
        12 : 'Florida', 13 : 'Georgia', 15 : 'Hawaii', 16 : 'Idaho',
        17 : 'Illinois', 18 : 'Indiana', 19 : 'Iowa', 20 : 'Kansas',
        21 : 'Kentucky', 22 : 'Louisiana', 23 : 'Maine', 24 : 'Maryland',
        25 : 'Massachusetts', 26 : 'Michigan', 27 : 'Minnesota', 29 : 'Missouri',
        30 : 'Montana', 31 : 'Nebraska', 33 : 'New Hampshire', 34 : 'New Jersey',
        35 : 'New Mexico', 36 : 'New York', 37 : 'North Carolina', 38 : 'North Dakota',
        39 : 'Ohio', 40 : 'Oklahoma', 41 : 'Oregon', 42 : 'Pennsylvania',
        44 : 'Rhode Island', 45 : 'South Carolina', 46 : 'South Dakota', 47 : 'Tennessee',
        48 : 'Texas', 49 : 'Utah', 50 : 'Vermont', 51 : 'Virginia', 
        53 : 'Washington', 54 : 'West Virginia', 55 : 'Wisconsin', 56: 'Wyoming',
        66 : 'Guam', 72 : 'Puerto Rico'
    }.get(x, None)

def format_bmi(x):
    # Stored with 2 implied decimals (2663 means 26.63). Stays numeric; blank stays NaN.
    return x / 100

def format_income(x):
    return {
        1 : "Less than $15,000",
        2 : "$15,000 to < $25,000",
        3 : "$25,000 to < $35,000",
        4 : "$35,000 to < $50,000",
        5 : "$50,000 to < $100,000",
        6 : "$100,000 to < $200,000",
        7 : "$200,000 or more",
        9 : "Don't Know/Not Sure/Missing",
    }.get(x, "Missing")

def format_education(x):
    return {
        1 : "Did not graduate High School",
        2 : "Graduated High School",
        3 : "Attended College or Technical School",
        4 : "Graduated from College or Technical School",
        9 : "Don't Know/Not Sure/Missing",
    }.get(x, "Missing")

def format_employment(x):
    return {
        1 : "Employed for wages",
        2 : "Self-employed",
        3 : "Out of work for 1 year or more",
        4 : "Out of work for less than 1 year",
        5 : "A homemaker",
        6 : "A student",
        7 : "Retired",
        8 : "Unable to work",
        9 : "Refused",
    }.get(x, "Missing")

def format_urban_rural(x):
    return {
        1 : "Urban",
        2 : "Rural",
    }.get(x, "Missing")

def format_yes_no(x):
    # For columns coded 1 = Yes, 2 = No
    return {
        1 : "Yes",
        2 : "No",
        7 : "Unsure",
        9 : "Refused to answer",
    }.get(x, "Missing")

def format_no_yes(x):
    # For calculated columns coded the other way round: 1 = No, 2 = Yes
    return {
        1 : "No",
        2 : "Yes",
        9 : "Don't Know/Refused/Missing",
    }.get(x, "Missing")

def format_smoking(x):
    return {
        1 : "Current smoker, every day",
        2 : "Current smoker, some days",
        3 : "Former smoker",
        4 : "Never smoked",
        9 : "Don't Know/Refused/Missing",
    }.get(x, "Missing")

def format_sleep(x):
    # Hours of sleep (1 to 24). Stays numeric; 77 (unsure), 99 (refused) and blank become NaN.
    return x if 1 <= x <= 24 else float("nan")

def format_drink_occasions(x):
    # Drink occasions per day, 2 implied decimals. Stays numeric; 900 (unknown) becomes NaN.
    return float("nan") if x == 900 else round(x / 100, 2)

def format_once_daily(x):
    return {
        1 : "One or more times per day",
        2 : "Less than once per day",
        9 : "Don't Know/Refused/Missing",
    }.get(x, "Missing")

def format_health_insurance(x):
    return {
        1 : "Yes",
        2 : "No",
        9 : "Don't Know/Refused/Missing",
    }.get(x, "Missing")

def format_provider(x):
    return {
        1 : "Yes, only one",
        2 : "Yes, more than one",
        3 : "No",
        7 : "Unsure",
        9 : "Refused to answer",
    }.get(x, "Missing")

def format_checkup(x):
    return {
        1 : "Within past year",
        2 : "Within past 2 years",
        3 : "Within past 5 years",
        4 : "5 or more years ago",
        7 : "Unsure",
        8 : "Never",
        9 : "Refused to answer",
    }.get(x, "Missing")

def format_sugar_test(x):
    return {
        1 : "Within past year",
        2 : "Within past 2 years",
        3 : "Within past 3 years",
        4 : "Within past 5 years",
        5 : "Within past 10 years",
        6 : "10 or more years ago",
        7 : "Unsure",
        8 : "Never",
        9 : "Refused to answer",
    }.get(x, "Not asked/Missing")

def format_prediabetes(x):
    return {
        1 : "Yes",
        2 : "Yes, during pregnancy",
        3 : "No",
        7 : "Unsure",
        9 : "Refused to answer",
    }.get(x, "Not asked/Missing")

def format_heart_disease(x):
    return {
        1 : "Yes",
        2 : "No",
    }.get(x, "Missing")

FORMATTERS = {
    "BMI": format_bmi,
    "Income": format_income,
    "Level of Education Completed": format_education,
    "Employment Status": format_employment,
    "Urban/Rural Status": format_urban_rural,
    "Exercise in Past 30 Days": format_yes_no,
    "Smoking Status": format_smoking,
    "Current E-cigarette User": format_no_yes,
    "Average Hours of Sleep": format_sleep,
    "Computed drink-occasions-per-day": format_drink_occasions,
    "Binge Drinking": format_no_yes,
    "Fruit At Least Once Daily": format_once_daily,
    "Vegetable At Least once Daily": format_once_daily,
    "High Blood Pressure": format_no_yes,
    "High Cholesterol": format_no_yes,
    "CHD or MI": format_heart_disease,
    "Stroke": format_yes_no,
    "Kidney Disease": format_yes_no,
    "Health Insurance (Adult)": format_health_insurance,
    "Could Not Afford To See Doctor": format_yes_no,
    "Health Care Provider": format_provider,
    "Time Since Last Routine Checkup": format_checkup,
    "Last Test for High Blood Sugar": format_sugar_test,
    "Prediabetes or Borderline Diabetees": format_prediabetes,
    "State/Region" : format_state,
}

def keep_as_is(x):
    # Survey weights and design IDs have no categories to translate.
    return x


# One entry for every relevant column, under its name after renaming.
FORMATTERS = {
    # target
    "Diabetes": format_diabetes,
    # personal
    "Age (5-year Intervals)": format_age_group,
    "Sex": format_sex,
    "Race/Ethnicity": format_race,
    "BMI": format_bmi,
    "BMI Category": format_bmi_category,
    # socioeconomic
    "Income": format_income,
    "Level of Education Completed": format_education,
    "Employment Status": format_employment,
    # location
    "State/Region": format_state,
    "Urban/Rural Status": format_urban_rural,
    # habits
    "Exercise in Past 30 Days": format_yes_no,
    "Smoking Status": format_smoking,
    "Current E-cigarette User": format_no_yes,
    "Average Hours of Sleep": format_sleep,
    "Computed drink-occasions-per-day": format_drink_occasions,
    "Binge Drinking": format_no_yes,
    "Fruit At Least Once Daily": format_once_daily,
    "Vegetable At Least once Daily": format_once_daily,
    # health_conditions
    "High Blood Pressure": format_no_yes,
    "High Cholesterol": format_no_yes,
    "CHD or MI": format_heart_disease,
    "Stroke": format_yes_no,
    "Kidney Disease": format_yes_no,
    # access_to_care
    "Health Insurance (Adult)": format_health_insurance,
    "Could Not Afford To See Doctor": format_yes_no,
    "Health Care Provider": format_provider,
    "Time Since Last Routine Checkup": format_checkup,
    "Last Test for High Blood Sugar": format_sugar_test,
    "Prediabetes or Borderline Diabetees": format_prediabetes,
    # survey_design
    "Final weight: Land-line and cell-phone data": keep_as_is,
    "Sample Design Stratification Variable": keep_as_is,
    "Primary Sampling Unit": keep_as_is,
}

def get_relevant_df_with_formatted_cols(df):
    # extract relevant columns
    relevant, _ = split_relevant(df)
    relevant = relevant.copy()

    # rename cols
    relevant.rename(columns=NEW_COLS, inplace=True)

    # apply formatting for each column
    for col, func in FORMATTERS.items():
        relevant[col] = relevant[col].apply(func)
    
    return relevant