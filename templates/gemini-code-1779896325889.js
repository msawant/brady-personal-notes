<%*
const ea = ExcalidrawAutomate;
ea.reset();

// 1. Set global styling for a clean, professional look
ea.style.strokeColor = "#1e1e1e"; 
ea.style.fillStyle = "solid";
ea.style.backgroundColor = "transparent";
ea.style.roughness = 0; // Sets lines to be straight rather than "hand-drawn"
ea.style.strokeWidth = 2;
ea.style.fontFamily = 2; // Helvetica/Arial style

// 2. Helper function to draw a section and add its header text
function addCanvasSection(x, y, width, height, title) {
    ea.addRect(x, y, width, height);
    
    // Switch to a slightly bolder/larger style for headers
    ea.style.fontSize = 20;
    ea.addText(x + 15, y + 15, "**" + title + "**"); 
}

// 3. Draw the Top Row (Height: 500px)
// Layout shifts from left to right across the 1200px width
addCanvasSection(0, 0, 240, 500, "Key Partners");
addCanvasSection(240, 0, 240, 250, "Key Activities");
addCanvasSection(240, 250, 240, 250, "Key Resources");
addCanvasSection(480, 0, 240, 500, "Value Propositions");
addCanvasSection(720, 0, 240, 250, "Customer Relationships");
addCanvasSection(720, 250, 240, 250, "Channels");
addCanvasSection(960, 0, 240, 500, "Customer Segments");

// 4. Draw the Bottom Row (Height: 300px)
addCanvasSection(0, 500, 600, 300, "Cost Structure");
addCanvasSection(600, 500, 600, 300, "Revenue Streams");

// 5. Generate the file and open it
await ea.create({
  filename: "Strategy_Canvas_" + tp.date.now("YYYY-MM-DD_HHmm"),
  onNewPane: true
});
%>