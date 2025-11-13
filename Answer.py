def main():
    filename = input("Enter the name of the file to read: ")
    try:
        with open(filename,"r") as infile:
            contents = infile.read()

            #create a new output filename
            new_filename = "modified" + filename

            #write the modified contents to the new file
            with open(new_filename, "w") as outfile:
                outfile.write(modified_contents)

        print("Modified file written")

    except FileNotFoundError:
        print("Error: The file was not found, Please check the filename and try again.")
    except PermissionError:
        print("Error: You don't have permission to read this file")
    except Exception as e:
        print("An unexpected error occured: {e}")

if __name__ == "_main_":
    main()