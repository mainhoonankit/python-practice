# JSON Task Tracker — Project Brief

**Status: learning starter.** The included program adds and lists tasks; it is not presented as a finished product.

## Current starter behavior
- Add a task with a title.
- List saved tasks.
- Store data in a local JSON file.

## Suggested milestones
1. Mark a task complete by its displayed number.
2. Validate empty titles and malformed JSON.
3. Add delete and filter options.
4. Add a small set of checks for file-not-found and invalid input cases.
5. Document actual commands and observed results.

Data is written to `tasks.json` in the current working directory. Avoid committing personal task data.

## Run
```sh
python main.py --help
python main.py add "Read about dictionaries"
python main.py list
```
