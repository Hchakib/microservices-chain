import express from "express";
import fetch from "node-fetch";

const app = express();
app.use(express.json());

app.post("/stepA", async (req, res) => {
  let { message, trace } = req.body;
  const transformed = message.toUpperCase();

  trace.push({
    service: "service-a",
    language: "JavaScript",
    info: { uppercased: true },
    timestamp: Date.now(),
  });

  try {
    const response = await fetch("http://127.0.0.1:9002/stepB", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: transformed, trace }),
    });
    const data = await response.json();
    res.json(data);
  } catch (err) {
    res.status(502).json({ error: "Service B unreachable" });
  }
});

app.get("/ping", (req, res) => {
  res.json({ ping: "service A ok" });
});

app.listen(9001, () => console.log("Service A running on port 9001"));
