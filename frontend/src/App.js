import React, { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [grid, setGrid] = useState(null);
  const [solvedImage, setSolvedImage] = useState(null);

  const handleUpload = async () => {
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("http://localhost:8000/solve", {
      method: "POST",
      body: formData,
    });
    const data = await res.json();
    setGrid(data.grid);
    setSolvedImage(data.solved_image);
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>Sudoku Image Solver</h2>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Solve</button>
      {grid && <pre>{JSON.stringify(grid, null, 2)}</pre>}
      {solvedImage && <img src={`http://localhost:8000/${solvedImage}`} alt="Solved Sudoku" />}
    </div>
  );
}

export default App;
