
from mcp.server.fastmcp import FastMCP
import json

mcp = FastMCP("task-management-server")

# In-memory task storage
tasks = {}
task_counter = 1

VALID_STATUSES = ["pending", "in_progress", "completed"]
VALID_PRIORITIES = ["low", "medium", "high"]


# ==========================================
# TOOL 1: CREATE TASK
# ==========================================

@mcp.tool()
def create_task(
    title: str,
    description: str = "",
    priority: str = "medium",
    due_date: str = ""
) -> dict:
    """Create a new task."""

    global task_counter

    if not title.strip():
        return {"success": False, "error": "Task title cannot be empty."}

    if priority not in VALID_PRIORITIES:
        return {"success": False, "error": "Invalid priority."}

    task_id = f"task-{task_counter:03d}"

    task = {
        "id": task_id,
        "title": title.strip(),
        "description": description,
        "priority": priority,
        "status": "pending",
        "due_date": due_date
    }

    tasks[task_id] = task
    task_counter += 1

    return {
        "success": True,
        "task": task
    }


# ==========================================
# TOOL 2: LIST TASKS
# ==========================================

@mcp.tool()
def list_tasks(status: str = "") -> dict:
    """List all tasks, optionally filtered by status."""

    if status and status not in VALID_STATUSES:
        return {"success": False, "error": "Invalid status."}

    result = list(tasks.values())

    if status:
        result = [
            task for task in result
            if task["status"] == status
        ]

    return {
        "success": True,
        "count": len(result),
        "tasks": result
    }


# ==========================================
# TOOL 3: GET TASK
# ==========================================

@mcp.tool()
def get_task(task_id: str) -> dict:
    """Retrieve a task using its ID."""

    if task_id not in tasks:
        return {
            "success": False,
            "error": f"Task '{task_id}' not found."
        }

    return {
        "success": True,
        "task": tasks[task_id]
    }


# ==========================================
# TOOL 4: UPDATE TASK
# ==========================================

@mcp.tool()
def update_task(
    task_id: str,
    title: str = "",
    description: str = "",
    priority: str = "",
    status: str = "",
    due_date: str = ""
) -> dict:
    """Update an existing task."""

    if task_id not in tasks:
        return {
            "success": False,
            "error": f"Task '{task_id}' not found."
        }

    updates = {
        "title": title,
        "description": description,
        "priority": priority,
        "status": status,
        "due_date": due_date
    }

    if not any(value != "" for value in updates.values()):
        return {
            "success": False,
            "error": "Provide at least one field to update."
        }

    if title != "" and not title.strip():
        return {"success": False, "error": "Title cannot be empty."}

    if priority and priority not in VALID_PRIORITIES:
        return {"success": False, "error": "Invalid priority."}

    if status and status not in VALID_STATUSES:
        return {"success": False, "error": "Invalid status."}

    for field, value in updates.items():
        if value != "":
            tasks[task_id][field] = (
                value.strip() if field == "title" else value
            )

    return {
        "success": True,
        "message": "Task updated successfully.",
        "task": tasks[task_id]
    }


# ==========================================
# RESOURCE 1: PROJECT OVERVIEW
# ==========================================

@mcp.resource("project://overview")
def project_overview() -> str:
    """Return information about the task management project."""

    return (
        "Project: Task Management MCP Server\n"
        "Purpose: Manage tasks through MCP.\n"
        "Tools: create_task, list_tasks, get_task, update_task.\n"
        "Resources: project://overview, project://tasks.\n"
        "Prompts: weekly_review, project_status_report."
    )


# ==========================================
# RESOURCE 2: PROJECT TASKS
# ==========================================

@mcp.resource("project://tasks")
def project_tasks() -> str:
    """Return all currently stored tasks."""

    return json.dumps(
        list(tasks.values()),
        indent=2
    )


# ==========================================
# PROMPT 1: WEEKLY REVIEW
# ==========================================

@mcp.prompt()
def weekly_review(week: str = "this week") -> str:
    """Create a prompt for reviewing weekly task progress."""

    return (
        f"Review the project tasks for {week}.\n"
        "Identify completed tasks, pending tasks and "
        "in-progress tasks.\n"
        "Summarize achievements and suggest priorities "
        "for the next week."
    )


# ==========================================
# PROMPT 2: PROJECT STATUS REPORT
# ==========================================

@mcp.prompt()
def project_status_report() -> str:
    """Create a prompt for generating a project status report."""

    return (
        "Generate a project status report using the "
        "available project task information.\n"
        "Include completed tasks, pending tasks, "
        "in-progress tasks and overall progress.\n"
        "Identify important outstanding work."
    )


# ==========================================
# START MCP SERVER
# ==========================================

if __name__ == "__main__":
    mcp.run()
