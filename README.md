MCP Task Management Server
A Python learning project developed for the ML Club's Week 1 and Week 2
MCP work. Week 1 establishes the FastMCP environment and demonstrates
tools, resources, and prompts. Week 2 turns the server into a small
task-management prototype.
Project status
- Week 1 setup: Completed according to the project notes. The uv
  project was initialized, the MCP SDK was installed, and the FastMCP
  import check succeeded.
- Week 1 demo: The notes provide a sample
  arithmetic/resource/prompt server (research-demo).
- Week 2 implementation: The notes provide a task-management
  implementation (task-management-server).
- Inspector: The project was successfully launched through MCP
  Inspector during setup. Test each capability after changing
  server.py and record the results.
The active Week 2 server is expected to expose four tools, two
resources, and two prompts. The Week 1 demo capabilities are replaced by
the Week 2 capabilities in the active server file.
1. Requirements
- Python
- uv
- Node.js/npm (for running MCP Inspector through npx)
- Visual Studio Code or another code editor
2. Project setup
Open PowerShell in the project directory:
cd "A:\Users\TINKLEJIT CHOUDHURY\Desktop\NITS DATA tinkle\project files\MCP server ml club\THE mcp project\mcp-tinkle-new"
Initialize the project (already completed):
uv init
Install the MCP Python SDK (already completed):
uv add "mcp[cli]>=1.0.0,<2.0.0"
Verify the installation:
uv run python -c "from mcp.server.fastmcp import FastMCP; print('MCP setup successful')"
Expected output:
MCP setup successful
3. Run the server
Run the Python server directly:
uv run python server.py
The server uses STDIO transport. A blank terminal after startup is
normal: the process waits for an MCP client and does not open a browser
dashboard by itself. Press Ctrl+C to stop it.

