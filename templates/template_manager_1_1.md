---
created: <% tp.date.now("YYYY-MM-DD HH:mm") %>
type: 1on1
participants: 
  - "<%* 
let bossNameInput = await tp.system.prompt("Enter Boss's Name (or press enter to skip):");
let bossName = bossNameInput ? bossNameInput : "Manager";
tR += bossName; 
%>"
tags:
  - 1on1
  - meeting/internal
---
<%*
let date = tp.date.now("YYYY-MM-DD");
let meetingTopic = await tp.system.prompt("Optional meeting focus (press enter to skip):");

// 1. Construct the title based on whether a specific topic was provided
let fileTitle = meetingTopic 
    ? `${date} - 1on1 with ${bossName} - ${meetingTopic}` 
    : `${date} - 1on1 with ${bossName}`;

// 2. Rename the file with the date prefix and boss's name
await tp.file.rename(fileTitle);

// 3. Force focus into the note body after execution finishes
tp.hooks.on_all_templates_executed(async () => {
    app.workspace.activeLeaf.view.editor?.focus();
});
-%>
# 1:1 with <%* tR += bossName %> (<% tp.date.now("MMM Do, YYYY") %>)

## My Agenda (Items to discuss)
- [ ] <% tp.file.cursor() %>
- [ ] 

## Their Agenda
- 

## Blockers & Updates
> **Status:** 
- 

## Career & Growth (Optional)
- *Feedback, goals, or skill development discussions*

---
## Action Items
- [ ] 

## General Notes
-