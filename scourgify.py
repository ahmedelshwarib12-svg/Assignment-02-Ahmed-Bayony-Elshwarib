import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_name = sys.argv[1]
    output_name = sys.argv[2]

    try:
        with open(input_name) as infile:
            reader = csv.DictReader(infile)
            students = []
            for row in reader:
                last, first = row["name"].split(", ")
                students.append(
                    {"first": first, "last": last, "house": row["house"]}
                )
    except FileNotFoundError:
        sys.exit(f"Could not read {input_name}")

    with open(output_name, "w", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(students)


if __name__ == "__main__":
    main()
