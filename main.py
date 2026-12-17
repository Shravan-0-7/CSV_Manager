
import pandas as pd
import os
import sys

print("File Operation Started")

# Loading CSV File
while True:
    try:
        fname = input("Enter the CSV file name for operations: ").strip()

        if not fname:
            print("ERROR: File name cannot be empty.")
            continue

        if not os.path.exists(fname):
            print(f"ERROR: File '{fname}' not found. Please try again.")
            continue

        if not os.path.isfile(fname):
            print("ERROR: The given path is not a file.")
            continue

        if not os.access(fname, os.R_OK):
            print("ERROR: You do not have permission to read this file.")
            continue

        df = pd.read_csv(fname)

        if "Name" not in df.columns:
            print("ERROR: CSV file must contain a 'Name' column.")
            sys.exit(1)

        if df["Name"].isnull().any():
            print("ERROR: Name column contains missing values.")
            sys.exit(1)

        if df["Name"].duplicated().any():
            print("ERROR: Duplicate names found in CSV file.")
            sys.exit(1)

        df.set_index("Name", inplace=True)
        df_backup = df.copy()

        print(f"\nSUCCESS: File '{fname}' loaded with {len(df)} rows.")
        print("'Name' is set as the index.")
        break

    except pd.errors.EmptyDataError:
        print("ERROR: CSV file is empty.")
        sys.exit(1)

    except pd.errors.ParserError as e:
        print(f"ERROR: Invalid CSV format. Details: {e}")
        sys.exit(1)

    except PermissionError:
        print("ERROR: Permission denied while opening the file.")
        sys.exit(1)

    except UnicodeDecodeError:
        print("ERROR: File encoding is not supported.")
        sys.exit(1)

    except Exception as e:
        print(f"ERROR: Unable to read file. Details: {e}")
        sys.exit(1)


