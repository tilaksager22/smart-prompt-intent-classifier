# Smart Prompt & Task Intent Classifier CLI

#### Video Demo: https://youtu.be/0cJAW6U1RCo

## Description
Smart Prompt & Task Intent Classifier CLI is a command-line Python application designed to help developers, students, and busy professionals organize raw prompts, notes, and daily tasks quickly from the terminal. Users often write messy or unstructured prompts ranging from software bugs and study topics to general tasks and creative ideas. This tool normalizes and cleans the incoming text, analyzes keyword and structural signals to classify the primary intent (`bug`, `study`, `task`, or `idea`), assigns a practical priority level (`high`, `medium`, or `low`), and generates a clear, actionable next step so users can immediately act on what they wrote instead of leaving vague notes behind.

Beyond basic classification, the CLI supports both clean human-readable terminal output and structured JSON-like output via command-line flags, making it easy to inspect results interactively or pipe them into other scripts and workflows. The project is structured around modular, testable helper functions separate from `main()`, paired with automated unit tests in `test_project.py` using `pytest` to verify text normalization, intent detection, priority assignment, and action recommendations across edge cases, empty or unusual inputs, and varied phrasing.

## Project Structure & Functions
- `project.py`: Contains the CLI entry point (`main()`) and modular helper functions that handle input parsing, intent classification, priority scoring, and formatting.
- `test_project.py`: Contains `pytest` unit tests validating the behavior of the helper functions across normal inputs, edge cases, and invalid or empty strings.
- `README.md`: Documentation explaining the project purpose, architecture, usage examples, and demo video link.

## Usage
Run the CLI from the terminal with a prompt or task string:

```bash
python project.py "App crashes when clicking submit on mobile"
python project.py --json "Review binary search trees and graph traversal before exam"