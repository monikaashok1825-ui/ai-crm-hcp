import React, { useState } from "react";

function App() {
  const [input, setInput] = useState("");
  const [response, setResponse] = useState(null);

  const submitInteraction = async () => {
  try {
    const res = await fetch("http://127.0.0.1:8001/log-interaction", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ input }),
    });

    const data = await res.json();
    setResponse(data);
  } catch (error) {
    console.error("Error:", error);
  }
};


  return (
    <div style={{ padding: "40px", fontFamily: "Arial" }}>
      <h2>AI-First CRM – Log Interaction</h2>

      <textarea
        rows="5"
        cols="60"
        placeholder="Type interaction details here..."
        value={input}
        onChange={(e) => setInput(e.target.value)}
      />

      <br /><br />

      <button onClick={submitInteraction}>Submit</button>

      <br /><br />

      {response && (
        <div>
          <h3>Response</h3>
          <pre>{JSON.stringify(response, null, 2)}</pre>
        </div>
      )}
    </div>
  );
}

export default App;
