const questionBox = document.getElementById("question");
const askButton = document.querySelector("button");
const answerArea = document.getElementById("answer");
const exampleButtons = document.querySelectorAll(".example-question");

exampleButtons.forEach(function (exampleButton) {
  exampleButton.addEventListener("click", function () {
    questionBox.value = exampleButton.dataset.question;
    questionBox.focus();
    answerArea.textContent = "";
  });
});
questionBox.addEventListener("keydown", function (event) {
  if ((event.metaKey || event.ctrlKey) && event.key === "Enter") {
    event.preventDefault();
    askButton.click();
  }
});

askButton.addEventListener("click", async function () {
  const question = questionBox.value.trim();

  if (question === "") {
    answerArea.textContent = "Please type a question first.";
    return;
  }

  askButton.disabled = true;
  askButton.textContent = "Searching...";
  answerArea.textContent = "Searching campus resources...";

  try {
    const response = await fetch("/api/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ question: question })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error("The server couldn't answer the question.");
    }

    const urlMatch = data.answer.match(/https?:\/\/[^\s]+/);

    if (urlMatch) {
      const url = urlMatch[0];

      answerArea.textContent = data.answer.replace(url, "").trim() + " ";

      const link = document.createElement("a");
      link.href = url;
      link.textContent = "Open official CSUEB resource";
      link.target = "_blank";
      link.rel = "noopener noreferrer";

      answerArea.appendChild(link);
    } else {
      answerArea.textContent = data.answer;
    }
  } catch (error) {
    answerArea.textContent =
      "Couldn't connect to the backend. Check that the server is running.";
  } finally {
    askButton.disabled = false;
    askButton.textContent = "Ask";
  }
});