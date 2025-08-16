from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
import uvicorn
import tempfile
from solver import solve_sudoku_image

app = FastAPI()

@app.post("/solve")
async def solve(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name
    solved_path, solved_grid = solve_sudoku_image(tmp_path)
    return JSONResponse({"grid": solved_grid, "solved_image": solved_path})

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
