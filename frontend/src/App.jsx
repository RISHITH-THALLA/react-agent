import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const askAI = async () => {
    if (!question.trim()) {
      alert("Please enter a question.");
      return;
    }

    setLoading(true);
    setAnswer("");

    try {
      const response = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: question,
        }),
      });

      const data = await response.json();

      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("❌ Unable to connect to backend.");
    }

    setLoading(false);
  };

  return (
    <div className="container">

      <h1>🤖 AI Assistant</h1>

      <textarea
        placeholder="Ask anything..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askAI}>
        Ask AI
      </button>

      {loading && (
        <p className="loading">
          Thinking...
        </p>
      )}

      {!loading && answer && (
        <div className="response">
          <h2>Answer</h2>
          <p>{answer}</p>
        </div>
      )}

    </div>
  );
}

export default App;