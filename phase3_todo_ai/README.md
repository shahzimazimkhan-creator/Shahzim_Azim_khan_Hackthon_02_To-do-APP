# Phase 3: Todo AI Agent - Streamlit Web App

A Streamlit-based web application for managing todos using an AI agent that parses natural language commands.

## Features

- **Natural Language Commands**: Use AI to parse and execute todo commands
- **Interactive Chat UI**: Real-time chat-like interface with message history
- **Command Support**:
  - `add <task>` - Add a new todo (e.g., `add Buy milk`)
  - `show` or `list` - Display all todos
  - `done <number>` - Mark a todo as complete (e.g., `done 1`)
  - `delete <number>` - Remove a todo (e.g., `delete 2`)
  - `help` - Show available commands

## Running the App

1. Make sure dependencies are installed:
   ```bash
   pip install -r ../requirements.txt
   ```

2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

3. The app will automatically open in your browser at:
   ```
   http://localhost:8501
   ```

## How It Works

- **Backend**: Streamlit handles the UI and state management
- **AI Agent**: Parses natural language using the `ai_agent.py` module
- **Todo Manager**: Manages the todo list in memory via `TodoManager`
- **Chat History**: All commands and responses are displayed in the session

## Project Structure

- `app.py` - Streamlit application
- `ai_agent.py` - Natural language command parser
- `todo_manager.py` - Todo list management