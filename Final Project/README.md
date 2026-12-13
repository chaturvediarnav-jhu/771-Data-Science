# NYC Bicycle Collision Analysis by Arnav Chaturvedi
## Objective:
I am a commuting biker in New York City. Recently I got into a few crashes on my way to work and wanted to see if there was a better time of day to do my commute. I wanted to build a tool to plan out my rides with collision likeliness in mind.

## Video Demo
The app demo can be viewed [here in my GitHub repository](https://github.com/chaturvediarnav-jhu/771-Data-Science/blob/main/Final%20Project/finalproject_video.mp4).

## Methods:
I investigated the relationship between geographic location, reported collisions, and cycling activity in the city between 2021 and 2025. I used NYC Open Data data sets on motor vehicle collisions as well as bicycle traffic measurments to find the times and days where bike crashes occured the most. This involved cleaning the data sets, locating and placing each crash with spatial analysis, sensititivty analysis, all culminating in an interactive visual that gives you a risk value given a time, day, and boroughs. After cleaning and processing the data set, and building a risk index, the risk dataset is then exported for use in an interactive streamlit application. 

## Findings
Brooklyn and Manhattan have the heighest absolute bike collision frequencies. Overall colliisions happen most often during the afternoon and evening hours during times when cycling activity is the highest. When we adjust by the amount of cycling activity we found that overnight hours had disproportionately higher collision frequencies in 4 of 5 bouroughs. Commuting hours actually showed a lower risk index despite having high absolute collision frequencies. Our sensitivity analysis showed that Manhattan was the least sensitive to the changes in counters while the Bronx was the most sensitive. 

## Limitations:
The bicycle trafic measurements are collected at distinct locations in the city and do not capture the true total number of cyclists across all the boroughs. These counters were also weighted equally in the risk index rather than by absolute traffic volumes. The way likeliness of a crash was calculated was as a comparison to the baseline amount of crashes in that area rather than a true probabliltiy. The analysis also does not go into the granular detail of which streets are the highest risk and only looks at the risk at an overall borough level. External variables like weather, car traffic, road conditions or construction, and cyclist behaviour were not considered.