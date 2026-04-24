import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [data, setData] = useState("");

  useEffect(() => {
    axios
      .get("/api/data")
      .then((res) => setData(res.data.data))
      .catch((err) => console.error(err));

    //  fetch("/api/data")
    //     .then(res => res.json())
    //     .then(result => setData(result.message));
  }, []);

  return (
    <div>
      <h1>React + FastAPI</h1>
      <p>{data}</p>
    </div>
  );
}

export default App;
