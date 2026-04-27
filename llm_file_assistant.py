from fs_tools import list_files, read_file, search_in_file, write_file

query = input("Ask something: ").lower()


if "list" in query:
    print(list_files("resumes"))


elif "read" in query:
    files = list_files("resumes")

    for file in files:
        path = "resumes/" + file["name"]
        print(read_file(path))


elif "python" in query or "search" in query:
    files = list_files("resumes")
    matches = []

    for file in files:
        path = "resumes/" + file["name"]
        result = search_in_file(path, "Python")

        if result["found"]:
            matches.append(file["name"])

    print("Matching resumes:", matches)


elif "summary" in query:
    files = list_files("resumes")
    content = "Resume Files:\n"

    for file in files:
        content += file["name"] + "\n"

    print(write_file("summary.txt", content))


else:
    print("Command not understood.")