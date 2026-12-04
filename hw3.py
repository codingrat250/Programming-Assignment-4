import build_data 

from data import CountyDemographics

build_data.get_data()
#For each required function, follow this process:

#Briefly state the purpose of the function, including its input and output.
#Identify the data representation you will use.
#Name the function and write its signature with type annotations.
#Work through examples by hand and write unit tests before implementing the function.
#Complete the implementation, run your tests, and fix any failures.

#Part 1
def population_total(counties: list[CountyDemographics]) -> int:
    if len(counties) == 0:
        return 0
    total = 0
    for county in counties:
        total += county.population["2014 Population"]
    return total

#Purpose is to add up all county populations, similar to mapper. 

#Part 2
def filter_by_state(counties: list[CountyDemographics], state: str) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if county.state == state:
            newList.append(county)
    return newList

# checks if the county exists in the list, and appends the object to a new list

#Part 3
def population_by_education(counties: list[CountyDemographics], key: str) -> float:
    if len(counties) == 0:
        return 0
    total = 0
    for county in counties:
        if key in county.education:
            total += county.education[key] * county.population["2014 Population"] / 100
    return total


#Checks if the county exists, then checks if the key exists in the county, if it does, then it adds the 
#population by education calculation to a running total and returns the total

def population_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    if len(counties) == 0:
        return 0
    total = 0
    for county in counties:
        if key in county.ethnicities:
            total += county.ethnicities[key] * county.population["2014 Population"] / 100
    return total

def population_below_poverty_level(counties: list[CountyDemographics]) -> float:
    if len(counties) == 0:
        return 0
    total = 0
    for county in counties:
        total += county.income["Persons Below Poverty Level"] * county.population["2014 Population"] / 100
    return total

#Part 4
def percent_by_education(counties: list[CountyDemographics], key: str) -> float:
    if len(counties) == 0:
        return 0
    if population_total(counties) != 0:
        return 100 * population_by_education(counties, key) / population_total(counties)
    return 0

def percent_by_ethnicity(counties: list[CountyDemographics], key: str) -> float:
    if len(counties) == 0:
        return 0
    if population_total(counties) != 0:
        return 100 * population_by_ethnicity(counties, key) / population_total(counties)
    return 0

def percent_below_poverty_level(counties: list[CountyDemographics]) -> float:
    if len(counties) == 0:
        return 0
    if population_total(counties) != 0:
        return 100 * population_below_poverty_level(counties) / population_total(counties)
    return 0

#Part 5
def education_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if key in county.education:
            if county.education[key] > threshold:
                newList.append(county)
    return newList

def education_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if key in county.education:
            if county.education[key] < threshold:
                newList.append(county)
    return newList

def ethnicity_greater_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] > threshold:
                newList.append(county)
    return newList

def ethnicity_less_than(counties: list[CountyDemographics], key: str, threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if key in county.ethnicities:
            if county.ethnicities[key] < threshold:
                newList.append(county)
    return newList

def below_poverty_level_greater_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if "Persons Below Poverty Level" in county.income:
            if county.income["Persons Below Poverty Level"] > threshold:
                newList.append(county)
    return newList

def below_poverty_level_less_than(counties: list[CountyDemographics], threshold: float) -> list[CountyDemographics]:
    newList = []
    for county in counties:
        if "Persons Below Poverty Level" in county.income:
            if county.income["Persons Below Poverty Level"] < threshold:
                newList.append(county)
    return newList
