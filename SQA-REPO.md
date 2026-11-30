# Activities (all tasks completed):

## Fuzzing Integration (fuzz.py):

Created a fuzz.py script that automatically fuzzes 10 Python functions within the project's parser.py file.

Used randomized input generation and simple mutations based on techniques learned in class/workshops. These inputs included strings, file paths, dictionaries, lists, and valid and malformed YAML files.

Each of the 10 functions is fuzzed 30 times, resulting in 300 total fuzzing executions per workflow run.

Used a fixed random seed to allow the fuzzing results to be replicated.

Ensured that the script saves crash information, including the associated inputs and exception tracebacks, into individual text files within the crashes directory.

Verified that fuzz.py runs automatically through GitHub Actions on every push or pull request.

Verified that crashes did occur and that the associated crash files could be collected through GitHub Actions.

## Functions Fuzzed:

checkIfWeirdYAML()

keyMiner()

getKeyRecursively()

getValuesRecursively()

getValsFromKey()

checkIfValidHelm()

readYAMLAsStr()

checkParseError()

loadMultiYAML()

checkIfValidK8SYaml()

## Bugs Discovered (recorded in generated crash logs):

During fuzzing, 18 exceptions were discovered across 300 executions during the initial testing of the script. These exceptions were associated with three general issues within the original project's YAML parsing functionality.

Floating-point YAML keys: A TypeError occurred when the program attempted to perform a regular expression operation on a floating-point YAML key rather than a string.

Empty YAML lists: An IndexError occurred when the program attempted to access the first element of an empty list without checking whether an element was present.

Duplicate integer keys across YAML documents: A TypeError occurred when the program attempted to concatenate an integer key with a string while processing multiple YAML documents.

## Forensic Logging Integration (parser.py):

Added forensic-style logging statements to 10 Python functions in parser.py within the KubeSec-master directory.

Used the same 10 functions that were selected for fuzzing so that the forensic logging could also be exercised during the execution of fuzz.py.

Used Python's built-in logging module to provide timestamps, logging severity levels, function names, and information pertaining to the execution and results of the functions.

Added logging statements for various activities, such as the reading and parsing of YAML files, validation results, recursive operations, and encountered parsing errors.

Logging was kept relatively simple and readable without unnecessarily changing the original functionality of the program.

Verified that the GitHub Actions workflow continued to execute successfully after the forensic logging was integrated.

## Continuous Integration (GitHub Actions):

Added a workflow file under .github/workflows/fuzz.yaml in the root of the repository.

On every push or pull request:

- The repository is checked out.

- Python 3.11 is set up.

- The necessary dependency (ruamel.yaml) is installed.

- fuzz.py is executed within the KubeSec-master directory.

- Fuzzing and forensic logging output is displayed in the workflow execution.

- Generated crash files are listed and uploaded as a downloadable artifact.

The workflow was successfully executed both before and after the integration of forensic logging

## Replication of Work:

The execution of the fuzzing and forensic logging activities can be replicated entirely through GitHub without needing to install or execute the project locally.

Access the GitHub repository.

Make and commit a change to the repository to trigger the GitHub Actions workflow, or rerun an existing workflow.

Navigate to the Actions tab of the repository.

Select the Run Slikube Fuzzer workflow and open the corresponding execution.

Expand the Run fuzz.py step to view the fuzzing results and forensic logging output.

Download the fuzz-crash-logs artifact from the workflow summary to view the generated crash files and their associated inputs and exceptions.

## Lessons Learned:

Throughout this project, I learned how randomized inputs, particularly different types and structures of YAML data, can reveal problems within existing functions that may not be encountered during normal execution. I also learned how forensic logging can help provide a better understanding of what is occurring within a program during execution without necessarily changing its original functionality. Overall, this project demonstrated how fuzzing, forensic logging, and continuous integration can work together to automatically identify, record, and help diagnose potential problems within an existing software project.
