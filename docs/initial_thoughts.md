## Project Overview

I experienced a personal matter involving my niece, who had a serious reaction as a result of medical toxicity while undergoing treatment for leukemia, and it was this situation that led me to begin studying machine learning.

 

The problem is this: a patient suffering from leukemia is given a number of drugs, and because of the combination of drugs to which they have been exposed it is difficult to determine which of the drugs might have caused the reaction that the patient is experiencing at present. The aim is to develop a model which will aid in quicker diagnosis so that the patient can be saved and treated earlier for the adverse effects.

 

## Anticipated Data Requirements

To build this predictive pipeline, I will need to organize and join data across several operational categories:

 

Details about the patient: at the outset this includes their age, biological sex, geographic location, and family history as recorded, in order to take into account any underlying metabolic and genetic variations.

Context for the clinical disease: whether the case is a first diagnosis or a relapse, the specific type of leukemia, the staging, and the timeline of onset.

A full record of the medications: including their exact names, pharmacological classifications, chemical compositions, and known side-effect profiles.

Timelines maintained by the administration: exact dates and times showing when each medication was given in relation to the onset of the toxic reaction.

 

## Analytical & Machine Learning Techniques

 

   1. For feature engineering and the aggregation of categorical data, I will convert the patients' raw, free-text reactions into standardized clinical toxicity categories. By using operations provided by pandas, I will group and filter the records in order to identify the "Top K" primary suspect medications for the purpose of focused modelling.

   2. Covariance Profiling and Interaction Mapping: Since leukemia patients are on a number of drugs at the same time, I will use the sample covariance matrices to identify patterns in the way drugs are prescribed together. This enables me to examine how drugs act in combination and to tell the difference between a harmless drug that is taken at the same time and the actual toxic cause.

   3. Regression analysis: By employing multiple linear models, I will examine the joint distribution of the patients' characteristics and the drugs that are actively being used. This approach takes into account the overlapping variables and results in a clear and reliable probability of causality for each drug in the treatment programme.