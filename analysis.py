def analyze_data(data):
    # Create Average column
    data["Average"] = data[["Math", "English", "Science"]].mean(axis=1)

    # Add Grade column
    def assign_grade(avg):
        if avg >= 85:
            return "A"
        elif avg >= 70:
            return "B"
        else:
            return "C"

    data["Grade"] = data["Average"].apply(assign_grade)

    # Filter high performers
    high_performers = data[data["Average"] > 80]
    print("\nHigh Performers:\n", high_performers)

    # Sort students
    sorted_data = data.sort_values(by="Average", ascending=False)
    print("\nSorted Students:\n", sorted_data)

    # Group by grade
    grouped = data.groupby("Grade")["Average"].mean()
    print("\nAverage per Grade:\n", grouped)

    return data