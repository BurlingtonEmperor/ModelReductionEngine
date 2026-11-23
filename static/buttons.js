const addEq = document.getElementById("add-eq");

addEq.onclick = function () {
  addConsoleOutput("Enter the equation.");
  currentUserMode = 1;
}

const switchMode = document.getElementById("switch-mode");

switchMode.onclick = function () {
  switch (currentOperatingMode) {
    case 0:
      currentOperatingMode = 1;
      addConsoleOutput("Mode switched from automatic to manual.", "powderblue");
      break;
    case 1:
      currentOperatingMode = 0;
      addConsoleOutput("Mode switched from manual to automatic.", "powderblue");
      break;
  }
}

const oneEq = document.getElementById("one-eq");

oneEq.onclick = function () {
  addConsoleOutput("Note: the equation that you enter may be part of a larger model, or not.", "white");
  addConsoleOutput("Analyzing a single equation may not lead to the same results as", "white");
  addConsoleOutput("analyzing an entire model.", "white");
  addConsoleOutput("Type CONFIRM to continue.");

  currentUserMode = 2;
}