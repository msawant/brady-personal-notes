<%*
let date = tp.date.now("YYYY-MM-DD");
let titleInput = await tp.system.prompt("Enter Brainstorm Title:");
let title = titleInput ? titleInput : "Untitled";

// 1. Rename the file
await tp.file.rename(`${date} - ${title}`);
-%>
---
created: <% tp.date.now("YYYY-MM-DD HH:mm") %>
project: 
tags:
  - brainstorm
  - discovery
  - findings
  - research
  - insights
---

<% tp.file.cursor() %>