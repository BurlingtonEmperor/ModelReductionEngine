const consoleOutput = document.getElementById("c-out");
const consoleFrame = document.getElementById("console-frame");

function addConsoleOutput(text, color="#c8eeb2") {
  const line = document.createElement("div");
  line.textContent = text;
  line.style.color = color;
  consoleOutput.appendChild(line);

  consoleOutput.scrollTop = consoleOutput.scrollHeight;
}

let currentOperatingMode = 0;
let currentUserMode = 0;
let currentEquationMode = 0;

let inputsArray = [];
let inputsOrder = 0;

function resetInputs () {
  inputsArray = [];
  inputsOrder = 0;
}

function resetAllInputs () {
  resetInputs();
  currentUserMode = 0;
}

const userInput = document.getElementById("user-input");

userInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    event.preventDefault(); 

    const command = userInput.value.trim();
    if (command !== "") {
      addConsoleOutput("> " + command); 
      userInput.value = ""; 

      switch (currentUserMode) {
        case 0:
          switch (command.toLowerCase()) {
            case "help":
              break;
            case "clear":
              consoleOutput.innerHTML = "";
              break;
            case "reload":
              window.location = "";
              break;
            case "mode":
              switch (currentOperatingMode) {
                case 0:
                  addConsoleOutput("Mode: automatic", "powderblue");
                  break;
                case 1:
                  addConsoleOutput("Mode: manual", "powderblue");
                  break;
              }
              break;
            case "algdiff":
              addConsoleOutput("Ready to accept an algebraic differential equation.");
              currentEquationMode = 1;
              break;
            default:
              addConsoleOutput('Unknown command "' + command + '".', "yellow");
              break;
          }
          break;
        case 1:
          switch (command.toLowerCase()) {
            case "cancel":
              currentUserMode = 0;
              addConsoleOutput("Canceled model equation entry.", "yellow");
              break;
          }
          break;
        case 2:
          switch (command.toLowerCase()) {
            case "cancel":
              currentUserMode = 0;
              addConsoleOutput("Canceled single equation entry.", "yellow");
              break;
            default:
              switch (currentEquationMode) {
                case 1:
                  switch (inputsOrder) {
                    case 0:
                      addConsoleOutput("Differential Algebraic Solution", "white");
                      addConsoleOutput("Enter a differential algebraic equation: ");

                      inputsOrder++;
                      break;
                    case 1:
                      inputsArray.push(String(command));
                      addConsoleOutput("Please enter your state variable name: ");

                      inputsOrder++;
                      break;
                    case 2:
                      inputsArray.push(String(command));
                      addConsoleOutput("Please enter your independent varialbe name: ");

                      inputsOrder++;
                      break;
                    case 3:
                      inputsArray.push(String(command));
                      fetch ("/algdiff_single", {
                        method : "POST",
                        headers : {
                          "Content-Type" : "application/json"
                        },
                        body : JSON.stringify({
                          algdiff_eq : inputsArray[0],
                          state_var : inputsArray[1],
                          ind_var : inputsArray[2],
                        })
                      })
                      .then(response => response.text())
                      .then(data => {
                        const parsedData = JSON.parse(data);
                        
                        addConsoleOutput("Solved expression: ", "white");
                        addConsoleOutput(parsedData[1]);
                      })
                      .catch(error => {
                        addConsoleOutput(error, "red");
                      });
                      resetAllInputs();
                      break;
                  }
                  break;
              }
              break;
          }
          break;
      }

      consoleFrame.scrollTop = consoleFrame.scrollHeight;
    }
  }
});

// scripted events
addConsoleOutput("Mode set to automatic.", "powderblue");