<%*
// 1. Get current date and time
let date = tp.date.now("YYYY-MM-DD");
let time = tp.date.now("hh:mm A");

// 2. Prompt for the Meeting Name
let titleInput = await tp.system.prompt("Enter Meeting Name:");
let title = titleInput ? titleInput : "Untitled Meeting";

// 3. Rename the file with the date prefix (Added missing backticks)
await tp.file.rename(`${date} - ${title}`);
-%>
Meeting: <% title %>
Date: <% date %>
Time: <% time %>

### Attendees

### Agenda

### Notes & Discussion
<% tp.file.cursor() %>

### Action Items
- [ ]