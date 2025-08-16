import cv2
import numpy as np

def solve_sudoku_image(image_path):
    # Placeholder pipeline for Sudoku detection + solving
    # In practice, insert OpenCV preprocessing + OCR + solver here

    # Example dummy solved grid (9x9)
    solved_grid = [[(i*3 + i//3 + j) % 9 + 1 for j in range(9)] for i in range(9)]

    # Save placeholder solved image
    img = np.zeros((450, 450, 3), dtype=np.uint8)
    for i in range(9):
        for j in range(9):
            cv2.putText(img, str(solved_grid[i][j]), (j*50+15, i*50+35),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (255,255,255), 2)
    solved_path = image_path.replace(".png", "_solved.png")
    cv2.imwrite(solved_path, img)
    return solved_path, solved_grid
