const express = require("express");
const fs = require("fs");
const path = require("path");

const app = express();
const PORT = Number(process.env.PORT || 10000);
app.disable("x-powered-by");
app.use(express.static(__dirname));

app.get("/health", (_req, res) => res.status(200).json({ ok: true, service: "ai-money-system-dashboard" }));

app.get("/projects.json", (_req, res) => {
  const projectsPath = path.join(__dirname, "../backend/projects/");
  let projectList = [];
  try {
    const dirs = fs.readdirSync(projectsPath, { withFileTypes: true })
      .filter(entry => entry.isDirectory())
      .map(entry => entry.name);
    projectList = dirs.map(name => ({ name, status: "Local project files" }));
  } catch {
    // An empty list is expected until a reviewed project is created.
  }
  res.json(projectList);
});

app.listen(PORT, "0.0.0.0", () => console.log("AI Money System dashboard listening on " + PORT));
