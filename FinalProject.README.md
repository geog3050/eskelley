# Programming the Perfect Place: Finding Where to Live with Geospatial Programming


## Project Description
As soon-to-be college graduates, it will be time for us to depart from our native states and move elsewhere in the world to pursue personal and professional endeavors. However, determining where to call home can be a tedious and troublesome hurdle to overcome. There are a myriad of factors that go into selecting a place live, especially when American cities are as vast and complex as they are today. Finding a suitable location that accommodates all the important factors we might desire is daunting and current housing websites do not have the features we are looking for when trying to find these optimal locations. For example, if one is trying to determine out how safe a neighborhood within a city is, one might need to consider how many police stations are within that neighborhood or a given distance. Zillow or apartments.com really only considers price, however, which is an important consideration, but certainly not the only one. In reality, the research which goes into deciding on a place to live requires a lot of time, attention to detail, and even sometimes an in-person visit to the place.

To combat this housing dilemma, we created a project that combines the geospatial capabilities of ArcGIS Pro software and the plasticity of Python code in ArcPy to create a script that highlights several optimal locations to live in a particular city based on what the user is looking for in terms of certain criteria which they define as a priority. All users would have to do is choose a potential location where they would like to live and attain the neighborhood boundary as well as amenity data.
With the ability of geospatial programming, the search for neighborhoods and weighing amenity preferences is streamlined. This allows the user to save time doing searches and cross comparisons of neighborhoods in a city. The user can also utilize the script to test multiple locations if they are in between cities. Because the script is reproducible, the data, location, and preferences are all left up to the user, so the user could use the script to test one city or multiple locations. Assuming the city and data exists, the script will find a new home for that anxious and newly made college alumni!
## Project Workflow and Code
The associated workflow and code files can be found in each student's Github repository. The general steps include:
Data Configuration. In the first section of code, there are few major functions and variables which are designed to set the tool up to run. The first is the creation of the factors dictionary which creates a key for each dictionary and builds values to match the amenity, including how the data is labeled in the file, how the data will be described for the user’s input, the method of how the data will be compiled for total scoring, and the keywords the code will look for in the data to suggest which file to use for the amenity consideration. The dictionary can be edited for user preferences, so if they want to add an amenity, they just need to update the dictionary. This step also designates a new geodatabase where all the new shapefiles, reprojections, and tables will be stored and creates helper functions which are designed to be used throughout the script to prompt user inputs, standardize neighborhood name and money data values, and handle errors, like adding fields when data is missing.

Step 1. The first step focuses on attaining the data folder and inputting the data files. The files and csv are listed for the user to assign each one to the amenity it will be paired with. As the files are read, a suggested assignation input is suggested based on the created dictionary.

Step 2. Reprojections are made here. The system prompts for an EPSG code which is then utilized for the reprojection. The projected layers are renamed with an appended _prj designation and saved to the new geodatabase.

Step 3. This step identifies which field of the neighborhood shapefile is the neighborhood name and updates the table with a new field identified as the key. This will serve as the unique identifier to which all other amenities are joined to. The CSV shapefile is joined to the neighborhood based on the neighborhood shapefile based on the neighborhood name. 

Step 4. The user is prompted to designate their ratings for each amenity. A conversion is written so that the ratings are inverted to represent the weight. In other words, a rating of 1 becomes a weight of 10 which will be multiplied in the final calculation.

Step 5. The program displays the average rent of the city and asks the user if they’d prefer to pay at, below, or above that number. Each neighborhood is labelled based upon its status in relation to the average city rent. Neighborhoods are then compared to the user’s budget.

Step 6. Distance from each neighborhood’s center to the center of the downtown polygon is measured. Distances are split into quantiles, if the downtown polygon has more than one polygon, they are first merged.

Step 7. A spatial join attaches the NBHD_KEY to every feature that intersects a neighborhood and drops anything outside a neighborhood. This replaces the separate clip, geographic section, and append steps. A park that crosses a neighborhood line is counted in each neighborhood it touches.

Step 8. Generate Near Table finds the distance from the neighborhood boundary to the nearest facility. These use the full reprojected layers, not clipped ones, so a hospital just outside the city still counts as nearby.

Step 9. This step writes the scoring and puts it into a table that splits each ranking per neighborhood. Points are rescaled so that they all have the same ranked scoring guidelines. Scores are then summed and written back into the geographic mapping layer.

Step 10. Recommendations are listed, based on the top scoring of the neighborhoods. If data is missing, the program will recognize and acknowledge it to the user.

Step 11. The top neighborhoods by comprehensive score are added to the map layer, so that users can see a labeled map of outcomes without having to interact with the symbology themselves.

Step 12. If a user would like to search for the top neighborhoods by amenity, this step enables them to input their chosen field, corrects for misspellings, and reports back the ranking. 
## How Tool Works
Our tool uses user-input preferences to calculate a ranking of neighborhoods in a given area based on the availability of amenities in the area and the preferences of the user. The processes of the tool involve setting a workspace to hold the data, reprojecting all the data to the same coordinate system, creating a dictionary for each amenity to base calculations off of, setting user rankings for each amenity, and finally, generating a calculation which takes all the data into account and iterates through each neighborhood, multiplying the weight of each ranking by the amenity to generate a score. This score is then the criteria to decide which neighborhoods are best suited for the user. 
## Results
The tool successfully worked on the pilot Denver data. It was able to correctly identify file locations, adjust file names, reproject, compute scores, stitch scores to the geographic shapefiles of the appropriate neighborhoods, and display outcomes to the user. When computing scores based on a random selection of rankings, we were given a five-neighborhood result that was appropriately displayed based on score. That figure is directly below. 
<img width="1107" height="1433" alt="image" src="https://github.com/user-attachments/assets/47b766ff-322d-4c71-b133-92507d077b71" />
The attribute table for the map above shows the score for each neighborhood, the rank of each neighborhood based on the user preferences and the overall score, as well as the score assigned for each data variable for the particular neighborhood. For example, when we tested the code to create the result, the top neighborhood was Five Points. 
 <img width="1019" height="91" alt="image" src="https://github.com/user-attachments/assets/ee18263f-b8af-4a60-b996-b27e12464e82" />
Our results matched our inputs logically. While error messages are built into the code, and display when correctly prompted, there were no other errors that arose and stopped our code from running. Error messages that we did encounter were related to common typos or incorrect inputs that logically did not match the step.
## Data Sources
There were two primary datasets used for our project. The primary source of data for this project utilized the Denver Open Data Catalog managed by the city and county of Denver. Within this data catalog are over 250 data files concerning the city of Denver, including public safety, parks, transportation, health, education, and boundaries. The secondary source we used for the project was Simple Maps which is a third-party database and interactive map builder. This source supplied us with the median rent data. All the data files can be found in the student’s repositories or at these links:

Denver Amenity Data:
https://opendata-geospatialdenver.hub.arcgis.com/ 

Median Rent:
https://simplemaps.com/city/denver/neighborhoods/rent-median 
## Project Members
The contributing members of this project include Nina Osborne, Will Grant, and Emma Skelley.
It should be noted that Claude AI was used to help generate and refine the code.

