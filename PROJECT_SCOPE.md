Project Scope --- MCP Server (Weeks 1 & 2)
1. Project overview
Project name: MCP Task Management Server
Working directory: mcp-tinkle-new
Language: Python
MCP SDK: mcp[cli] (version constraint: >=1.0.0,<2.0.0)
Project tooling: uv
Server framework: FastMCP
Initial transport: STDIO
Initial storage: In-memory Python dictionary

This project is a learning prototype built while following the ML Club's
Week 1 and Week 2 MCP tasks. It introduces the Model Context Protocol
(MCP), then applies its three main building blocks---tools, resources,
and prompts---to a simple task-management use case.
2. Goals
Week 1 --- MCP environment and first demonstration
- Create and initialize a Python project with uv.
- Install and verify the MCP Python SDK.
- Create a basic FastMCP server.
- Learn the difference between MCP tools, resources, and prompts.
- Expose simple arithmetic tools and a project-information resource.
- Run the server and learn how an MCP client communicates with a STDIO
  server.
The Week 1 demonstration server defines:
  MCP capability          Name                     Purpose
  Tool                    add                    Add two numbers

  Tool                    calculate_percentage   Calculate
part / whole * 100;
reject a zero
denominator

  Resource                project://overview     Return a short project
overview
Prompt                  explain_result         Provide a reusable
step-by-step
explanation prompt
The Week 1 demonstration is a learning prototype. The Week 2
task-management implementation replaces these demonstration capabilities
in the active server.py; it is not intended to expose both sets at
once.
Week 2 --- Task-management prototype
Build a server that can perform real operations on temporary local
application state.

The prototype must allow an MCP client to:
- Create a task.
- List all tasks or filter them by status.
- Retrieve one task by its ID.
- Update selected fields of an existing task.
- Read project information and the current task list through
  resources.
- Request reusable weekly-review and project-status prompts.
3. Week 2 functional scope
3.1 Tools
  Tool                    Inputs                  Behaviour
  create_task           title (required);     Creates a task with a
description,          generated ID and
priority, due_date  initial pending
(optional)              status.

  list_tasks            status (optional)     Returns all tasks, or
only tasks matching the
requested status.

  get_task              task_id (required)    Returns the matching
task.
update_task           task_id (required);   Updates only supplied,
title, description, non-empty fields and
priority, status,   preserves the other
due_date (optional)   fields.
3.2 Task data model
A task has the following fields:
  Field                   Type                    Description
  id                    string                  Generated identifier,
e.g. task-001

  title                 string                  Task title

  description           string                  Task details; defaults
to an empty string

  priority              string                  low, medium, or
high; defaults to
medium

  status                string                  pending,
in_progress, or
completed; new tasks
start as pending
due_date              string                  Optional date text,
e.g. 2026-12-20
3.3 Resources
  Resource URI                        Behaviour
  project://overview                Returns the project name, purpose,
and available MCP capabilities.
project://tasks                   Returns the currently stored tasks
as formatted JSON text.
3.4 Prompts
  Prompt                    Inputs                  Purpose
  weekly_review           week (optional;       Requests a review of
defaults to             completed, pending, and
this week)            in-progress tasks,
achievements, and
next-week priorities.
project_status_report   None                    Requests a status
report covering task
states, overall
progress, and
outstanding work.
4. Validation and error behaviour
The current prototype is designed to apply these checks:
- Reject a blank task title.
- Reject an unsupported priority. Valid values: low, medium,
  high.
- Reject an unsupported status filter or update status. Valid values:
  pending, in_progress, completed.
- Return an unsuccessful result when a requested task ID does not
  exist.
- Reject an update that supplies no fields to change.
- Preserve fields that are not supplied during an update.
The current implementation reports these validation failures in a
dictionary containing success: false and an error message. This is
application-level error reporting; it is distinct from raising an MCP
protocol error.

Current implementation limitation: Optional update parameters use
empty strings as the "not supplied" value. As a result, this version
cannot intentionally clear a text field to an empty string. The due date
is accepted as text and is not yet validated as a calendar date.
5. Storage and limitations
- Tasks are stored in a Python dictionary in server memory.
- Task IDs are generated sequentially, such as task-001.
- Data is shared by tools and resources while the server process is
  running.
- Data is not persistent: restarting the server clears the tasks and
  resets the in-memory counter.
- This prototype does not include a database, user accounts,
  authentication, authorization, multi-user isolation, or a graphical
  task-management application.
- The prompts return reusable instructions; they do not themselves
  guarantee that an AI client has read the task resource or performed
  a review.
6. Testing and acceptance criteria
Use MCP Inspector to inspect and test the server.

The Week 2 prototype is considered complete when:
1. All four tools are visible and callable.
2. create_task creates a task and returns its generated ID and data.
3. list_tasks returns the created tasks and correctly filters by
   valid status.
4. get_task returns the correct task and handles an unknown ID.
5. update_task changes requested fields while preserving other
   fields.
6. Both resources return the expected project information and current
   task data.
7. Both prompts are listed and return their prompt messages.
8. Validation failures return clear error messages.
9. The README documents the tools, inputs, outputs, examples,
   resources, prompts, and run/test commands.
7. Out of scope for Weeks 1 and 2
- Persistent database storage.
- Authentication and user management.
- Remote deployment or production hosting.
- Advanced scheduling, notifications, or integrations.
- A web or mobile front end.
- Production-grade concurrency and data recovery.
These may be considered in later project weeks if required.
8. Development workflow
The project is developed incrementally:
1. Initialize the Python project using uv.
2. Install and verify the MCP SDK.
3. Implement the Week 1 demonstration server.
4. Design the Week 2 task tool schemas and behaviours.
5. Implement task tools, resources, and prompts in server.py.
6. Run the server through MCP Inspector.
7. Test each capability and document the results.
9. References
- MCP Inspector: https://github.com/modelcontextprotocol/inspector
- MCP Python SDK --- first steps:
  https://py.sdk.modelcontextprotocol.io/get-started/first-steps/