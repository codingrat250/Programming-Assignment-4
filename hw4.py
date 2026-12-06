import build_data
import sys
import hw3

from data import CountyDemographics

supported_fields = [
    "Education.Bachelor's Degree or Higher",
    "Education.High School or Higher",
    "Ethnicities.American Indian and Alaska Native Alone",
    "Ethnicities.Asian Alone",
    "Ethnicities.Black Alone",
    "Ethnicities.Hispanic or Latino",
    "Ethnicities.Native Hawaiian and Other Pacific Islander Alone",
    "Ethnicities.Two or More Races",
    "Ethnicities.White Alone",
    "Ethnicities.White Alone, not Hispanic or Latino",
    "Income.Persons Below Poverty Level"
]

# this function parses the lines into individual components, removes white space, checks if its empty.
def parse_operation(line: str) -> list[str] | None:
    line = line.strip()

    if line == "":
        return None

    parts = line.split(":")

    for i in range(len(parts)):
        parts[i] = parts[i].strip()

    return parts

# this function applys the functions in hw3 to the data based on the operation, category, key, and value provided.
def apply_filter(data: list[CountyDemographics], operation: str, category: str, key: str, value: float) -> list[CountyDemographics]:
    if operation == "filter-gt":
        if category == "Education":
            data = hw3.education_greater_than(data, key, value)
        elif category == "Ethnicities":
            data = hw3.ethnicity_greater_than(data, key, value)
        elif category == "Income":
            data = hw3.below_poverty_level_greater_than(data, value) #only 2 arguments
    
    elif operation == "filter-lt":
        if category == "Education":
            data = hw3.education_less_than(data, key, value)
        elif category == "Ethnicities":
            data = hw3.ethnicity_less_than(data, key, value)
        elif category == "Income":
            data = hw3.below_poverty_level_less_than(data, value) #only 2 arguments
    return data

# this function does the same as the top one, but just for population and percentage. Thats why this one doesn't have float.
def apply_statistic(data: list[CountyDemographics], operation: str, category: str, key: str) -> float:
    if operation == "population":
        if category == "Education":
            result = hw3.population_by_education(data, key)
        elif category == "Ethnicities":
            result = hw3.population_by_ethnicity(data, key)
        elif category == "Income":
            result = hw3.population_below_poverty_level(data)

    elif operation == "percent":
        if category == "Education":
            result = hw3.percent_by_education(data, key)
        elif category == "Ethnicities":
            result = hw3.percent_by_ethnicity(data, key)
        elif category == "Income":
            result = hw3.percent_below_poverty_level(data)

    return result
    
def main() -> None:
    if len(sys.argv) != 2:
        print("Error: Expected exactly one filename")
        sys.exit(1)

    data = build_data.get_data()
    print(len(data))

    line_number = 0

    try:
        with open(sys.argv[1], "r") as f:
            for line in f:
                line_number += 1

                parts = parse_operation(line)

                if parts is None:
                    continue

                operation = parts[0]

                if operation == "filter-gt" or operation == "filter-lt":
                    if len(parts) != 3:
                        print("Invalid gt/lt operation: " + str(line_number))
                        continue

                    if parts[1] not in supported_fields:
                        print("Invalid field on line " + str(line_number))
                        continue

                    try:
                        value = float(parts[2])
                    except ValueError:
                        print("Invalid numeric argument on line " + str(line_number))
                        continue

                    field = parts[1].split(".")
                    category = field[0]
                    key = field[1]

                    data = apply_filter(data, operation, category, key, value)

                    print("Filter: " + parts[1] + " " + operation.split("-")[1] + " " + str(value) + " (" + str(len(data)) + " entries)")

                elif operation == "display" or operation == "population-total":
                    if len(parts) != 1:
                        print("Invalid display/population-total operations: " + str(line_number))
                        continue

                    if operation == "population-total":
                        print("2014 population: " + str(hw3.population_total(data)))

                    elif operation == "display":
                        for county in data:
                            print(county)
                

                elif operation == "filter-state":
                    if len(parts) != 2:
                        print("Invalid argument count on line " + str(line_number))
                        continue

                    if parts[1] == "":
                        print("Missing state abbreviation on line: " + str(line_number))
                        continue

                    data = hw3.filter_by_state(data, parts[1])
                    print("Filter: state == " + parts[1] + " (" + str(len(data)) + " entries)")

                elif operation == "population" or operation == "percent":
                    if len(parts) != 2:
                        print("Invalid argument count on line " + str(line_number))
                        continue

                    if parts[1] not in supported_fields:
                        print("Unsupported field on line " + str(line_number))
                        continue

                    field = parts[1].split(".")
                    category = field[0]
                    key = field[1]

                    if operation == "percent" and hw3.population_total(data) == 0:
                        print("Error: Cannot compute percentage with zero population on line " + str(line_number))
                        continue

                    result = apply_statistic(data, operation, category, key)

                    if operation == "population":
                        print("2014 " + parts[1] + " population: " + str(result))
                    elif operation == "percent":
                        print("2014 " + parts[1] + " percentage: " + str(result))

                else:
                    print("Invalid operations: " + str(line_number))
                    continue

    except OSError:
        print("Error: Unable to open file")
        sys.exit(1)


if __name__ == "__main__":
    main()

#Part B
#Imported hw3