# Main Menu
while True:

    try:
        print("\nEnter the operation to be performed:")
        print("1: Cleaning | 2: Searching | 3: Replace")
        print("4: Display | 5: Restore Backup | 6: Exit")
        print("7: Count Records | 8: Add New Record")
        print("9: Delete Record")

        try:
            ch = int(input("Choice: "))

        except ValueError:
            print("ERROR: Please enter a valid number (1-9).")
            continue

        except Exception as e:
            print(f"ERROR: Invalid input. Details: {e}")
            continue

        if ch == 6:
            print("\nExiting program. Goodbye!")
            break

        elif ch == 7:

            # Count Records
            try:
                print(f"\nTotal number of records: {len(df)}")

            except Exception as e:
                print(f"ERROR: Unable to count records. Details: {e}")

        elif ch == 8:

            # Add New Record
            try:
                print("\nAvailable columns:", ", ".join(df.columns))
                print("\nEnter the details of the new record:")

                name = input("Enter Name: ").strip()

                if not name:
                    print("ERROR: Name cannot be empty.")

                elif name in df.index:
                    print(f"ERROR: Record with Name '{name}' already exists.")

                else:
                    new_record = {}

                    for col in df.columns:
                        value = input(f"Enter value for '{col}': ").strip()

                        if value == "":
                            print(f"ERROR: '{col}' cannot be empty.")
                            new_record = None
                            break

                        new_record[col] = value

                    if new_record is not None:
                        df.loc[name] = new_record

                        print("\nSUCCESS: New record added successfully!")
                        print("\nNew Record Details:")
                        print(df.loc[name])

            except KeyboardInterrupt:
                print("\nERROR: Record entry interrupted.")

            except Exception as e:
                print(f"ERROR: Unable to add record. Details: {e}")

        elif ch == 9:

            # Delete Record
            try:
                name = input("\nEnter the Name of the record to delete: ").strip()

                if not name:
                    print("ERROR: Name cannot be empty.")

                elif name in df.index:
                    df = df.drop(index=name)

                    print(f"\nSUCCESS: Record '{name}' deleted successfully!")

                else:
                    print(f"ERROR: Record '{name}' not found.")

            except Exception as e:
                print(f"ERROR: Unable to delete record. Details: {e}")

        elif ch == 1:

            # Cleaning Operations
            try:
                print("\nAvailable columns:", ", ".join(df.columns))

                try:
                    op = int(input(
                        "1: Delete rows with missing value\n"
                        "2: Delete a column\n"
                        "Choice: "
                    ))

                except ValueError:
                    print("ERROR: Invalid cleaning choice.")
                    continue

                if op == 1:

                    colname = input(
                        "Enter the column name to search for missing values: "
                    ).strip()

                    if colname not in df.columns:
                        print(f"ERROR: Column '{colname}' not found.")

                    else:
                        before = len(df)
                        df = df.dropna(subset=[colname])
                        deleted = before - len(df)

                        print(
                            f"SUCCESS: {deleted} row(s) deleted "
                            f"from '{colname}'."
                        )

                elif op == 2:

                    colname = input(
                        "Enter the column name to delete: "
                    ).strip()

                    if colname not in df.columns:
                        print(f"ERROR: Column '{colname}' not found.")

                    else:
                        df = df.drop(columns=[colname])
                        print(f"SUCCESS: Column '{colname}' deleted!")

                else:
                    print("ERROR: Invalid cleaning operation choice.")

            except Exception as e:
                print(f"ERROR: Cleaning operation failed. Details: {e}")

        elif ch == 2:

            # Searching Operations
            try:
                print("\nSearch Options:")
                print("1: Search by index (Name)")
                print("2: Search across all columns")

                try:
                    s_choice = int(input("Choice: "))

                except ValueError:
                    print("ERROR: Invalid search choice.")
                    continue

                if s_choice == 1:

                    key = input(
                        "Enter the name of the record (index) to be searched: "
                    ).strip()

                    if key in df.index:
                        result = df.loc[key]

                        print("-" * 30)
                        print(f"Search Result for '{key}':")
                        print(result)
                        print("-" * 30)

                    else:
                        print(f"ERROR: Record '{key}' not found.")

                elif s_choice == 2:

                    term = input("Enter the term to search for: ").strip()

                    if not term:
                        print("ERROR: Search term cannot be empty.")

                    else:
                        results = df[
                            df.apply(
                                lambda row: row.astype(str).str.contains(
                                    term,
                                    case=False,
                                    na=False,
                                    regex=False
                                ).any(),
                                axis=1
                            )
                        ]

                        if not results.empty:
                            print("\nSearch Results:")
                            print(results)
                        else:
                            print("No matching records found.")

                else:
                    print("ERROR: Invalid search choice.")

            except Exception as e:
                print(f"ERROR: Searching failed. Details: {e}")

        elif ch == 3:

            # Replace Operation
            try:
                print("\nAvailable columns:", ", ".join(df.columns))

                colname = input(
                    "Enter the column name to operate on: "
                ).strip()

                if colname not in df.columns:
                    print(f"ERROR: Column '{colname}' not found.")

                else:
                    old = input("Enter the old value to be replaced: ")
                    new = input(f"Enter the new value for '{old}': ")

                    count = (df[colname] == old).sum()

                    df[colname] = df[colname].replace({old: new})

                    print(
                        f"SUCCESS: {count} instance(s) of '{old}' "
                        f"replaced with '{new}' in column '{colname}'."
                    )

            except Exception as e:
                print(f"ERROR: Replace operation failed. Details: {e}")

        elif ch == 4:

            # Display Operation
            try:
                cho = int(input(
                    "1: Display Entire data\n"
                    "2: Display chunks (default view)\n"
                    "Choice: "
                ))

                if cho == 1:

                    print("-" * 50)
                    print("Entire DataFrame:")
                    print(df.to_string())
                    print("-" * 50)

                elif cho == 2:

                    print("-" * 50)
                    print("DataFrame (Head/Tail View):")
                    print(df)
                    print("-" * 50)

                else:
                    print("ERROR: Invalid display choice.")

            except ValueError:
                print("ERROR: Please enter a valid display choice.")

            except Exception as e:
                print(f"ERROR: Unable to display data. Details: {e}")

        elif ch == 5:

            # Restore Backup
            try:
                df = df_backup.copy()
                print("\nBackup restored successfully!")

            except Exception as e:
                print(f"ERROR: Unable to restore backup. Details: {e}")

        else:
            print(f"ERROR: Choice '{ch}' is not valid (1-9).")

        # Saving Changes
        try:
            save = input(
                "\nDo you want to save changes to file? (y/n): "
            ).strip().lower()

            if save == 'y':

                try:
                    df.to_csv(fname)
                    print(f"SUCCESS: Changes saved to '{fname}'.")

                except PermissionError:
                    print("ERROR: Permission denied while saving the file.")

                except OSError as e:
                    print(f"ERROR: File system error. Details: {e}")

                except Exception as e:
                    print(f"ERROR: Failed to save file. Details: {e}")

            elif save == 'n':
                print("Changes not saved.")

            else:
                print("ERROR: Please enter 'y' or 'n'.")

        except Exception as e:
            print(f"ERROR: Unable to process save option. Details: {e}")

    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting safely.")
        break

    except Exception as e:
        print(f"\nUNEXPECTED ERROR: {e}")
        print("Returning to the main menu...")