To launch it with MCP Inspector, stop any existing server process and
run:
npx -y @modelcontextprotocol/inspector uv run python server.py
Open the local Inspector URL printed in the terminal (commonly
http://localhost:6274). Use Inspector's Tools, Resources, and Prompts
sections to interact with the server.
4. Week 1 --- First MCP demonstration
The Week 1 sample server is named research-demo and demonstrates:
  Capability              Name                                  Description
  Tool                    add(a, b)                           Returns the sum of two
numbers.

  Tool                    calculate_percentage(part, whole)   Returns
(part / whole) * 100;
raises a ValueError if
whole is zero.

  Resource                project://overview                  Returns a short overview
of the demo.
Prompt                  explain_result(question)            Returns reusable
instructions to explain
an input step by step.
Example tool inputs:
{"a": 5, "b": 3}
Expected result:
{"result": 8}
{"part": 25, "whole": 100}
Expected result:
{"percentage": 25.0}
The Week 1 server code is included in the original setup notes. The Week
2 implementation below is the active version and replaces this demo in
server.py.
5. Week 2 --- Task-management MCP server
Overview
The active server is named task-management-server. It stores tasks in
an in-memory Python dictionary and exposes four tools, two resources,
and two prompts.
Task data model
{
  "id": "task-001",
  "title": "Complete MCP Week 2",
  "description": "Build task management server",
  "priority": "high",
  "status": "pending",
  "due_date": "2026-12-20"
}
Allowed priorities:
- low
- medium
- high
Allowed statuses:
- pending
- in_progress
- completed
New tasks receive pending status and medium priority by default.
Tool 1 --- create_task
Creates a task.

  Parameter       Type     Required   Default
  title         string   Yes        ---
description   string   No         ""
priority      string   No         "medium"
due_date      string   No         ""

Example input:
{
  "title": "Complete MCP Week 2",
  "description": "Build task management server",
  "priority": "high",
  "due_date": "2026-12-20"
}
Example successful result:
{
  "success": true,
  "task": {
    "id": "task-001",
    "title": "Complete MCP Week 2",
    "description": "Build task management server",
    "priority": "high",
    "status": "pending",
    "due_date": "2026-12-20"
  }
}
An empty title or invalid priority returns success: false with an
error message.
Tool 2 --- list_tasks
Lists all tasks, optionally filtered by status.

  Parameter   Type     Required   Default
  status    string   No         "" (no filter)

Example input to list all tasks:
{"status": ""}
Example input to list completed tasks only:
{"status": "completed"}
Example result:
{
  "success": true,
  "count": 1,
  "tasks": [
    {
      "id": "task-001",
      "title": "Complete MCP Week 2",
      "description": "Build task management server",
      "priority": "high",
      "status": "pending",
      "due_date": "2026-12-20"
    }
  ]
}
An unsupported status returns success: false and an error message.
Tool 3 --- get_task
Retrieves one task by ID.

  Parameter   Type     Required
  task_id   string   Yes

Example input:
{"task_id": "task-001"}
Example successful result:
{
  "success": true,
  "task": {
    "id": "task-001",
    "title": "Complete MCP Week 2",
    "description": "Build task management server",
    "priority": "high",
    "status": "pending",
    "due_date": "2026-12-20"
  }
}
If the ID does not exist, the tool returns success: false and a
Task '...' not found. error.
Tool 4 --- update_task
Updates an existing task. Only non-empty values supplied to the tool are
applied; other fields remain unchanged.

  Parameter       Type     Required   Default
  task_id       string   Yes        ---
title         string   No         ""
description   string   No         ""
priority      string   No         ""
status        string   No         ""
due_date      string   No         ""

Example input to mark a task completed:
{
  "task_id": "task-001",
  "status": "completed"
}
Example successful result:
{
  "success": true,
  "message": "Task updated successfully.",
  "task": {
    "id": "task-001",
    "title": "Complete MCP Week 2",
    "description": "Build task management server",
    "priority": "high",
    "status": "completed",
    "due_date": "2026-12-20"
  }
}
The tool returns an error if the task ID is unknown, no update field is
provided, the title is blank, or priority/status is invalid.

Current limitation: Because empty strings mean "not supplied", this
version cannot clear an existing text field to an empty value.
6. Resources
Resources provide data that an MCP client can read.
  URI                                 Description
  project://overview                Returns the task-management project
overview and lists its
capabilities.
project://tasks                   Returns all tasks currently held in
memory as formatted JSON text.
Use the Resources section in MCP Inspector to list and read these URIs.
7. Prompts
Prompts provide reusable instructions to an MCP client.
  Prompt                    Arguments               Purpose
  weekly_review           week (optional;       Asks for completed,
defaults to             pending, and
this week)            in-progress task
review, achievements,
and next-week
priorities.
project_status_report   None                    Asks for a report of
task states, overall
progress, and
outstanding work.
Use the Prompts section in MCP Inspector to list and retrieve these
prompt templates.
8. Testing checklist
Run the server through MCP Inspector and test in this order:
1. Call create_task with a title and optional details. Confirm that
   it returns a generated ID.
2. Call list_tasks and confirm the new task appears.
3. Call get_task with the returned ID.
4. Call update_task with that ID and set status to completed.
5. Call list_tasks with status set to completed.
6. Read project://overview.
7. Read project://tasks and confirm it reflects the task changes.
8. Retrieve weekly_review.
9. Retrieve project_status_report.
10. Try invalid inputs, such as an unknown task ID or unsupported
    status/priority, and check the error result.
Record actual test results; do not mark a test as passed until it has
been run.
9. Important implementation notes
- In-memory storage is temporary. Tasks are lost when the server
  process stops or restarts.
- The task dictionary is shared by the tools and resources within the
  running server process.
- The sequential task counter starts at 1 each time the server starts.
- The current date field is a string; the implementation does not
  validate date format.
- The current prompts return instructions. They do not independently
  fetch task data or generate a completed report.
- The current implementation uses application-level dictionaries for
  validation errors.
10. References
- MCP Inspector ---
  GitHub
- MCP Python SDK --- First
  steps
11. Project files
Expected project-root files include:
mcp-tinkle-new/
├── .venv/
├── server.py
├── PROJECT_SCOPE.md
├── README.md
├── pyproject.toml
└── uv.lock